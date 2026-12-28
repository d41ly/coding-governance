# DEPL-dShippedRelease-130 deviation 1039 — the verb refuses what would leave a record that disposes nothing

**Serves:** deviation DEPL-dShippedRelease-130

- **Departs from:** `DEPL-dShippedRelease-130@rev-4` [2 S2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 refuses an empty reason and prints what stands on a landing disposed already.
- **After:** A blank reason and one that reads - are refused. Where the pin refuses, the verb says why and builds a report with no range, and writes it only where test_report_names_landing admits one, which it does for no landing until DEPL-dShippedRelease-131. A record of the landing that says something else is not written over.
- **Cause:** builder discovery
- **Reason:** The harness writes - for an empty cell, so the reader answers it as none. A report that dispose-landing refuses for its range would stand in the reviews folder with nothing to dispose it.
- **Evidence:** `tools/loop/deploy_items.py#run_reason_disposal`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-130
- **Made-by:** lease-dShippedRelease
- **Origin:** written
