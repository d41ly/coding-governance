# TOOL-dFurnishedOrders-1 deviation 655 — the engine's size row and its decision row are left to the main loop

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [rollout]
- **Hand-off:** spec-to-code
- **Before:** The pass that takes the engine past its size row raises the row and logs the decision
- **After:** The engine is past its row and the raise is owed: the pass writes neither the row nor the decision
- **Cause:** builder discovery
- **Reason:** The driver refuses a pass that declares the decision log, a shared record, and the limits file's fourth raise term wants the decision before or with the raise
- **Evidence:** `.unattended.conf#SHARED_RECORDS`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
