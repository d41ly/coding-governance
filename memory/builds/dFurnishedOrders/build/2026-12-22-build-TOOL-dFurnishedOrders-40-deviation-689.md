# TOOL-dFurnishedOrders-40 deviation 689 — the seams the spec cites by line have moved, one of them to another module

**Serves:** deviation TOOL-dFurnishedOrders-40

- **Departs from:** `TOOL-dFurnishedOrders-40@rev-2` [reuse audit]
- **Hand-off:** spec-to-code
- **Before:** the prefix reader, the descriptor read and the token resolver are cited at lines of `govkit.py`
- **After:** they are reached by name through the by-path govkit load; the prefix reader is defined in `upgrade_steps.py` and bound back onto govkit
- **Cause:** builder discovery
- **Reason:** the engine grew and its argv resolution moved after the base of the spec; each name still answers what the spec says of it
- **Evidence:** `tools/govkit/upgrade_steps.py#target_context`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-40
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
