# DEPL-dShippedRelease-115 deviation 1015 — both askers reach the rule through the one read of the rows, which takes the verdict

**Serves:** deviation DEPL-dShippedRelease-115

- **Departs from:** `DEPL-dShippedRelease-115@rev-5` [2]
- **Hand-off:** spec-to-code
- **Before:** S2 has dispose-landing call check_report_table, and S3 has check_review_field call it.
- **After:** derive_confirmed_rows and derive_report_count take the verdict beside the facts, and the rows are read only after check_report_table passed. Both askers call those, so neither names the rule itself.
- **Cause:** builder discovery
- **Reason:** A call in each asker leaves a count that a third caller can take without the rule, and leaves the malformed test twice, the second of them never reached.
- **Evidence:** `tools/loop/deploy_items.py#derive_confirmed_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-115
- **Made-by:** lease-dShippedRelease
- **Origin:** written
