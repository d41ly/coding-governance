# DEPL-dShippedRelease-136 deviation 1058 — a table with a row nobody judged is refused by that, ahead of the table rule

**Serves:** deviation DEPL-dShippedRelease-136

- **Departs from:** `DEPL-dShippedRelease-136@rev-4` [2 S2, 4 The empty case]
- **Hand-off:** spec-to-code
- **Before:** S2 and the table of section 4 fail a found-something verdict with no confirmed row, and say nothing of a table whose rows nobody judged.
- **After:** The rows are asked for a finding nobody judged first. Such a table prints how many are not adjudicated, whatever the verdict, and the rule of S2 answers only where every row is judged.
- **Cause:** builder discovery
- **Reason:** Both rules refuse it. Its remedy is to run the review again, and the line of S3 would send the reader after a row that was never lost.
- **Evidence:** `tools/loop/deploy_items.py#derive_confirmed_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-136
- **Made-by:** lease-dShippedRelease
- **Origin:** written
