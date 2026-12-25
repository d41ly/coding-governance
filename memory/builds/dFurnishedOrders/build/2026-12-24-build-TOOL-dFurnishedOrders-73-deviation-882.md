# TOOL-dFurnishedOrders-73 deviation 882 — the facts call of the hook's suite leaves out the work order slot, which no input flag supplies

**Serves:** deviation TOOL-dFurnishedOrders-73

- **Departs from:** `TOOL-dFurnishedOrders-73@rev-1` [S2]
- **Hand-off:** spec-to-code
- **Before:** one `handoff.py facts` call covers every `input:` slot a shipped role reads and `input:code`
- **After:** the call covers every such slot but `input:work-order`, which the verb refuses since only `render --for` fills it, and a comment of the suite says so
- **Cause:** builder discovery
- **Reason:** a call naming that slot exits with a usage error, so no order would be cut
- **Evidence:** `tools/roles/handoff.py#INPUT_NAMES`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-73
- **Made-by:** owner
- **Origin:** written
