# TOOL-dFurnishedOrders-19 deviation 707 — the ask that waited on this unit is kept open by a row

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The files list names no backlog file and the spec does not mention the ask deferred until this unit
- **After:** The build's `BACKLOG.md` gains one KEEP row for `TOOL-dBoundRoles-73`, whose closed build would otherwise hold an open ask nobody answered
- **Cause:** builder discovery
- **Reason:** Closing the unit releases that ask's hold, and the build index refuses a closed build's open ask with no such row
- **Evidence:** `memory/builds/dBoundRoles/BACKLOG.md#TOOL-dBoundRoles-73`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
