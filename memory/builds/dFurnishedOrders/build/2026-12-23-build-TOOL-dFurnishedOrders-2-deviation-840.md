# TOOL-dFurnishedOrders-2 deviation 840 — the prompt writer's budget rises by the bytes its text gained

**Serves:** deviation TOOL-dFurnishedOrders-2

- **Departs from:** `TOOL-dFurnishedOrders-2@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The design adds sentences to the role body and names no budget
- **After:** The role file declares a budget larger by the bytes its rendered agent file gained and by nothing else
- **Cause:** builder discovery
- **Reason:** A role shipped over its budget is a defect in an install whose caps refuse, and a warning on every run here
- **Evidence:** `tools/roles/agents/gov-prompt-writer.agent.md#budget`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-2
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
