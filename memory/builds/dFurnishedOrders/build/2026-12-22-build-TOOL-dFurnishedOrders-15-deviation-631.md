# TOOL-dFurnishedOrders-15 deviation 631 — the tester's mandatory value is shortened, and the charter's roster is re-rendered

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** section 4 keeps the mandatory value the earlier units set, gives a longer description, and lists no charter render.
- **After:** mandatory reads: no — when Test, a fix pass or a probe asks. AGENTS.md and its row in .governance/instructions.lock are re-rendered.
- **Cause:** builder discovery
- **Reason:** with the spec's description and the old mandatory value the tester's roster line runs past ROSTER_LINE_MAX, which the roster verb refuses at with no policy kit.
- **Evidence:** `tools/roles/handoff.py#print_roster`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
