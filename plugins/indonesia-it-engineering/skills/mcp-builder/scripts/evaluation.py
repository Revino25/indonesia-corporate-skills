"""Evaluate MCP tools through the authenticated Codex CLI.

The harness intentionally uses ``codex exec`` instead of a provider SDK. MCP
servers must already be configured in Codex, which keeps credentials out of
evaluation files and this repository.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any


EVALUATION_PROMPT = """You are evaluating the MCP tools available in this Codex session.

Complete the task using the relevant MCP tools. Do not modify external state.
Return a JSON object with exactly these string fields:
- response: the concise answer, or NOT_FOUND when the task cannot be solved
- summary: the steps and tools used, including important inputs and outputs
- feedback: specific feedback about tool names, descriptions, parameters, results, and errors

For numeric answers, return only the number in response. For IDs, names, or
text, return only the requested value. Do not include credentials or sensitive
tool output in any field.
"""

OUTPUT_SCHEMA: dict[str, Any] = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": False,
    "required": ["response", "summary", "feedback"],
    "properties": {
        "response": {"type": "string"},
        "summary": {"type": "string"},
        "feedback": {"type": "string"},
    },
}


def parse_evaluation_file(file_path: Path) -> list[dict[str, str]]:
    """Parse XML evaluation data containing ``qa_pair`` elements."""
    root = ET.parse(file_path).getroot()
    evaluations: list[dict[str, str]] = []
    for qa_pair in root.findall(".//qa_pair"):
        question = qa_pair.findtext("question", default="").strip()
        answer = qa_pair.findtext("answer", default="").strip()
        if question and answer:
            evaluations.append({"question": question, "answer": answer})
    return evaluations


def parse_codex_events(stdout: str) -> tuple[Counter[str], list[str]]:
    """Collect MCP/tool-call counts and non-JSON diagnostics from JSONL output."""
    calls: Counter[str] = Counter()
    diagnostics: list[str] = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            if line.strip():
                diagnostics.append(line.strip())
            continue

        item = event.get("item") if isinstance(event, dict) else None
        if not isinstance(item, dict):
            continue
        item_type = str(item.get("type", ""))
        if "tool_call" not in item_type:
            continue
        name = item.get("name") or item.get("tool") or item_type
        calls[str(name)] += 1
    return calls, diagnostics


def run_codex_task(
    question: str,
    *,
    cwd: Path,
    model: str | None,
    profile: str | None,
    config: list[str],
) -> tuple[dict[str, str], Counter[str], float]:
    """Run one read-only, ephemeral Codex evaluation task."""
    with tempfile.TemporaryDirectory(prefix="codex-mcp-eval-") as temp_dir:
        temp_path = Path(temp_dir)
        schema_path = temp_path / "output.schema.json"
        output_path = temp_path / "last-message.json"
        schema_path.write_text(json.dumps(OUTPUT_SCHEMA), encoding="utf-8")

        command = [
            "codex",
            "exec",
            "--json",
            "--ephemeral",
            "--sandbox",
            "read-only",
            "--cd",
            str(cwd),
            "--output-schema",
            str(schema_path),
            "--output-last-message",
            str(output_path),
        ]
        if model:
            command.extend(["--model", model])
        if profile:
            command.extend(["--profile", profile])
        for override in config:
            command.extend(["--config", override])
        command.append("-")

        prompt = f"{EVALUATION_PROMPT}\n\nTask:\n{question}\n"
        started = time.monotonic()
        completed = subprocess.run(
            command,
            input=prompt,
            text=True,
            capture_output=True,
            check=False,
        )
        duration = time.monotonic() - started
        calls, diagnostics = parse_codex_events(completed.stdout)

        if completed.returncode != 0:
            detail = completed.stderr.strip() or "Codex exited without an error message."
            raise RuntimeError(f"codex exec failed ({completed.returncode}): {detail}")
        if not output_path.exists():
            extra = "; ".join(diagnostics[-3:])
            raise RuntimeError(f"Codex did not write a final response. {extra}".strip())

        try:
            result = json.loads(output_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise RuntimeError("Codex final response was not valid JSON.") from exc
        return result, calls, duration


def render_report(results: list[dict[str, Any]]) -> str:
    """Render evaluation results as Markdown."""
    correct = sum(result["score"] for result in results)
    total = len(results)
    total_calls = sum(sum(result["tool_calls"].values()) for result in results)
    average_duration = sum(result["duration"] for result in results) / total if total else 0
    average_calls = total_calls / total if total else 0

    lines = [
        "# Evaluation Report",
        "",
        "## Summary",
        "",
        f"- **Accuracy**: {correct}/{total} ({(100 * correct / total) if total else 0:.1f}%)",
        f"- **Average task duration**: {average_duration:.2f}s",
        f"- **Average tool calls per task**: {average_calls:.2f}",
        f"- **Total tool calls**: {total_calls}",
        "",
        "---",
    ]
    for index, result in enumerate(results, start=1):
        lines.extend([
            "",
            f"### Task {index}",
            "",
            f"**Question**: {result['question']}",
            f"**Ground truth**: `{result['expected']}`",
            f"**Actual**: `{result['actual']}`",
            f"**Correct**: {'✅' if result['score'] else '❌'}",
            f"**Duration**: {result['duration']:.2f}s",
            f"**Tool calls**: `{json.dumps(result['tool_calls'], sort_keys=True)}`",
            "",
            "**Summary**",
            result["summary"],
            "",
            "**Feedback**",
            result["feedback"],
            "",
            "---",
        ])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Evaluate configured MCP tools through codex exec",
        epilog=(
            "Configure the MCP server with `codex mcp add` before running this "
            "harness. The current Codex login is reused; no API key is required."
        ),
    )
    parser.add_argument("eval_file", type=Path, help="Evaluation XML file")
    parser.add_argument("-o", "--output", type=Path, help="Markdown report path")
    parser.add_argument("-C", "--cd", type=Path, default=Path.cwd(), help="Codex working directory")
    parser.add_argument("-m", "--model", help="Optional Codex model override")
    parser.add_argument("-p", "--profile", help="Optional Codex config profile")
    parser.add_argument(
        "-c",
        "--config",
        action="append",
        default=[],
        help="Repeatable Codex config override in key=value form",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if shutil.which("codex") is None:
        print("Error: the Codex CLI is not installed or not on PATH.", file=sys.stderr)
        return 2
    if not args.eval_file.is_file():
        print(f"Error: evaluation file not found: {args.eval_file}", file=sys.stderr)
        return 2

    qa_pairs = parse_evaluation_file(args.eval_file)
    if not qa_pairs:
        print("Error: no complete qa_pair entries were found.", file=sys.stderr)
        return 2

    results: list[dict[str, Any]] = []
    for index, qa_pair in enumerate(qa_pairs, start=1):
        print(f"Task {index}/{len(qa_pairs)}: {qa_pair['question']}")
        try:
            response, calls, duration = run_codex_task(
                qa_pair["question"],
                cwd=args.cd.resolve(),
                model=args.model,
                profile=args.profile,
                config=args.config,
            )
        except RuntimeError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        actual = response["response"].strip()
        results.append({
            "question": qa_pair["question"],
            "expected": qa_pair["answer"],
            "actual": actual,
            "score": int(actual == qa_pair["answer"]),
            "duration": duration,
            "tool_calls": dict(calls),
            "summary": response["summary"].strip(),
            "feedback": response["feedback"].strip(),
        })

    report = render_report(results)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Report saved to {args.output}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
