# TOOL-dFurnishedOrders-25 deviation 649 — the conf parser the spec cites by line has moved

**Serves:** deviation TOOL-dFurnishedOrders-25

- **Departs from:** `TOOL-dFurnishedOrders-25@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S4 and the reuse audit cite the memory-tree kit's parse_conf by a line range of its shared module
- **After:** The step calls parse_conf by name from that module; the function is unchanged and sits further down the file
- **Cause:** builder discovery
- **Reason:** The module grew after the spec's base, so the cited range holds other code
- **Evidence:** `tools/memory-tree/tree_lib.py#parse_conf`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-25
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
