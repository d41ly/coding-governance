# TOOL-dIndexedDesign-20 deviation 614 — the diff record carries its cause line

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S4, §4 A diff record]
- **Hand-off:** spec-to-code
- **Before:** the record's example holds a Serves line and no cause, its literal kept by a census marker
- **After:** the writer and the plants write a Caused-by line under each Serves line, so no marker is owed
- **Cause:** builder discovery
- **Reason:** the cause census asks each record writer for the line, and a record without one is an orphan
- **Evidence:** `tools/memory-tree/design_lib.py#write_reentry_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
