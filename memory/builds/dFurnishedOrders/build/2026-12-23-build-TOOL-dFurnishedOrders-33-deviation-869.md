# TOOL-dFurnishedOrders-33 deviation 869 — the pass raised the assertion floor its New arm line leaves at none

**Serves:** deviation TOOL-dFurnishedOrders-33

- **Departs from:** `TOOL-dFurnishedOrders-33@rev-3` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** Each New arm line gives none as the floor to move
- **After:** The floor of tools/roles/adopt-roles.test.sh went from 415 to 416
- **Cause:** builder discovery
- **Reason:** The pass added assertions to the suite and raised the floor with them, so an arm that stops running is counted
- **Evidence:** commit 94198e3ffe, the FLOOR_ASSERTIONS lines of its diff
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-33
- **Made-by:** owner
- **Origin:** written
