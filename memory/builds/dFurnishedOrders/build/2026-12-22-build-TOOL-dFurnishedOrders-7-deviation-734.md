# TOOL-dFurnishedOrders-7 deviation 734 — a found line spelling the pointer arrow is refused

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S1]
- **Hand-off:** spec-to-code
- **Before:** `found` is non-empty, one line and free of the separator
- **After:** it is also free of the ` → ` arrow
- **Cause:** builder discovery
- **Reason:** an ask row's text ends at that arrow, so the filed row would read its tail as a pointer; S10 counts on S1 to refuse whatever splits a row
- **Evidence:** `tools/roles/roles_lib.py#check_repair_fields`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
