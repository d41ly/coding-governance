# DEPL-dShippedRelease-101 deviation 1129 — the help page, the record's path and the symbol map change with the rollback

**Serves:** deviation DEPL-dShippedRelease-101

- **Departs from:** `DEPL-dShippedRelease-101@rev-3` [4 Files touched, 5]
- **Hand-off:** spec-to-code
- **Before:** Three files are touched, and no surface a reader of help/ meets changes.
- **After:** help/upgrade-steps.md says which rollbacks are held to install.from and what an update with no --to installs. tools/govkit/upgrade_steps.py gains derive_rollback_path, and memory/map/generated/symbols.json and the build's generated indexes are rendered again.
- **Cause:** builder discovery
- **Reason:** The page said that a rollback is never refused. The record's file name had one writer and gained a reader, so the two share one function.
- **Evidence:** `tools/govkit/upgrade_steps.py#derive_rollback_path`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-101
- **Made-by:** lease-dShippedRelease
- **Origin:** written
