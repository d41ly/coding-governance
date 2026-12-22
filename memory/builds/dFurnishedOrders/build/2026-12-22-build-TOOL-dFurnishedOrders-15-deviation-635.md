# TOOL-dFurnishedOrders-15 deviation 635 — the tester already read a question, in the tag spelling

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** S3 adds input:question to the tester's reads, and section 4 spells the three entries input:<name>.
- **After:** reads is unchanged: field.input.spec, field.input.diff? and field.input.question?, the tag spelling every role file uses.
- **Cause:** builder discovery
- **Reason:** a landed unit gave the tester the key before this pass, and both spellings parse to one key.
- **Evidence:** `tools/roles/agents/gov-tester.agent.md#reads`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
