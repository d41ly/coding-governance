# TOOL-dFurnishedOrders-23 deviation 770 — the arm plants every role of the index

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 plants the roles whose `verifies` is not empty, and `gov-builder`
- **After:** The arm plants every role the index names, so AC4 and S3 read one population and no role name is typed in it
- **Cause:** builder discovery
- **Reason:** AC4 asks for one payload per role and slot, and the wider population holds the one S3 names
- **Evidence:** `tools/roles/answered-calls.test.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
