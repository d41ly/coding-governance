# TOOL-dFurnishedOrders-43 deviation 709 — the engine seams the spec cites by line have moved

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1, section 4 and section 10 cite `resolve_entry`, `resolve_dests`, `target_context` and `read_shipped_descriptors` by line of the deployer engine
- **After:** each is reached by name through the step load of the engine; `target_context` is defined in the upgrade steps module and bound back onto the engine
- **Cause:** builder discovery
- **Reason:** units landed since the base of the spec moved every line it cites
- **Evidence:** `tools/govkit/upgrade_steps.py#target_context`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
