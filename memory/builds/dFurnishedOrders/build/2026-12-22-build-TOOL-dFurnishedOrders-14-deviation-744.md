# TOOL-dFurnishedOrders-14 deviation 744 — the reader of the open repairs lives in handoff.py, beside the ask reader it shares

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** `read_open_repairs(root, memory_root)` in roles_lib.py
- **After:** `read_open_repairs(root, notes)` in handoff.py, over `extract_repair_asks`, which `read_open_repair` now shares
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-7 landed the ask-row reader and `run_memory_tool` there, and the verb finds the memory root itself
- **Evidence:** `tools/roles/handoff.py#extract_repair_asks`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
