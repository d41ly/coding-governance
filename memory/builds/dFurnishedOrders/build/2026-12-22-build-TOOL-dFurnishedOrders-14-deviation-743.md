# TOOL-dFurnishedOrders-14 deviation 743 — a carried repair's fact line is no handed range

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§2 S4]
- **Hand-off:** spec-to-code
- **Before:** every fact line whose key opens `blob:` is a handed range
- **After:** one classed `claimed` is left out by both readers; only a carried repair gives a `blob:` key that class
- **Cause:** builder discovery
- **Reason:** its body is a finding and not the lines its key names, so a read of those lines is not answered by it and must run
- **Evidence:** `tools/roles/roles_lib.py#read_handed_ranges`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
