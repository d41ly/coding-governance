# TOOL-dFurnishedOrders-20 deviation 828 — the return check that fails an unanswered problem is check_return

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S6 and AC4 name validate_return as the function that fails a return leaving a problem out
- **After:** roles_lib.check_return fails it through the ids read_upstream_rows answers; no function of the other name exists in the tree
- **Cause:** builder discovery
- **Reason:** The unit that owns the return check landed it under this name before this pass
- **Evidence:** `tools/roles/roles_lib.py#check_return`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
