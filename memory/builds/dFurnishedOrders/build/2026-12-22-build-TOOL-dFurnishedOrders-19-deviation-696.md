# TOOL-dFurnishedOrders-19 deviation 696 — the establishes field is composed by a field-table loader, not by the arm factory

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** `derive_return_arms` composes the `[return.establishes]` table into every role's template
- **After:** `load_return_fields` reads each `[return.<name>]` table declaring no `outcome` and `load_return_template` closes a role's own template with it; the renderer, the return check and R2 of the catalogue checker read that
- **Cause:** builder discovery
- **Reason:** The arm factory as built yields only tables declaring an `outcome`, and the brief keeps it that way, so the table is no arm and the factory composes nothing from it
- **Evidence:** `tools/roles/roles_lib.py#derive_return_arms`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
