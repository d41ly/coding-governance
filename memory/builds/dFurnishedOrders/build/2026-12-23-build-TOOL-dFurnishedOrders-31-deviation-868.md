# TOOL-dFurnishedOrders-31 deviation 868 — the pass raised the assertion floor its New arm line leaves at none

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-4` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** Each New arm line gives none as the floor to move
- **After:** The floor of tools/roles/adopt-roles.test.sh went from 350 to 352
- **Cause:** builder discovery
- **Reason:** The pass added assertions to the suite and raised the floor with them, so an arm that stops running is counted
- **Evidence:** commit 3adfc8fea8, the FLOOR_ASSERTIONS lines of its diff
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** owner
- **Origin:** written
