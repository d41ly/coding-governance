# TOOL-dFurnishedOrders-15 deviation 632 — fixtures outside the files-touched list price the probe line

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names no path under tools/loop but loop.toml, and section 7 names the new arm alone.
- **After:** the fixture role's ceiling in tools/loop/factories.py and the planted role's budget in adopt-roles.test.sh rise by the probe line's bytes, and arm 56 replaces the tester's slices line where it added a second one.
- **Cause:** builder discovery
- **Reason:** every role's static block grew by that line, and the tester now declares slices, so the three fixtures would have failed on their own staging.
- **Evidence:** `tools/loop/factories.py#NEW_ARGV`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
