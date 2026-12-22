# TOOL-dFurnishedOrders-8 deviation 614 — the declared slice sets follow the bodies as they stand, not the design's table

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** the table gives the reviewer, the skeptic and the synthesizer the Tier-2 pattern alone, and gives the architect and the planner nothing.
- **After:** the three also declare M6, the architect declares M2 and the planner M5; gov-tester declares none, which TOOL-dFurnishedOrders-15 adds.
- **Cause:** builder discovery
- **Reason:** the rule S1 states is that a role declares the sections its body cites, and those bodies gained these citations after the spec's base.
- **Evidence:** `tools/roles/agents/gov-reviewer.agent.md`, `tools/roles/agents/gov-architect.agent.md` and `tools/roles/agents/gov-planner.agent.md`, each body naming the build method
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
