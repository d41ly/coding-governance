# TOOL-dFurnishedOrders-11 deviation 797 — each registration also prints its key fields

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** Each object of the registrations verb holds population, home and seeded
- **After:** Each object also holds fields, the key fields in row order
- **Cause:** builder discovery
- **Reason:** A row prints no field names, so without them the slot could not tell a path from a cited path or find the count
- **Evidence:** `tools/lib/legacy_ledger.py#cmd_registrations`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
