# TOOL-dFurnishedOrders-31 deviation 752 — the template line is rendered by render_role_fields

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S2, the inventory and the reuse audit place the template line in `render_role`, by a line number of the base
- **After:** `render_role_fields` renders it, over `load_return_template`, and `render_role` only composes the file
- **Cause:** builder discovery
- **Reason:** the spec cites the tree at its base by line
- **Evidence:** `tools/roles/roles_lib.py#render_role_fields`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
