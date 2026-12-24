# TOOL-dFurnishedOrders-7 deviation 737 — the policy value is applied at the route and never handed to the role

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§4 The arm]
- **Hand-off:** spec-to-code
- **Before:** under `return` or `ask` the role stops with `contradicted`
- **After:** the value picks the route of whichever form the role returned, and the role is not told the value
- **Cause:** builder discovery
- **Reason:** no scope item adds the key to a work order, so a role may finish with a repair row under any value
- **Evidence:** `tools/roles/handoff.py#print_repair_routes`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
