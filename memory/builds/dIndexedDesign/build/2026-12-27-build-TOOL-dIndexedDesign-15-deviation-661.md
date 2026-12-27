# TOOL-dIndexedDesign-15 deviation 661 — the foreign-row criterion reads the counted line

**Serves:** deviation TOOL-dIndexedDesign-15

- **Departs from:** `TOOL-dIndexedDesign-15@rev-7` [§6 AC3]
- **Hand-off:** spec-to-code
- **Before:** AC3 says context prints a foreign line naming both units and the path
- **After:** AC3 says context prints one line for the other build, with its overlaps and the unacknowledged ones counted
- **Cause:** review finding
- **Reason:** context counts overlaps per build since the fix pass, and the plant asserts that line
- **Evidence:** `tools/memory-tree/plan_streams.py#check_foreign_plant`
- **Risk:** additive
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-15
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
