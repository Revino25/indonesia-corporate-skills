# QA manifest

Create one JSON manifest per output. Production validation requires this file.

```json
{
  "report_date": "2026-07-24",
  "timezone": "Asia/Jakarta",
  "output_format": "xlsx",
  "sources": [
    {"role":"finops","path":"/abs/finops.xlsx","sha256":"..."},
    {"role":"BCA","path":"/abs/bca.csv","sha256":"..."}
  ],
  "data_expectations": [
    {
      "sheet":"Internal Data",
      "first_data_row":5,
      "last_data_row":291,
      "key_column":"A",
      "expected_row_count":287,
      "amount_column":"G",
      "expected_total":"126540021282"
    },
    {
      "sheet":"BCA",
      "first_data_row":6,
      "last_data_row":700,
      "key_column":"A",
      "expected_row_count":695
    }
  ],
  "formula_expectations": [
    {"sheet":"BCA","columns":["C","D","I"],"first_row":6,"last_row":700,"min_coverage":1.0}
  ],
  "filter_expectations": [
    {"sheet":"BCA","ref":"A5:J700"}
  ],
  "error_scan_ranges": [
    {"sheet":"Internal Data","range":"A1:O291"},
    {"sheet":"BCA","range":"A1:J700"}
  ],
  "pivot": {
    "expected_table_count":2,
    "expected_cache_count":2,
    "source_sheet":"Internal Data",
    "source_ref":"A4:L291",
    "require_refreshed_records":true,
    "require_refresh_on_load":false
  },
  "summary_expectations": [
    {"sheet":"Summary","cell":"G19","expected_value":"126540021282"}
  ],
  "balance_expectations": [
    {"sheet":"Danamon","opening_cell":"F3","credit_cell":"P1","debit_cell":"O1","closing_cell":"G3","tolerance":"0.01"}
  ]
}
```

Rules:

- Store money as decimal strings.
- Use absolute source paths and SHA-256 hashes.
- Include every populated bank tab in `data_expectations`.
- Define formula expectations only for columns intended to contain formulas.
- Include every active source/helper range in `error_scan_ranges`.
- Add `balance_expectations` when opening, debit, credit, and closing totals are available.
- Set `require_refreshed_records` true for final Excel-refreshed output.
- If cached pivots are not refreshed, require `refreshOnLoad=1` and disclose that Excel must refresh on open.
