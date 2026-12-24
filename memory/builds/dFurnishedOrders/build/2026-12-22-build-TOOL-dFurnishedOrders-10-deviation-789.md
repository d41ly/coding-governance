# TOOL-dFurnishedOrders-10 deviation 789 — the files the commit also carries

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [4. Files touched]
- **Hand-off:** spec-to-code
- **Before:** eight files under `tools/` and `help/`
- **After:** those eight, with the generated symbol map, the generated lists of the memory tree, this spec status line, the acceptance ledger and these records
- **Cause:** builder discovery
- **Reason:** the added functions stale the symbol map and the status flip stales the lists, and the commit hooks hold each to its render
- **Evidence:** `memory/map/generated/symbols.json`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
