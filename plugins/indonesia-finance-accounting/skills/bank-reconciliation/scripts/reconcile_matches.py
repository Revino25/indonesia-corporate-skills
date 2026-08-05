#!/usr/bin/env python3
"""Deterministic evidence matching for normalized bank-reconciliation JSON."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

SETTLEMENT_ID = re.compile(r"(?i)\b(ms_[A-Za-z0-9]+)\b")


def money(value) -> Decimal:
    if value in (None, ""):
        return Decimal("0")
    return Decimal(str(value).replace(",", ""))


def money_text(value: Decimal) -> str:
    return format(value, "f")


def settlement_id(row: dict) -> str | None:
    explicit = row.get("settlement_id")
    if explicit:
        return str(explicit).lower()
    text = " ".join(str(row.get(key) or "") for key in ("description", "reference"))
    match = SETTLEMENT_ID.search(text)
    return match.group(1).lower() if match else None


def eligible_debit(row: dict) -> bool:
    return money(row.get("debit")) > 0 and money(row.get("credit")) == 0


def initialize(data: dict):
    internal = []
    for index, source in enumerate(data.get("internal", []), 1):
        row = dict(source)
        row.setdefault("row_id", f"INT-{index}")
        row["sof"] = str(row.get("sof") or "").upper()
        row["amount"] = money_text(money(row.get("amount")))
        row["status"] = "Open"
        row["reason"] = "No sufficient bank evidence"
        row["bank_row_ids"] = []
        internal.append(row)
    banks = {}
    for name, rows in data.get("banks", {}).items():
        bank = str(name).upper()
        normalized = []
        for index, source in enumerate(rows, 1):
            row = dict(source)
            row.setdefault("row_id", f"{bank}-{index}")
            row["debit"] = money_text(money(row.get("debit")))
            row["credit"] = money_text(money(row.get("credit")))
            row["settlement_id_normalized"] = settlement_id(row)
            row["status"] = "Unused"
            row["internal_row_ids"] = []
            normalized.append(row)
        banks[bank] = normalized
    return internal, banks


def assign(internal_rows, bank_rows, status, reason, difference=None):
    bank_ids = [row["row_id"] for row in bank_rows]
    internal_ids = [row["row_id"] for row in internal_rows]
    for row in internal_rows:
        row["status"] = status
        row["reason"] = reason
        row["bank_row_ids"] = bank_ids
        if difference is not None:
            row["difference"] = money_text(difference)
    bank_status = "Matched" if status == "Match" else status
    for row in bank_rows:
        row["status"] = bank_status
        row["internal_row_ids"] = internal_ids


def exact_id_matching(bank: str, internal: list[dict], bank_rows: list[dict]) -> None:
    internal_by_id = defaultdict(list)
    bank_by_id = defaultdict(list)
    for row in internal:
        if row["sof"] == bank and settlement_id(row):
            internal_by_id[settlement_id(row)].append(row)
    for row in bank_rows:
        if row["settlement_id_normalized"]:
            bank_by_id[row["settlement_id_normalized"]].append(row)

    for identifier, internal_candidates in internal_by_id.items():
        evidence = [row for row in bank_by_id.get(identifier, []) if eligible_debit(row)]
        if len(internal_candidates) != 1:
            assign(internal_candidates, evidence, "Review", "Duplicate internal settlement ID")
            continue
        current = internal_candidates[0]
        exact = [row for row in evidence if money(row["debit"]) == money(current["amount"])]
        if len(exact) == 1 and len(evidence) == 1 and exact[0]["status"] == "Unused":
            assign([current], exact, "Match", "Exact debit, settlement ID, and amount")
        elif len(exact) > 1 or len(evidence) > 1:
            assign([current], evidence, "Review", "Multiple bank candidates for settlement ID")
        elif len(evidence) == 1:
            difference = money(evidence[0]["debit"]) - money(current["amount"])
            assign([current], evidence, f"Different Rp{money_text(difference)}", "Settlement ID found but amount differs", difference)


def exact_windows(rows: list[dict], target: Decimal) -> list[list[dict]]:
    candidates = []
    left = 0
    total = Decimal("0")
    for right, row in enumerate(rows):
        total += money(row["debit"])
        while total > target and left <= right:
            total -= money(rows[left]["debit"])
            left += 1
        if total == target and left <= right:
            candidates.append(rows[left:right + 1])
    return candidates


def nobu_matching(internal: list[dict], bank_rows: list[dict]) -> None:
    batches = defaultdict(list)
    batch_order = []
    for row in internal:
        if row["sof"] != "NOBU":
            continue
        batch = str(row.get("batch_id") or "")
        if batch not in batches:
            batch_order.append(batch)
        batches[batch].append(row)
    eligible = []
    for row in bank_rows:
        description = str(row.get("description") or "").upper()
        if (
            eligible_debit(row)
            and "BI FAST OUT" in description
            and "FEE" not in description
            and "BIAYA" not in description
        ):
            eligible.append(row)
    used: set[str] = set()
    for batch in batch_order:
        internal_rows = batches[batch]
        target = sum((money(row["amount"]) for row in internal_rows), Decimal("0"))
        candidates = [
            window for window in exact_windows(eligible, target)
            if not any(row["row_id"] in used for row in window)
            and all(row["status"] == "Unused" for row in window)
        ]
        if len(candidates) == 1:
            window = candidates[0]
            used.update(row["row_id"] for row in window)
            assign(internal_rows, window, "Match", f"Unique exact Nobu batch window for {batch}")
        elif len(candidates) > 1:
            evidence = [row for window in candidates for row in window]
            unique_evidence = list({row["row_id"]: row for row in evidence}.values())
            assign(internal_rows, unique_evidence, "Review", f"Multiple exact Nobu windows for {batch}")
            for row in internal_rows:
                row["candidate_windows"] = [[item["row_id"] for item in window] for window in candidates]


def danamon_amount_review(internal: list[dict], bank_rows: list[dict]) -> None:
    for current in internal:
        if current["sof"] != "DANAMON" or current["status"] != "Open":
            continue
        candidates = []
        for row in bank_rows:
            description = str(row.get("description") or "").upper()
            if (
                row["status"] == "Unused"
                and eligible_debit(row)
                and "BI FAST TRF" in description
                and money(row["debit"]) == money(current["amount"])
            ):
                candidates.append(row)
        if candidates:
            assign([current], candidates, "Review", "Amount/rail candidate without exact settlement identifier")


def summarize(internal: list[dict]) -> dict:
    summary = defaultdict(lambda: defaultdict(lambda: {"count": 0, "amount": Decimal("0")}))
    for row in internal:
        bucket = summary[row["sof"]][row["status"]]
        bucket["count"] += 1
        bucket["amount"] += money(row["amount"])
    return {
        bank: {
            status: {"count": values["count"], "amount": money_text(values["amount"])}
            for status, values in statuses.items()
        }
        for bank, statuses in summary.items()
    }


def reconcile(data: dict) -> dict:
    internal, banks = initialize(data)
    if "NOBU" in banks:
        nobu_matching(internal, banks["NOBU"])
    for bank, rows in banks.items():
        if bank != "NOBU":
            exact_id_matching(bank, internal, rows)
    if "DANAMON" in banks:
        danamon_amount_review(internal, banks["DANAMON"])
    return {
        "report_date": data.get("report_date"),
        "internal_results": internal,
        "bank_results": banks,
        "summary": summarize(internal),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        result = reconcile(data)
    except (KeyError, ValueError, InvalidOperation, json.JSONDecodeError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 1
    args.output.write_text(json.dumps(result, indent=2))
    print(json.dumps({"output": str(args.output), "internal_rows": len(result["internal_results"])}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
