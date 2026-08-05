# Matching rules

## Evidence requirements

Require positive debit direction and use evidence in this order:

1. Exact settlement ID + exact amount + eligible date/window.
2. Exact bank reference mapped to a settlement ID + exact amount.
3. Unique, non-overlapping batch window with exact total and valid chronology.

Amount-only evidence never receives `Match`. Use `Review` even when the amount is unique.

## Universal controls

- Match each internal row and bank row at most once.
- Preserve original row IDs and source references in the audit output.
- Flag duplicate settlement IDs, duplicate bank references, and multiple candidates as `Review`.
- Reject credits, fee rows, reversals, and unrelated transfers from settlement debit candidates.
- Use decimal arithmetic; never binary floating-point comparisons.

## Nobu

- Select debit rows whose description proves the settlement rail, such as `BI FAST OUT`.
- Exclude fee/biaya rows and unrelated transfers.
- Build exact contiguous candidate windows for each current batch total.
- Require exactly one eligible candidate after chronology and non-overlap controls.
- If zero candidates exist, leave open. If multiple exist, use `Review` and list every candidate range.
- Record bank first/last row, transaction count, total, and descriptions.

## BCA

- Extract case-insensitive settlement IDs matching `ms_[A-Za-z0-9]+` from `Keterangan`.
- Require bank debit, exact ID, exact amount, and one-to-one uniqueness.
- Use `Different RpX` when the ID matches but amount differs; exclude it from matched subtotals.
- Do not absorb Rp325 or another small difference as a fee without explicit fee evidence.

## BNI

- Extract the settlement ID from `Description`.
- Require debit direction, exact ID, exact amount, and uniqueness.
- Retain the template's bank-side remarks style.

## Danamon

- Prefer exact settlement ID or explicit bank reference.
- A unique exact `BI FAST TRF itr` amount without identifier is `Review`, not `Match`.
- Never aggregate INHOUSE debits into a match solely because the total is close.

## BNC, Mandiri, and BRI

- Apply debit + exact-ID/reference + exact-amount matching when identifiers exist.
- Treat undocumented template-specific statuses as open until their evidence rule is established.
- Leave related internal rows open when statements are missing.

## Special cases

- Cross-bank transfer: require paired debit/credit evidence across both accounts.
- Split settlement: require all components to be uniquely tied to one internal row.
- Reversal: link original and reversal before classifying the net settlement.
- Cross-day settlement: document source date, posting date, and next-day evidence; do not label pending by inference.
