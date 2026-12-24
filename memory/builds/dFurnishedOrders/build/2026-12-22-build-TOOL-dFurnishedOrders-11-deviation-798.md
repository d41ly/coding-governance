# TOOL-dFurnishedOrders-11 deviation 798 — the index run count is of bare runs

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** The stub index program has run once after the three renders
- **After:** It has run bare once, and the reuse slot of a unit's order runs the same program again with its own flag
- **Cause:** builder discovery
- **Reason:** The reuse slot asks the program for the unit's scout record on every render naming a unit, under each value of the key
- **Evidence:** `tools/roles/handoff.py#read_reuse_slot`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
