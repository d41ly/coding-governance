# TOOL-dFurnishedOrders-63 deviation 872 — the suite's shell-role row is left to the main loop's widen record

**Serves:** deviation TOOL-dFurnishedOrders-63

- **Departs from:** `TOOL-dFurnishedOrders-63@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists memory/project/shell-role.txt, whose row for the suite this unit moves, and names no widen record
- **After:** The arm grows the suite and its row is unmoved in the pass commit; the main loop runs the widen door after it, which writes the row and its record together
- **Cause:** builder discovery
- **Reason:** The door writes a widen record beside the row, a path outside the declared write set, and a row moved by hand would cite a record that is not its own
- **Evidence:** `tools/memory-tree/ratchet.py#run_widen`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-63
- **Made-by:** owner
- **Origin:** written
