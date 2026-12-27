# TOOL-aFittedClock-1 deviation 2 — a pack wired from another fragment does not join the merge

**Serves:** deviation TOOL-aFittedClock-1

- **Departs from:** TOOL-aFittedClock-1@rev-1 [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** a wired fragment is a receipt row whose file exists and whose fragment name has a row in the pack table.
- **After:** that row must also hold no fragment key, as an older vintage wrote it, or one equal to the receipt row's path. This covers the join alone: a later apply counts every receipt fragment as landed and replaces an adopter's pack of the same name with gov's, as at the base.
- **Cause:** review finding
- **Reason:** matching by name alone, a landed settings-merge.py replaced an adopter's own pack with gov's pack of that name.
- **Evidence:** the own-pack cases of check_fragment_wiring, called directly, fail over a8f6d2ac1f and pass over this change.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of DEPL-aFittedClock-3 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFittedClock-1
- **Made-by:** owner
- **Origin:** written
