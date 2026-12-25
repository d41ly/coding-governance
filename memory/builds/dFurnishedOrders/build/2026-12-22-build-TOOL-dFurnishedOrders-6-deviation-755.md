# TOOL-dFurnishedOrders-6 deviation 755 — the refusal renders from a message unit

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [The refusal]
- **Hand-off:** spec-to-code
- **Before:** The refusal is one sentence the hook spells, with the call, the block and the key inside it.
- **After:** The refusal is the message unit `unit.hooks.answered-calls.answered-call.refused`, with the call, the block and the key on lines below it.
- **Cause:** builder discovery
- **Reason:** Every hook refusal renders from the instruction units, and the wiring check joins a pack's declared rules with its rendered messages.
- **Evidence:** `tools/roles/instructions.toml#unit.hooks.answered-calls.answered-call.refused`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
