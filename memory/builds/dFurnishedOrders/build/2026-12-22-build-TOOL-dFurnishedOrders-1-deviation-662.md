# TOOL-dFurnishedOrders-1 deviation 662 — the orienter's budget rises with its job

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S7]
- **Hand-off:** spec-to-code
- **Before:** The role file gains a mandatory value and a longer job
- **After:** Its budget key rises by the bytes its static block gained, so its headroom is unchanged
- **Cause:** builder discovery
- **Reason:** The block would pass its role-body budget, and the units before this one moved budgets the same way
- **Evidence:** `tools/roles/agents/gov-orienter.agent.md#budget`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
