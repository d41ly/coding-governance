# TOOL-dFurnishedOrders-20 deviation 824 — the item is held to a tag's letters and is tested before the switch

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 exits 2 only for a missing item or a refused argument, naming neither the test nor its order
- **After:** The item must be letters, digits, dots, dashes and underscores and is refused with exit 2 before RUN_CLAIMS or stdin is read; stdin is read only with the switch on
- **Cause:** builder discovery
- **Reason:** The item is printed on the state line a renderer parses, so a line end in it could forge a state, and a caller with no stdin would hang the verb where nothing is read
- **Evidence:** `tools/unattended/unattended.sh#read_problems_for`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
