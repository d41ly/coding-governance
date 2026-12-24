# TOOL-dFurnishedOrders-9 deviation 779 — the render reads the whole matrix once in place of one call per role

**Serves:** deviation TOOL-dFurnishedOrders-9

- **Departs from:** `TOOL-dFurnishedOrders-9@rev-5` [2. Scope S5]
- **Hand-off:** spec-to-code
- **Before:** The block holds the row of the --role call, one subprocess per role at render
- **After:** read_item_matrix runs matrix --json once per process and kit, and each block is its own role's row of that answer
- **Cause:** builder discovery
- **Reason:** Each call composes the items and the roles again, so a call per role would add that cost for every role to each render and to the catalogue leg
- **Evidence:** `tools/roles/roles_lib.py#read_item_matrix`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-9
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
