#!/usr/bin/env python3
"""Manifest-driven, read-only QA for Bank Reconciliation OOXML workbooks."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import posixpath
import re
import sys
import zipfile
from decimal import Decimal, InvalidOperation
from pathlib import Path
from xml.etree import ElementTree as ET

MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
DOC_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def qname(namespace: str, tag: str) -> str:
    return f"{{{namespace}}}{tag}"


def col_number(column: str) -> int:
    value = 0
    for char in column.upper():
        value = value * 26 + ord(char) - 64
    return value


def split_cell(address: str) -> tuple[int, int]:
    match = re.fullmatch(r"\$?([A-Za-z]+)\$?(\d+)", address)
    if not match:
        raise ValueError(f"Invalid cell address: {address}")
    return col_number(match.group(1)), int(match.group(2))


def parse_range(reference: str) -> tuple[int, int, int, int]:
    start, end = (reference.split(":", 1) + [reference])[:2]
    start_col, start_row = split_cell(start)
    end_col, end_row = split_cell(end)
    return start_col, start_row, end_col, end_row


def in_range(address: str, reference: str) -> bool:
    col, row = split_cell(address)
    start_col, start_row, end_col, end_row = parse_range(reference)
    return start_col <= col <= end_col and start_row <= row <= end_row


def normalize_part(base_part: str, target: str) -> str:
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(base_part), target))


def rels_part(part: str) -> str:
    directory, filename = posixpath.split(part)
    return f"{directory}/_rels/{filename}.rels"


def decimal_value(value) -> Decimal:
    if value is None or value == "":
        return Decimal("0")
    return Decimal(str(value).replace(",", ""))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_relationships(archive: zipfile.ZipFile, part: str) -> dict[str, str]:
    relationship_part = rels_part(part)
    if relationship_part not in archive.namelist():
        return {}
    root = ET.fromstring(archive.read(relationship_part))
    return {
        node.attrib["Id"]: normalize_part(part, node.attrib["Target"])
        for node in root.findall(qname(PKG_REL_NS, "Relationship"))
    }


def workbook_map(archive: zipfile.ZipFile) -> tuple[list[str], dict[str, str], set[str]]:
    workbook_part = "xl/workbook.xml"
    root = ET.fromstring(archive.read(workbook_part))
    relationships = read_relationships(archive, workbook_part)
    sheets: list[str] = []
    sheet_parts: dict[str, str] = {}
    for sheet in root.findall(f".//{qname(MAIN_NS, 'sheet')}"):
        name = sheet.attrib["name"]
        relation_id = sheet.attrib[qname(DOC_REL_NS, "id")]
        sheets.append(name)
        sheet_parts[name] = relationships[relation_id]
    cache_parts: set[str] = set()
    for cache in root.findall(f".//{qname(MAIN_NS, 'pivotCache')}"):
        relation_id = cache.attrib.get(qname(DOC_REL_NS, "id"))
        if relation_id in relationships:
            cache_parts.add(relationships[relation_id])
    return sheets, sheet_parts, cache_parts


def shared_strings(archive: zipfile.ZipFile) -> list[str]:
    part = "xl/sharedStrings.xml"
    if part not in archive.namelist():
        return []
    root = ET.fromstring(archive.read(part))
    values = []
    for item in root.findall(qname(MAIN_NS, "si")):
        values.append("".join(node.text or "" for node in item.iter(qname(MAIN_NS, "t"))))
    return values


def cell_value(cell: ET.Element, strings: list[str]):
    cell_type = cell.attrib.get("t")
    value_node = cell.find(qname(MAIN_NS, "v"))
    raw = value_node.text if value_node is not None else None
    if cell_type == "s" and raw is not None:
        return strings[int(raw)]
    if cell_type == "inlineStr":
        return "".join(node.text or "" for node in cell.iter(qname(MAIN_NS, "t")))
    if cell_type in {"str", "e", "b"}:
        return raw
    if raw is None:
        return None
    try:
        return Decimal(raw)
    except InvalidOperation:
        return raw


def sheet_expectations(manifest: dict, sheet: str) -> dict:
    return {
        "data": [item for item in manifest.get("data_expectations", []) if item["sheet"] == sheet],
        "formula": [item for item in manifest.get("formula_expectations", []) if item["sheet"] == sheet],
        "filters": [item for item in manifest.get("filter_expectations", []) if item["sheet"] == sheet],
        "errors": [item for item in manifest.get("error_scan_ranges", []) if item["sheet"] == sheet],
        "summary": [item for item in manifest.get("summary_expectations", []) if item["sheet"] == sheet],
        "balance": [item for item in manifest.get("balance_expectations", []) if item["sheet"] == sheet],
    }


def inspect_sheet(
    archive: zipfile.ZipFile,
    part: str,
    strings: list[str],
    expectations: dict,
) -> dict:
    data_state = []
    for item in expectations["data"]:
        data_state.append({
            "spec": item,
            "key_col": col_number(item["key_column"]),
            "amount_col": col_number(item["amount_column"]) if item.get("amount_column") else None,
            "first_row": int(item["first_data_row"]),
            "last_row": int(item["last_data_row"]),
            "key_rows": set(),
            "amounts": {},
            "last_key_row": None,
        })
    formula_state = []
    for item in expectations["formula"]:
        formula_state.append({
            "spec": item,
            "columns": {col_number(column) for column in item["columns"]},
            "first_row": int(item["first_row"]),
            "last_row": int(item["last_row"]),
            "formula_cells": set(),
        })
    summary_cells = {item["cell"]: None for item in expectations["summary"]}
    for item in expectations["balance"]:
        for key in ("opening_cell", "credit_cell", "debit_cell", "closing_cell"):
            summary_cells[item[key]] = None
    filters: list[str] = []
    errors: list[dict] = []
    formula_count = 0

    with archive.open(part) as stream:
        for _, element in ET.iterparse(stream, events=("end",)):
            if element.tag == qname(MAIN_NS, "autoFilter"):
                if element.attrib.get("ref"):
                    filters.append(element.attrib["ref"])
                element.clear()
            elif element.tag == qname(MAIN_NS, "c"):
                address = element.attrib.get("r")
                if not address:
                    element.clear()
                    continue
                value = cell_value(element, strings)
                formula = element.find(qname(MAIN_NS, "f")) is not None
                if formula:
                    formula_count += 1
                col, row = split_cell(address)
                for state in data_state:
                    if col == state["key_col"] and value not in (None, ""):
                        state["last_key_row"] = max(state["last_key_row"] or 0, row)
                        if state["first_row"] <= row <= state["last_row"]:
                            state["key_rows"].add(row)
                    if state["amount_col"] and col == state["amount_col"] and state["first_row"] <= row <= state["last_row"]:
                        state["amounts"][row] = value
                for state in formula_state:
                    if (
                        formula
                        and state["first_row"] <= row <= state["last_row"]
                        and col in state["columns"]
                    ):
                        state["formula_cells"].add(address)
                if element.attrib.get("t") == "e":
                    for spec in expectations["errors"]:
                        if in_range(address, spec["range"]):
                            errors.append({"cell": address, "error": str(value)})
                            break
                if address in summary_cells:
                    summary_cells[address] = value
                element.clear()

    data_results = []
    for state in data_state:
        spec = state["spec"]
        amount_total = Decimal("0")
        invalid_amount_rows = []
        for row in state["key_rows"]:
            try:
                amount_total += decimal_value(state["amounts"].get(row))
            except InvalidOperation:
                invalid_amount_rows.append(row)
        data_results.append({
            "spec": spec,
            "actual_row_count": len(state["key_rows"]),
            "actual_last_data_row": state["last_key_row"],
            "actual_total": str(amount_total),
            "invalid_amount_rows": invalid_amount_rows,
        })
    formula_results = []
    for state in formula_state:
        spec = state["spec"]
        expected_cells = (
            int(spec["last_row"]) - int(spec["first_row"]) + 1
        ) * len(spec["columns"])
        actual_cells = len(state["formula_cells"])
        formula_results.append({
            "spec": spec,
            "actual_formula_cells": actual_cells,
            "expected_formula_cells": expected_cells,
            "coverage": actual_cells / expected_cells if expected_cells else 1.0,
        })
    return {
        "filters": filters,
        "errors": errors,
        "formula_count": formula_count,
        "data": data_results,
        "formulas": formula_results,
        "summary_cells": summary_cells,
    }


def pivot_facts(archive: zipfile.ZipFile, sheet_parts: dict[str, str], workbook_caches: set[str]) -> dict:
    names = set(archive.namelist())
    table_parts = sorted(name for name in names if re.fullmatch(r"xl/pivotTables/pivotTable\d+\.xml", name))
    cache_parts = sorted(name for name in names if re.fullmatch(r"xl/pivotCache/pivotCacheDefinition\d+\.xml", name))
    record_parts = sorted(name for name in names if re.fullmatch(r"xl/pivotCache/pivotCacheRecords\d+\.xml", name))

    linked_tables: set[str] = set()
    for part in sheet_parts.values():
        for target in read_relationships(archive, part).values():
            if target in table_parts:
                linked_tables.add(target)

    caches = []
    linked_records: set[str] = set()
    for part in cache_parts:
        root = ET.fromstring(archive.read(part))
        source = root.find(f".//{qname(MAIN_NS, 'worksheetSource')}")
        fields = root.find(qname(MAIN_NS, "cacheFields"))
        record_target = None
        for target in read_relationships(archive, part).values():
            if target in record_parts:
                record_target = target
                linked_records.add(target)
        record_root_count = None
        if record_target:
            record_root = ET.fromstring(archive.read(record_target))
            record_root_count = int(record_root.attrib.get("count", "0"))
        caches.append({
            "part": part,
            "source_sheet": source.attrib.get("sheet") if source is not None else None,
            "source_ref": source.attrib.get("ref") if source is not None else None,
            "record_count": int(root.attrib.get("recordCount", "0")),
            "records_part": record_target,
            "records_count": record_root_count,
            "refresh_on_load": root.attrib.get("refreshOnLoad") in {"1", "true", "True"},
            "field_count": int(fields.attrib.get("count", "0")) if fields is not None else None,
        })

    tables = []
    for part in table_parts:
        root = ET.fromstring(archive.read(part))
        location = root.find(qname(MAIN_NS, "location"))
        fields = root.find(qname(MAIN_NS, "pivotFields"))
        tables.append({
            "part": part,
            "name": root.attrib.get("name"),
            "cache_id": root.attrib.get("cacheId"),
            "location": location.attrib.get("ref") if location is not None else None,
            "field_count": int(fields.attrib.get("count", "0")) if fields is not None else None,
        })
    return {
        "tables": tables,
        "caches": caches,
        "record_parts": record_parts,
        "linked_tables": sorted(linked_tables),
        "linked_records": sorted(linked_records),
        "workbook_caches": sorted(workbook_caches),
        "relationships_valid": (
            set(table_parts) == linked_tables
            and set(cache_parts) == workbook_caches
            and set(record_parts) == linked_records
        ),
    }


def source_checks(manifest: dict) -> tuple[bool, list[dict]]:
    results = []
    valid = True
    for item in manifest.get("sources", []):
        path = Path(item["path"])
        exists = path.exists()
        actual_hash = sha256(path) if exists else None
        expected_hash = item.get("sha256")
        matches = exists and (not expected_hash or actual_hash.lower() == expected_hash.lower())
        valid = valid and matches
        results.append({**item, "exists": exists, "actual_sha256": actual_hash, "matches": matches})
    return valid, results


def values_equal(actual, expected) -> bool:
    try:
        return decimal_value(actual) == decimal_value(expected)
    except (InvalidOperation, ValueError):
        return str(actual) == str(expected)


def validate(template_path: Path, output_path: Path, manifest: dict | None) -> dict:
    with zipfile.ZipFile(template_path) as template_archive, zipfile.ZipFile(output_path) as output_archive:
        template_corrupt = template_archive.testzip()
        output_corrupt = output_archive.testzip()
        template_sheets, _, template_workbook_caches = workbook_map(template_archive)
        output_sheets, output_sheet_parts, output_workbook_caches = workbook_map(output_archive)
        template_pivots = pivot_facts(template_archive, workbook_map(template_archive)[1], template_workbook_caches)
        output_pivots = pivot_facts(output_archive, output_sheet_parts, output_workbook_caches)
        template_has_vba = "xl/vbaProject.bin" in template_archive.namelist()
        output_has_vba = "xl/vbaProject.bin" in output_archive.namelist()

        checks = {
            "zip_integrity": template_corrupt is None and output_corrupt is None,
            "sheet_order_preserved": output_sheets == template_sheets,
            "pivot_table_count_preserved": len(output_pivots["tables"]) == len(template_pivots["tables"]),
            "pivot_cache_count_preserved": len(output_pivots["caches"]) == len(template_pivots["caches"]),
            "pivot_relationships_valid": output_pivots["relationships_valid"],
            "vba_preserved": not template_has_vba or output_has_vba,
        }
        details: dict = {
            "template_sheets": template_sheets,
            "output_sheets": output_sheets,
            "template_pivots": template_pivots,
            "output_pivots": output_pivots,
            "template_has_vba": template_has_vba,
            "output_has_vba": output_has_vba,
        }

        if manifest is not None:
            sources = manifest.get("sources", [])
            data_expectations = manifest.get("data_expectations", [])
            error_scan_ranges = manifest.get("error_scan_ranges", [])
            pivot_contract = manifest.get("pivot", {})
            source_contract_valid = bool(sources) and all(
                item.get("role") and item.get("path") and item.get("sha256")
                for item in sources
            )
            pivot_contract_valid = all(
                key in pivot_contract
                for key in (
                    "expected_table_count",
                    "expected_cache_count",
                    "source_sheet",
                    "source_ref",
                )
            )
            checks["manifest_schema_valid"] = bool(
                manifest.get("report_date")
                and manifest.get("timezone")
                and source_contract_valid
                and data_expectations
                and error_scan_ranges
                and pivot_contract_valid
            )
            sources_valid, source_results = source_checks(manifest)
            checks["source_hashes_valid"] = sources_valid
            details["sources"] = source_results
            strings = shared_strings(output_archive)
            sheet_results = {}
            for sheet, part in output_sheet_parts.items():
                expectations = sheet_expectations(manifest, sheet)
                if any(expectations.values()):
                    sheet_results[sheet] = inspect_sheet(output_archive, part, strings, expectations)
            details["sheets"] = sheet_results

            data_ok = True
            formula_ok = True
            filter_ok = True
            errors_ok = True
            summary_ok = True
            balance_ok = True
            for sheet, result in sheet_results.items():
                for item in result["data"]:
                    spec = item["spec"]
                    data_ok = data_ok and item["actual_row_count"] == int(spec["expected_row_count"])
                    data_ok = data_ok and item["actual_last_data_row"] == int(spec["last_data_row"])
                    data_ok = data_ok and not item["invalid_amount_rows"]
                    if "expected_total" in spec:
                        data_ok = data_ok and values_equal(item["actual_total"], spec["expected_total"])
                for item in result["formulas"]:
                    formula_ok = formula_ok and item["coverage"] >= float(item["spec"].get("min_coverage", 1.0))
                expected_filters = {item["ref"] for item in sheet_expectations(manifest, sheet)["filters"]}
                filter_ok = filter_ok and expected_filters.issubset(set(result["filters"]))
                errors_ok = errors_ok and not result["errors"]
                for spec in sheet_expectations(manifest, sheet)["summary"]:
                    summary_ok = summary_ok and values_equal(result["summary_cells"].get(spec["cell"]), spec["expected_value"])
                for spec in sheet_expectations(manifest, sheet)["balance"]:
                    cells = result["summary_cells"]
                    try:
                        opening = decimal_value(cells.get(spec["opening_cell"]))
                        credits = decimal_value(cells.get(spec["credit_cell"]))
                        debits = decimal_value(cells.get(spec["debit_cell"]))
                        closing = decimal_value(cells.get(spec["closing_cell"]))
                        tolerance = decimal_value(spec.get("tolerance", "0.01"))
                        balance_ok = balance_ok and abs(opening + credits - debits - closing) <= tolerance
                    except InvalidOperation:
                        balance_ok = False
            checks.update({
                "data_expectations_valid": data_ok,
                "formula_coverage_valid": formula_ok,
                "filters_valid": filter_ok,
                "active_ranges_error_free": errors_ok,
                "summary_values_valid": summary_ok,
                "statement_balances_valid": balance_ok,
            })

            pivot_spec = manifest.get("pivot", {})
            expected_tables = int(pivot_spec.get("expected_table_count", len(template_pivots["tables"])))
            expected_caches = int(pivot_spec.get("expected_cache_count", len(template_pivots["caches"])))
            checks["pivot_counts_match_manifest"] = (
                len(output_pivots["tables"]) == expected_tables
                and len(output_pivots["caches"]) == expected_caches
            )
            source_sheet = pivot_spec.get("source_sheet")
            source_ref = pivot_spec.get("source_ref")
            checks["pivot_sources_current"] = all(
                cache["source_sheet"] == source_sheet and cache["source_ref"] == source_ref
                for cache in output_pivots["caches"]
            )
            source_width = parse_range(source_ref)[2] - parse_range(source_ref)[0] + 1 if source_ref else None
            checks["pivot_field_counts_valid"] = all(
                cache["field_count"] == source_width for cache in output_pivots["caches"]
            ) if source_width is not None else True
            if pivot_spec.get("require_refreshed_records"):
                source_rows = parse_range(source_ref)[3] - parse_range(source_ref)[1]
                checks["pivot_records_refreshed"] = all(
                    cache["record_count"] == source_rows
                    and cache["records_count"] == source_rows
                    and cache["records_part"] is not None
                    for cache in output_pivots["caches"]
                )
            if pivot_spec.get("require_refresh_on_load"):
                checks["pivot_refresh_on_load"] = all(
                    cache["refresh_on_load"] for cache in output_pivots["caches"]
                )
            expected_format = manifest.get("output_format")
            if expected_format:
                checks["output_format_valid"] = output_path.suffix.lower() == f".{expected_format.lower().lstrip('.')}"

        return {
            "pass": all(checks.values()),
            "mode": "production" if manifest is not None else "structure-only",
            "checks": checks,
            "details": details,
        }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--structure-only", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not args.manifest and not args.structure_only:
        parser.error("Production validation requires --manifest; use --structure-only only for an early preservation probe.")
    manifest = json.loads(args.manifest.read_text()) if args.manifest else None
    try:
        result = validate(args.template, args.output, manifest)
    except (KeyError, ValueError, InvalidOperation, ET.ParseError, zipfile.BadZipFile) as error:
        result = {"pass": False, "mode": "error", "checks": {}, "error": str(error)}
    if args.json:
        print(json.dumps(result, indent=2, default=str))
    else:
        for name, passed in result.get("checks", {}).items():
            print(f"{'PASS' if passed else 'FAIL'}  {name}")
        if result.get("error"):
            print(f"ERROR {result['error']}")
    return 0 if result.get("pass") else 1


if __name__ == "__main__":
    sys.exit(main())
