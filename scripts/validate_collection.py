#!/usr/bin/env python3
"""Validate Codex plugins, marketplace entries, and SKILL.md metadata."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins"
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
FRONTMATTER_KEY = re.compile(r"^([A-Za-z0-9_-]+):(?:\s*(.*))?$")
ALLOWED_SKILL_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def load_json(path: Path, errors: list[str]) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"Missing JSON file: {path.relative_to(ROOT)}")
        return {}
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return {}
    if not isinstance(data, dict):
        errors.append(f"Expected an object in {path.relative_to(ROOT)}")
        return {}
    return data


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    relative = path.relative_to(ROOT)
    if not lines or lines[0].strip() != "---":
        errors.append(f"{relative}: missing opening YAML frontmatter delimiter")
        return {}
    try:
        closing = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration:
        errors.append(f"{relative}: missing closing YAML frontmatter delimiter")
        return {}

    fields: dict[str, str] = {}
    for line in lines[1:closing]:
        if not line or line[0].isspace():
            continue
        match = FRONTMATTER_KEY.match(line)
        if not match:
            errors.append(f"{relative}: malformed top-level frontmatter line: {line}")
            continue
        key, raw_value = match.group(1), match.group(2) or ""
        if key not in ALLOWED_SKILL_KEYS:
            errors.append(f"{relative}: unsupported frontmatter key: {key}")
        if key in fields:
            errors.append(f"{relative}: duplicate frontmatter key: {key}")
        fields[key] = unquote(raw_value)

    if "Default Operating Context — Indonesia" not in text:
        errors.append(f"{relative}: missing Indonesia default operating context")
    legacy_agent_name = "Clau" + "de"
    if re.search(rf"\b{legacy_agent_name}\b", text, flags=re.IGNORECASE):
        errors.append(f"{relative}: contains a legacy-agent reference")
    if "mcp__" + "apollo__" in text:
        errors.append(f"{relative}: contains a hard-coded Apollo MCP identifier")
    if "ANTHROPIC" + "_API_KEY" in text:
        errors.append(f"{relative}: contains provider-specific API key setup")
    return fields


def validate_skill(path: Path, errors: list[str]) -> str | None:
    fields = parse_frontmatter(path, errors)
    name = fields.get("name", "")
    description = fields.get("description", "")
    relative = path.relative_to(ROOT)
    folder_name = path.parent.name

    if not name:
        errors.append(f"{relative}: missing name")
    elif not NAME_PATTERN.fullmatch(name) or len(name) > 64:
        errors.append(f"{relative}: invalid skill name: {name}")
    elif name != folder_name:
        errors.append(f"{relative}: name '{name}' does not match folder '{folder_name}'")
    if not description:
        errors.append(f"{relative}: missing description")
    return name or None


def validate_plugin(plugin_path: Path, errors: list[str]) -> tuple[str | None, int]:
    manifest_path = plugin_path / ".codex-plugin" / "plugin.json"
    manifest = load_json(manifest_path, errors)
    relative = manifest_path.relative_to(ROOT)
    name = manifest.get("name")
    if name != plugin_path.name:
        errors.append(f"{relative}: manifest name must match plugin folder")
    if not isinstance(manifest.get("description"), str) or not manifest.get("description"):
        errors.append(f"{relative}: missing description")
    if not isinstance(manifest.get("version"), str) or not SEMVER_PATTERN.fullmatch(manifest.get("version", "")):
        errors.append(f"{relative}: version must be strict semver")
    author = manifest.get("author")
    if not isinstance(author, dict) or not author.get("name"):
        errors.append(f"{relative}: missing author.name")
    if manifest.get("skills") != "./skills/":
        errors.append(f"{relative}: skills must point to ./skills/")

    skill_names: list[str] = []
    for skill_file in sorted((plugin_path / "skills").glob("*/SKILL.md")):
        skill_name = validate_skill(skill_file, errors)
        if skill_name:
            skill_names.append(skill_name)
    if not skill_names:
        errors.append(f"{plugin_path.relative_to(ROOT)}: plugin contains no skills")
    return name if isinstance(name, str) else None, len(skill_names)


def main() -> int:
    errors: list[str] = []
    marketplace = load_json(MARKETPLACE_PATH, errors)
    entries = marketplace.get("plugins", []) if isinstance(marketplace, dict) else []
    entry_by_name = {
        entry.get("name"): entry
        for entry in entries
        if isinstance(entry, dict) and isinstance(entry.get("name"), str)
    }

    skill_to_paths: defaultdict[str, list[str]] = defaultdict(list)
    plugin_count = 0
    skill_count = 0
    for plugin_path in sorted(path for path in PLUGIN_ROOT.iterdir() if path.is_dir()):
        plugin_count += 1
        name, count = validate_plugin(plugin_path, errors)
        skill_count += count
        for skill_file in sorted((plugin_path / "skills").glob("*/SKILL.md")):
            fields = parse_frontmatter(skill_file, [])
            if fields.get("name"):
                skill_to_paths[fields["name"]].append(str(skill_file.relative_to(ROOT)))
        if not name:
            continue
        entry = entry_by_name.get(name)
        if not entry:
            errors.append(f"Marketplace is missing plugin entry: {name}")
            continue
        source = entry.get("source", {})
        expected_path = f"./plugins/{name}"
        if source != {"source": "local", "path": expected_path}:
            errors.append(f"Marketplace source for {name} must be local path {expected_path}")
        policy = entry.get("policy", {})
        if policy.get("installation") not in {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"}:
            errors.append(f"Marketplace entry {name} has invalid installation policy")
        if policy.get("authentication") not in {"ON_INSTALL", "ON_USE"}:
            errors.append(f"Marketplace entry {name} has invalid authentication policy")
        if not entry.get("category"):
            errors.append(f"Marketplace entry {name} is missing category")

    unknown_entries = sorted(set(entry_by_name) - {path.name for path in PLUGIN_ROOT.iterdir() if path.is_dir()})
    for name in unknown_entries:
        errors.append(f"Marketplace references missing plugin directory: {name}")
    for name, paths in sorted(skill_to_paths.items()):
        if len(paths) > 1:
            errors.append(f"Duplicate skill name '{name}': {', '.join(paths)}")

    if errors:
        print("Collection validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Collection validation passed: {plugin_count} plugins, {skill_count} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
