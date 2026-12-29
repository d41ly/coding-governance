# DEPL-dShippedRelease-104 deviation 1131 — a receipt writer is read by three signs, so _cmd_update is in the population

**Serves:** deviation DEPL-dShippedRelease-104

- **Departs from:** `DEPL-dShippedRelease-104@rev-3` [2 S3, 6 AC3]
- **Hand-off:** spec-to-code
- **Before:** The enumeration walks for each function building an envelope, a dict literal holding both gov_commit and kits.
- **After:** A function is a writer too where it stores a gov_commit into a receipt or calls write_install_receipt, so _cmd_update is listed beside _cmd_apply and _cmd_adopt.
- **Cause:** builder discovery
- **Reason:** _cmd_update builds no envelope and rewrites the receipt it read, so the one sign passes it over, and passes over a later verb written the same way.
- **Evidence:** `tools/govkit/selftest.py#read_receipt_writers`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-104
- **Made-by:** lease-dShippedRelease
- **Origin:** written
