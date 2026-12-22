# TOOL-dFurnishedOrders-1 deviation 657 — a cited path also loses a symbol tail, and a record never cites itself

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S2]
- **Hand-off:** spec-to-code
- **Before:** Only a line tail is cut off a code span
- **After:** A symbol tail is cut too, and the record's own path is left out of its sources
- **Cause:** builder discovery
- **Reason:** The method now cites code as path and symbol, so a line-only cut would miss every current citation
- **Evidence:** `tools/codebase-map/map_lib.py#read_cited_paths`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
