# TOOL-dFurnishedOrders-4 deviation 645 — the unit harness hands no bug-classes block

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S5 has the harness's prompt tell the builder to act on its work order's bug-classes block
- **After:** The sentence names that block and then, where none was handed, the classes the spec names under its own sub-head
- **Cause:** builder discovery
- **Reason:** The harness hands the brief and the spec as facts and no rendered work order, so the block alone would order a check of nothing
- **Evidence:** `tools/workflows/unattended-unit.js#PROMPT`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
