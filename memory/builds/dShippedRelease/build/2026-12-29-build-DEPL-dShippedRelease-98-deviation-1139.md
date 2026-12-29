# DEPL-dShippedRelease-98 deviation 1139 — the receipt check keeps one rule and one arm for each line it prints

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The spec touches no file of the run-gates kit and is silent on the shapes that its receipt check types.
- **After:** PASSWORD_RE of tools/run-gates/receipt_fields.py and the line only it printed are gone, since the block sees what it saw. check_source_arms of tools/run-gates/check-receipt.py keeps one address that holds a credential, and three that read as a path, and each other credential shape it typed is a row of the table.
- **Cause:** builder discovery
- **Reason:** An installed copy cannot read a table of gov's own suite, and a second typed list would drift from it. The suite reads every row through the same shipped reader instead.
- **Evidence:** `tools/run-gates/receipt_fields.py#check_release_field`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
