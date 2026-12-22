# TOOL-dFurnishedOrders-31 deviation 748 — the filter and the field table's render had already landed

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1 adds the outcome condition to `derive_return_arms` and S2 a branch to `render_role`, with `roles_lib.py` and the agent renders among the files touched
- **After:** Both rules were in the tree before this pass, the filter from `TOOL-dFurnishedOrders-15` and the shared fields from `TOOL-dFurnishedOrders-19`, so the pass writes the suite's cases that hold them and changes neither the library nor a render
- **Cause:** builder discovery
- **Reason:** the build brief had unit 15 yield no triple for a table with no outcome, and unit 19 needed the field on every template
- **Evidence:** `tools/roles/roles_lib.py#load_return_fields`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
