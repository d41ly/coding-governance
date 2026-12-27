# TOOL-dIndexedDesign-16 deviation 701 — where the units a blocked audit names cannot be told apart is spelled out

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-10` [§2 S9]
- **Hand-off:** spec-to-code
- **Before:** S9 holds each unit the blockers name on their Specs lines, and every pinned unit where that cannot be told, and names no case of it
- **After:** the reader asks each blocker item for a line of its own that holds known unit ids alone and one pinned unit, reads a wrapped line whole, and compares the tally with the items and the raw ids their headings list; a revision pin or a trailing mark on an id leaves it unread, which holds every pinned unit
- **Cause:** builder discovery
- **Reason:** the review's round 2, H1 and M1: a token that did not read released its unit, and an item over two findings held every unit; the fix asked for both a stripped revision pin and an arm that holds every unit on one, and the stricter reading is built
- **Evidence:** `tools/memory-tree/gen_build_index.py#read_blocked_units`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
