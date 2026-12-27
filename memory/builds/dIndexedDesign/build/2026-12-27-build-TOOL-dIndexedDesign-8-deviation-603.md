# TOOL-dIndexedDesign-8 deviation 603 — the fork join also refuses two records of one fork and a record of an open one

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** S8 states four joins and names no answer for two records of one unit and F-item, or for a record whose F-item carries no mark
- **After:** each of the two is a finding naming the record, and a class outside fact, preference and goal is admitted by no value of design.forks
- **Cause:** builder discovery
- **Reason:** a table keyed by unit and F-item would drop one of two records silently, and a record says its fork is resolved
- **Evidence:** `tools/memory-tree/design_lib.py#check_fork_records`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
