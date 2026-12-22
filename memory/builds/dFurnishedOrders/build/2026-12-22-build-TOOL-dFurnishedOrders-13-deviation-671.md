# TOOL-dFurnishedOrders-13 deviation 671 — the orienter's budget rises with its job

**Serves:** deviation TOOL-dFurnishedOrders-13

- **Departs from:** `TOOL-dFurnishedOrders-13@rev-3` [S6]
- **Hand-off:** spec-to-code
- **Before:** The role file gains the cell in its job
- **After:** Its budget key rises by the bytes its static block gained, so its headroom is unchanged
- **Cause:** builder discovery
- **Reason:** The block would pass its role-body budget, as it did for the units before this one
- **Evidence:** `tools/roles/agents/gov-orienter.agent.md#budget`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
