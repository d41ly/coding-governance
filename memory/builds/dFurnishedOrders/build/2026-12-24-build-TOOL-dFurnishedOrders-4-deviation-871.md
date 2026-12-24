# TOOL-dFurnishedOrders-4 deviation 871 — the roles adopter suite's assertion floor rose by five

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-5` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** The New arm line of adopt-roles.test.sh names no move of the suite's assertion floor
- **After:** FLOOR_ASSERTIONS went from 309 to 314, for the assertions the new arm adds
- **Cause:** builder discovery
- **Reason:** A floor below the assertions that stand would let the new arm's cases be lost unseen
- **Evidence:** `tools/roles/adopt-roles.test.sh#FLOOR_ASSERTIONS` at commit 8d07fb0a5f
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** owner
- **Origin:** written
