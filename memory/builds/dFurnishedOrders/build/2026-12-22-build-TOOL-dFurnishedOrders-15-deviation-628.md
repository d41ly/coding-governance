# TOOL-dFurnishedOrders-15 deviation 628 — a return table with no outcome is no arm

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1 has derive_return_arms return a triple per return table and states no rule for one that declares no outcome.
- **After:** derive_return_arms yields no triple for a table that declares no outcome and refuses nothing for it.
- **Cause:** builder discovery
- **Reason:** the run decided it for TOOL-dFurnishedOrders-31, which makes such a table a field table.
- **Evidence:** `tools/roles/roles_lib.py#derive_return_arms`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
