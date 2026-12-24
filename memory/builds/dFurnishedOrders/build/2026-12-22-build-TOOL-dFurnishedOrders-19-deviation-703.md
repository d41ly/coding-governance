# TOOL-dFurnishedOrders-19 deviation 703 — the reuse scout's budget grows by the bytes of the new field

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The design renders the field into every agent file and names no budget
- **After:** `gov-reuse-scout.agent.md` declares a budget larger by what its rendered return line gained and by nothing else
- **Cause:** builder discovery
- **Reason:** The scout's static block sat at its budget, and every other role's headroom holds the new words
- **Evidence:** `tools/roles/agents/gov-reuse-scout.agent.md#budget`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
