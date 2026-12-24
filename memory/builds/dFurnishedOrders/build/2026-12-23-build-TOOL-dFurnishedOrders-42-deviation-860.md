# TOOL-dFurnishedOrders-42 deviation 860 — both shell suites raise their floors

**Serves:** deviation TOOL-dFurnishedOrders-42

- **Departs from:** `TOOL-dFurnishedOrders-42@rev-6` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** The New arm lines of adopt-roles.test.sh and unattended.test.sh name no floor to move
- **After:** FLOOR_ASSERTIONS of both suites and FLOOR_SHARD_4 of the unattended one rise by the assertions each arm adds
- **Cause:** builder discovery
- **Reason:** Each suite pins its executed count, and an arm added below the pin could be skipped with nothing going red
- **Evidence:** `tools/roles/adopt-roles.test.sh#check_arm`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-42
- **Made-by:** owner
- **Origin:** written
