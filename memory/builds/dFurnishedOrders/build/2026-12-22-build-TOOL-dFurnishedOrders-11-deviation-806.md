# TOOL-dFurnishedOrders-11 deviation 806 — the reuse scout's house-index sentence drops its limit

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The quoted role text ends its handed-index sentence with a limit against running the program
- **After:** The quoted role text ends that sentence `read that copy instead.`, and the next one, opening `Otherwise run`, says when the program runs
- **Cause:** design defect
- **Reason:** The role check refuses a limit in a role's body and holds the role to its size ceiling
- **Evidence:** `tools/roles/agents/gov-reuse-scout.agent.md`
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
