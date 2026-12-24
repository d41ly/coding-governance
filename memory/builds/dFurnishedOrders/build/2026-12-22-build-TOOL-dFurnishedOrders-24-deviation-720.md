# TOOL-dFurnishedOrders-24 deviation 720 — a refusal or a probe answers the rows it was handed in the return check too

**Serves:** deviation TOOL-dFurnishedOrders-24

- **Departs from:** `TOOL-dFurnishedOrders-24@rev-4` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** The inventory changes `render_return_schema` and `check_return_schema` alone, and criterion 3 has a refusal under an order handing a row name that row as dropped
- **After:** `check_return` grades `upstream` on every outcome wherever the order hands rows, where unit 19 graded it on an arm only when the return carried it
- **Cause:** builder discovery
- **Reason:** The return check exempted an arm from its rows by a rule unit 19 recorded for this unit to settle, so the criterion could not hold with the two named functions changed alone
- **Evidence:** `tools/roles/roles_lib.py#check_return`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-24
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
