# TOOL-dFurnishedOrders-4 deviation 644 — the retire-prebuild step also names the retired instruction units

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** The step's surfaces hold the workflow argument alone
- **After:** The surfaces also name the instruction units the paragraph rendered from
- **Cause:** builder discovery
- **Reason:** The step gate reds an instruction unit that vanishes with no step or change record naming it
- **Evidence:** `tools/govkit/step_gate.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
