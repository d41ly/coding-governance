# TOOL-dFurnishedOrders-47 deviation 728 — the files-touched list omits the records and the generated files

**Serves:** deviation TOOL-dFurnishedOrders-47

- **Departs from:** `TOOL-dFurnishedOrders-47@rev-2` [files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the deployer suite and the budgets file
- **After:** the pass also writes its acceptance ledger, these records, the generated symbol map and the generated memory indexes
- **Cause:** builder discovery
- **Reason:** a unit closes on its ledger, and a new function and a closed unit stale the generated files, which the brief has the same commit render
- **Evidence:** `tools/codebase-map/gen_map.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-47
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
