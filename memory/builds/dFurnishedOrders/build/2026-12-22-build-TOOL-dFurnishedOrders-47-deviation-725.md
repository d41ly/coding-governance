# TOOL-dFurnishedOrders-47 deviation 725 — the budget row has grown, so the apply is added to it

**Serves:** deviation TOOL-dFurnishedOrders-47

- **Departs from:** `TOOL-dFurnishedOrders-47@rev-2` [S3]
- **Hand-off:** spec-to-code
- **Before:** the `govkit selftest` row holds the price of its worst reading alone and is re-priced to one and a half times that reading plus the apply seconds
- **After:** one and a half times the apply seconds is added to the row as it stands, and the note names both inputs; the result is over what the formula of S3 gives
- **Cause:** builder discovery
- **Reason:** units of other builds have added their own priced runs to the row since the base of the spec, and setting the row to the formula would drop them; AC3 asks for at least the formula
- **Evidence:** `tools/run-gates/selftest-budgets.txt#govkit selftest`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-47
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
