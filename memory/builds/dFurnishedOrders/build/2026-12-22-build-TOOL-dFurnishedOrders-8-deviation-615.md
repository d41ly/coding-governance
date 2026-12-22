# TOOL-dFurnishedOrders-8 deviation 615 — gov-planner carried a re-verification order the spec does not list

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** S8 lists the orders to delete in the spec writer, the researcher, the builder and the session role.
- **After:** gov-planner's order to verify each claim about current code is deleted too, keeping its line on a record and the code disagreeing.
- **Cause:** builder discovery
- **Reason:** dBoundRoles added that line after the spec's base, and AC6 says no order survives in a role file.
- **Evidence:** `tools/roles/agents/gov-planner.agent.md`, its first method bullet
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
