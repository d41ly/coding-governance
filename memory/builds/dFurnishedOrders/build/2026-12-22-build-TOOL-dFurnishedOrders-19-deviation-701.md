# TOOL-dFurnishedOrders-19 deviation 701 — the loop kit's placement reader admits the rows

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The files list names no file of the loop kit
- **After:** `read_scout_return` passes over the two fields in JSON and the two sections beside `key: value` lines, and its fixture return carries one row
- **Cause:** builder discovery
- **Reason:** The scout's return now holds `establishes`, which the reader refused as a key it does not know, so no placement could be recorded
- **Evidence:** `tools/loop/placement.py#read_scout_return`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
