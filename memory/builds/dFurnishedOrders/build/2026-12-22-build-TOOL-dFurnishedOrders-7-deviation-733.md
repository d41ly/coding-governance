# TOOL-dFurnishedOrders-7 deviation 733 — arm 58's shipped and composed cases name the new arm

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the new arms are one in the roles suite and one in the build-index selftest
- **After:** the arm-factory arm's two cases that listed every shipped arm list the repair arm too
- **Cause:** builder discovery
- **Reason:** both cases compared the whole list of shipped arms, so a table added to the schema reds them
- **Evidence:** `tools/roles/adopt-roles.test.sh#arm 58`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
