# TOOL-dFurnishedOrders-43 deviation 713 — the files-touched list omits the records and the generated map

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the step program and the deployer suite alone
- **After:** the pass also writes its acceptance ledger, these records, one line of the ledger of unit 40 and the generated symbol map
- **Cause:** builder discovery
- **Reason:** a unit closes on its ledger, and a new function stales the symbol map, which the brief has the same commit render
- **Evidence:** `tools/codebase-map/gen_map.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
