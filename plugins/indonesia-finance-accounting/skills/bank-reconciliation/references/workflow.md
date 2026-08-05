# Workflow reference

## Phase 0: preflight

1. Classify FinOps source, template, and bank statements.
2. Extract report date, bank, account suffix, statement period, file size, and SHA-256 hash.
3. Reject duplicate bank/date/account files unless one is explicitly designated as replacement.
4. Confirm every statement covers the settlement date and expected posting window.
5. Check opening balance + credits - debits = closing balance when balances are provided.
6. Detect whether the template contains native pivots, external links, or VBA.
7. Round-trip an untouched copy through the proposed workbook engine. Do not continue if required objects are lost.

## Source mapping

Filter FinOps `Validation Check` to the exact report date and map by header:

| Validation Check | Internal Data |
|---|---|
| Settlement Date | Settlement Date |
| Batch_ID | Batch_ID |
| Merchant ID | Merchant ID |
| Merchant Name | Merchant Name |
| Settlement ID | Settlement ID |
| Count | Count |
| Final Settlement Amount | Final Settlement Amount |
| Settlement Type | Settlement Type |
| SOF | SOF |
| Channel | Channel |
| Payment Method | Payment Method |

Generate current remarks from evidence; never copy prior-period remarks.

## Date handling

- Default to Asia/Jakarta unless the source explicitly establishes another timezone.
- Resolve Excel serials and UTC timestamps before filtering.
- Reconcile selected row count and amount total to `Validation Check`.
- Keep one report date per workbook unless explicitly instructed otherwise.

## Normalized reconciliation JSON

Write typed amounts as strings to avoid floating-point errors:

```json
{
  "report_date": "2026-07-24",
  "internal": [
    {"row_id":"INT-1","settlement_id":"ms_abc","batch_id":"NS 4","sof":"BCA","amount":"12687123","payment_method":"INHOUSE"}
  ],
  "banks": {
    "BCA": [
      {"row_id":"BCA-10","date":"2026-07-24","description":"... ms_abc ...","debit":"12687448","credit":"0","reference":""}
    ]
  }
}
```

Retain source filename and original row number when available.

## Bank-tab routing

- Nobu -> `Nobu`
- BCA -> `BCA`
- BNI -> `BNI`
- Danamon -> `Danamon`
- BNC -> `BNC`
- Mandiri -> `MANDIRI`
- BRI -> `BRI`

Leave internal rows open when a required statement is missing.

## Template editing

1. Copy the template without changing extension.
2. Clear prior-period source rows only.
3. Retain headers, formulas, styles, filters, names, validations, hidden helpers, VBA, and relationships.
4. Populate current rows and extend formula/style patterns only through active ranges.
5. Update all pivot cache worksheet sources to the current `Internal Data` range.
6. Refresh pivots in Excel-native mode and save updated caches.
7. Reconcile summary totals to the internal source.

## Cross-bank and fee evidence

- Pair cross-bank transfers only when both debit and credit sides, dates, amounts, accounts, and references support the transfer.
- Classify a difference as a fee only when a separate fee entry or bank rule is supplied.
- Keep reversals, split settlements, and cross-day settlements as `Review` until their complete transaction chain is evidenced.
