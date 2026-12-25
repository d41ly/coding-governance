# TOOL-dFurnishedOrders-1 deviation 661 — the main loop spawns the scout from a rendered work order

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S8]
- **Hand-off:** spec-to-code
- **Before:** The spawn's prompt names the owner's message and the session id
- **After:** The engine says to render the work order with those two as its question, and to run the steps inline where no build folder exists to render it under
- **Cause:** builder discovery
- **Reason:** The spawn guard refuses a role spawn whose prompt is not a rendered handoff, and a render needs a build folder
- **Evidence:** `tools/roles/spawn-guard.js#checkHandoffSpawn`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
