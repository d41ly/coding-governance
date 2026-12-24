# TOOL-dFurnishedOrders-35 deviation 675 — the lines the spec cites have moved

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1, the design and the reuse audit cite the tool-root test, the by-path load precedent and the project-owned rows by line
- **After:** The step calls `derive_tool_root` by name, through the `load_module` it already held; the function and its refusal are unchanged
- **Cause:** builder discovery
- **Reason:** The cited files grew after the spec base, so the cited lines hold other code
- **Evidence:** `tools/govkit/govkit.py#derive_tool_root`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
