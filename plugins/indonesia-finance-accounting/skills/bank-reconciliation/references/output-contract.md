# Output contract

## Structure and fidelity

- Preserve template sheet order and required workbook objects.
- Match headers, colors, number formats, formulas, filters, freeze panes, helpers, and visible layout.
- Preserve `.xlsm` extension and `vbaProject.bin` when the template has VBA.
- Do not use a Google Sheets round-trip when native Excel fidelity is required.

## Native PivotTable gate

- Preserve the exact PivotTable and cache-definition counts.
- Preserve workbook-to-cache and worksheet-to-pivot relationships.
- Require every cache `worksheetSource` to equal the manifest source sheet/range.
- Require pivot cache records/counts to match current internal rows when `require_refreshed_records` is true.
- Require refresh-on-open when cached records are intentionally not refreshed.
- Verify pivot locations, names, cache IDs, and source field count.
- Reject hardcoded/static replacements of `Summary` or `Sheet2`.

## Formula and filter gate

- Require formula coverage for every manifest-declared sheet/column/active row.
- Reject errors in all manifest active ranges by cell address, regardless of template baseline.
- Require exact manifest filter references.
- Reject formulas extending to the full Excel column when the template pattern can be safely bounded.

## Data and total gate

- Reconcile exact report-date internal row count and amount total.
- Reconcile each bank-tab expected row count and optional debit/credit totals.
- Reconcile `Match`, `Different`, `Review`, open, and grand totals.
- Require summary/pivot grand total to equal internal total.
- Require statement balance equations when available.

## Visual and delivery gate

- Render every sheet and inspect key totals, exception rows, and pivot outputs.
- Deliver only when `verify_recon_workbook.py --manifest ...` exits 0.
- List material exceptions; do not describe open items as pending without explicit evidence.
