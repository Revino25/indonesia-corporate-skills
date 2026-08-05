---
name: bank-reconciliation
description: Create, update, analyze, and validate date-specific Bank vs Internal Data settlement reconciliation workbooks from FinOps Validation Check data and bank statements. Use for merchant settlement reconciliation, bank-versus-ledger working papers, Nobu/BCA/BNI/Danamon/BNC/Mandiri/BRI matching, unexplained bank differences, cross-bank settlement evidence, or template-based reports that must preserve native Excel PivotTables, formulas, filters, macros, and formatting.
---

# Bank Reconciliation

Produce one audit-ready workbook per settlement date. Use deterministic matching and manifest-driven QA. Never deliver a static summary as an equivalent substitute for a native PivotTable.

## Default Operating Context — Indonesia

- Use Bahasa Indonesia for explanations and exception notes unless the user requests another language.
- Use IDR/Rupiah with exact decimal arithmetic and `Asia/Jakarta` as the default timezone.
- Interpret Indonesian statement conventions carefully: debit is money leaving the bank account, credit is money entering it, and `dd/mm/yyyy` is the default ambiguous date format.
- Treat BI-FAST, RTGS, SKN, ALTO, switching references, and Indonesian bank account identifiers as evidence only when the supplied source supports the interpretation.
- Keep bank-specific rules evidence-driven; never infer settlement state from a narration fragment alone.

## Required companion workflow

Use `spreadsheets:Spreadsheets` for workbook inspection, editing, rendering, and export. Read its required references before changing a workbook. When native pivots or VBA cannot survive the standalone engine, obtain approval for an Excel-native path before processing data.

## Mandatory controls

- Copy the reference workbook; never rebuild it from a blank workbook when preservation is required.
- Preserve sheet order, formulas, styles, filters, names, relationships, VBA, PivotTables, and pivot caches.
- Produce a separate workbook and QA manifest for every requested date.
- Select only the exact report date from FinOps `Validation Check`.
- Copy complete supplied bank-statement data to the corresponding bank tab.
- Require debit direction plus identifier and amount evidence for transaction-level matches.
- Treat identifier/amount differences as exceptions.
- Treat ambiguous or amount-only candidates as `Review`, not `Match`.
- Never infer `Pending`, fees, reversals, or interbank transfers without supplied evidence.
- Stop delivery when production validation fails.

## Execution workflow

1. Read [references/workflow.md](references/workflow.md) and inventory inputs by date, bank, account, format, and coverage period.
2. Inspect and render the template. Record workbook objects, formulas, pivot sources, filters, hidden helpers, and VBA presence.
3. Run an early preservation probe: round-trip an untouched copy through the intended engine and run the structural validator. If pivots/VBA are lost, choose an approved Excel-native path before continuing.
4. Create a per-date QA manifest using [references/qa-manifest.md](references/qa-manifest.md). Record source file hashes, expected rows/totals, active ranges, formula coverage, filters, and pivot source range.
5. Validate statement account, period coverage, duplicate files, transaction direction, and opening/closing balance equation where available.
6. Normalize internal and bank rows to JSON. Keep original identifiers, descriptions, row numbers, and source filenames.
7. Read [references/matching-rules.md](references/matching-rules.md), then run `scripts/reconcile_matches.py`. Do not promote `Review` or open items manually without additional evidence.
8. Copy the template once per date. Replace only source rows and extend formulas/styles through the manifest range.
9. Update and refresh native pivots. Do not hardcode `Summary` or `Sheet2`.
10. Reconcile internal, bank, matched, different, review, and open totals.
11. Read [references/output-contract.md](references/output-contract.md), render every sheet, and fix visual defects.
12. Run `scripts/verify_recon_workbook.py --manifest ...` against every output. Deliver only on exit code 0.

## Status vocabulary

- `Match` — evidence is unique, debit-directed, and amount-exact.
- `Different RpX` — identifier is found but bank amount differs by X.
- `Review` — plausible but ambiguous evidence, including amount-only candidates.
- Blank/open — no sufficient bank evidence or statement.
- Template-specific match text — retain only when the same documented evidence rule applies.

Use `Pending` only when an operational source explicitly confirms pending status.

## Output behavior

- Follow the template filename/date convention and target format.
- Preserve `.xlsm` when the template contains VBA.
- Do not use Google Sheets as the final fidelity target for native Excel pivots unless the user accepts conversion risk.
- Report material exceptions with date, bank, settlement ID/batch, internal amount, bank amount, difference, and evidence gap.
- Cite only final workbooks; keep manifests and normalized JSON as supporting audit artifacts unless requested.

## Resources

- [references/workflow.md](references/workflow.md): preflight, mapping, normalization, and execution sequence.
- [references/matching-rules.md](references/matching-rules.md): evidence rules and ambiguity controls.
- [references/qa-manifest.md](references/qa-manifest.md): mandatory production validation schema.
- [references/output-contract.md](references/output-contract.md): pivot, formula, total, and visual gates.
- `scripts/reconcile_matches.py`: deterministic matching core for normalized JSON.
- `scripts/verify_recon_workbook.py`: manifest-driven OOXML and value validator.
- `scripts/test_reconcile_matches.py` and `scripts/test_verify_recon_workbook.py`: regression tests.
