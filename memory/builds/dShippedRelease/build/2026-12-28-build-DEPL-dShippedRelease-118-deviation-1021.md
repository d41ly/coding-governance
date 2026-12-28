# DEPL-dShippedRelease-118 deviation 1021 — both askers reach the rule through the one read of the rows

**Serves:** deviation DEPL-dShippedRelease-118

- **Departs from:** `DEPL-dShippedRelease-118@rev-4` [2]
- **Hand-off:** spec-to-code
- **Before:** S2 has the writer refuse the report and S3 has check_review_field print the term, each named as an asker of S1.
- **After:** derive_confirmed_rows asks check_row_verdicts ahead of its count and raises RowsUnjudged. The disposal and the close both read the rows there, so neither names the rule itself.
- **Cause:** builder discovery
- **Reason:** One call in the shared read cannot be left out by a third caller of the count.
- **Evidence:** `tools/loop/deploy_items.py#derive_confirmed_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-118
- **Made-by:** lease-dShippedRelease
- **Origin:** written
