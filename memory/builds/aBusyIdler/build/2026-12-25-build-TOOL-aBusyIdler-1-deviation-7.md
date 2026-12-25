# TOOL-aBusyIdler-1 deviation 7 — the table of checks lacks the routed-commits leg

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-3` [4. Design, What each check answers]
- **Hand-off:** spec-to-code
- **Before:** the table lists five checks, and none of them reads a deviation record of the close
- **After:** a sixth row: `routed commits name a specced unit` refuses, at the closing bar and the push, a `spec-to-code` record whose spec has not moved past the revision it departs from, read at `tools/memory-tree/deviation_join.py#read_unfolded_records`; it accepts the close that folds the record, and it does not read a `spec-revised` one
- **Cause:** review finding
- **Reason:** item 2 of the closing review: a close made as the rule said passed every listed check and failed the closing bar
- **Evidence:** `tools/memory-tree/deviation_join.py`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
