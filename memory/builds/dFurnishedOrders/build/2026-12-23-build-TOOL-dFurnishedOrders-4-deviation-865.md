# TOOL-dFurnishedOrders-4 deviation 865 — the build harness suite's assertion floor fell by nine with the prebuild arms

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-4` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** The New arm line of unattended-build.test.sh names no move of the suite's assertion floor
- **After:** FLOOR_ASSERTIONS went from 1144 to 1135, since the retired prebuild arms left with their assertions
- **Cause:** builder discovery
- **Reason:** A floor above the assertions that stand would red the suite, and the spec retires the arms the count stood on
- **Evidence:** `tools/workflows/unattended-build.test.sh#FLOOR_ASSERTIONS` at commit 8d07fb0a5f
- **Risk:** editorial
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** owner
- **Origin:** written
