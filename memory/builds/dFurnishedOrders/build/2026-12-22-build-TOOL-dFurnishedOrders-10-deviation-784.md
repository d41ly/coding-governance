# TOOL-dFurnishedOrders-10 deviation 784 — the matrix is read through the reader unit 9 landed

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [2. Scope S7]
- **Hand-off:** spec-to-code
- **Before:** the matrix verb is run as a subprocess of its own through `resolve_kit_dir`
- **After:** check_metric_items calls `roles_lib.read_item_matrix`, which finds the loop kit by the same resolver and runs the same verb; with no loop kit it prints its own note on stderr beside the `matrix unarmed` one
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-9 landed that reader after the spec was written, and a second one would be a copy
- **Evidence:** `tools/roles/roles_lib.py#read_item_matrix`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
