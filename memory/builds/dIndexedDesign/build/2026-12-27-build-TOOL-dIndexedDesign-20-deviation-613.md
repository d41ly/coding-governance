# TOOL-dIndexedDesign-20 deviation 613 — the affected units are printed on a line of their own

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 names one line per change, one per feature and one population line, and none holds the units AC2 has it name as affected
- **After:** each feature also prints an affected line, the value of the diff record's Affected field, ahead of its level line
- **Cause:** builder discovery
- **Reason:** AC2 reads the affected units from the output, and S5's two line shapes are kept as spelled
- **Evidence:** `tools/memory-tree/design_lib.py#run_reentry_verb`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
