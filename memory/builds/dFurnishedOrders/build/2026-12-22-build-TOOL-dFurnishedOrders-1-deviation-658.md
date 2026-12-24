# TOOL-dFurnishedOrders-1 deviation 658 — the verb names one more unmeasured record

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S3]
- **Hand-off:** spec-to-code
- **Before:** A record is unmeasured when untracked, never committed or in a shallow clone
- **After:** A tracked record missing from the working tree is unmeasured too, and the verb reads git's own top level as its root
- **Cause:** builder discovery
- **Reason:** The verb reads the record's text from the working tree, so a deleted file has none to read
- **Evidence:** `tools/codebase-map/map_diff.py#measure_stale_records`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
