# TOOL-dIndexedDesign-14 deviation 579 — the bug-class mode prints each name with its record, cut at the cap

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§2 S11]
- **Hand-off:** spec-to-code
- **Before:** `--bug-classes` prints one name per line
- **After:** It prints one `<class> TAB <record>` line per class, at most `BUG_CLASS_CAP` of them
- **Cause:** builder discovery
- **Reason:** S11 also has a refused name raise an error naming the scout record, which the caller could not know from the name alone; the cut makes the slot read searched-empty under the dark cap even over a record that breaks it
- **Evidence:** tools/memory-tree/tree_lib.py#read_scout_classes
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
