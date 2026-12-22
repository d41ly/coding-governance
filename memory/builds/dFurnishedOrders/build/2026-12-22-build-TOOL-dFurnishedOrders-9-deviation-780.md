# TOOL-dFurnishedOrders-9 deviation 780 — the roles whose block outgrew their budget declare the bytes it gained

**Serves:** deviation TOOL-dFurnishedOrders-9

- **Departs from:** `TOOL-dFurnishedOrders-9@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The design renders a block into the agent files and names no budget
- **After:** The role files whose static block passed its budget with the new block declare a budget larger by the bytes that block gained and by nothing else
- **Cause:** builder discovery
- **Reason:** A role shipped over its budget is a defect in an install whose caps refuse, and a warning on every run here
- **Evidence:** `tools/roles/agents/gov-builder.agent.md#budget`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-9
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
