# TOOL-dFurnishedOrders-4 deviation 637 — the unit harness's prompt text is rendered from instruction units

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S5 edits the per-pass instruction and the prebuild paragraph inside unattended-unit.js, at line numbers
- **After:** The paragraphs' instruction units are removed and the orders section's last unit re-worded, their template sections cut, and the PROMPTS region re-rendered; both source files join the write set
- **Cause:** builder discovery
- **Reason:** The harness's prompts moved into rendered units after the spec was measured, and a hand edit of the region is drift
- **Evidence:** `tools/workflows/instructions.toml#unit.harness.unattended-unit.orders.p5`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
