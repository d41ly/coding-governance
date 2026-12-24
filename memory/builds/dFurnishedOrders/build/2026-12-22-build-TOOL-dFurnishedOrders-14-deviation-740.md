# TOOL-dFurnishedOrders-14 deviation 740 — a repair is carried until its ask is closed or declined, whatever its status between

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** the carry keeps the rows whose status reads OPEN
- **After:** it keeps every row `--asks` lists, which leaves out CLOSED and WONTDO alone
- **Cause:** builder discovery
- **Reason:** §4 and the goal end the carry when the record is fixed; an ask a unit picked up reads INPROGRESS while the record is still wrong, so an OPEN test would hand the false fact again
- **Evidence:** `tools/roles/handoff.py#read_open_repairs`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
