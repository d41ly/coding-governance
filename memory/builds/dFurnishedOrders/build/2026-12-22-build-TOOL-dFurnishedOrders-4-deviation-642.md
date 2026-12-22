# TOOL-dFurnishedOrders-4 deviation 642 — the unit harness's probe passed the retired key

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S5's reader list names the build harness, its suite and the caller of the hand-out
- **After:** unit-harness-probe.js drops the checklist argument from its base call and joins the write set
- **Cause:** builder discovery
- **Reason:** The review suite runs that probe over the real harness, which now refuses the key before any spawn
- **Evidence:** `tools/workflows/unit-harness-probe.js#runUnit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
