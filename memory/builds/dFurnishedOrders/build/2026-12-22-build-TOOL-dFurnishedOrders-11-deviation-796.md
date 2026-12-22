# TOOL-dFurnishedOrders-11 deviation 796 — a home holding only an unarmed line is not seeded

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** The seeded value is true wherever a file sits at the home
- **After:** It is false for an absent home and for one whose head says unarmed, which seed writes where nothing measured the population
- **Cause:** builder discovery
- **Reason:** The read verb answers such a home with no row and a clean exit, so the slot would call an unarmed check clean, the red case of AC3
- **Evidence:** `tools/lib/legacy_ledger.py#read_home_state`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
