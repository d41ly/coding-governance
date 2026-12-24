# TOOL-dFurnishedOrders-16 deviation 845 — paths written beyond the Files touched list

**Serves:** deviation TOOL-dFurnishedOrders-16

- **Departs from:** `TOOL-dFurnishedOrders-16@rev-6` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no README of the run-log kit and no generated map file
- **After:** The pass also writes tools/runlog/README.md, its command table, and the re-rendered memory/map/generated/symbols.json
- **Cause:** builder discovery
- **Reason:** The new turns verb is a command that README lists, and every new function stales the symbol map
- **Evidence:** `tools/runlog/runlog.py#cmd_turns`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-16
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
