# TOOL-dFurnishedOrders-19 deviation 698 — the return check evaluates the order schema's upstream property alone

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** `check_return` evaluates the whole return against the order's schema
- **After:** It evaluates the `upstream` property alone, since the template's own rules already grade every other field, a commit's existence among them
- **Cause:** builder discovery
- **Reason:** Over the whole schema each bad template field would be reported twice, once by the template and once by the schema, and the return check's arms hold one defect per plant
- **Evidence:** `tools/roles/roles_lib.py#check_return`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
