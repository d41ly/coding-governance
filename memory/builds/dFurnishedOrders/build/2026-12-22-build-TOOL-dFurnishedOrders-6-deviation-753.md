# TOOL-dFurnishedOrders-6 deviation 753 — the method and state classes have no live producer

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [S4, S5]
- **Hand-off:** spec-to-code
- **Before:** The hook finds a handed method slice in the work order, and a handed git state value in its fact lines.
- **After:** The hook reads both there, and no work order rendered today holds either: unit 8 renders the slices into the agent file, and no producer cuts a `cmd:` key over a git command.
- **Cause:** builder discovery
- **Reason:** The agent file on disk is no proof of the text a running agent was started with, so the hook reads the transcript alone, and both classes wait for a producer.
- **Evidence:** `tools/roles/answered-calls.js#readHandedSlices`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
