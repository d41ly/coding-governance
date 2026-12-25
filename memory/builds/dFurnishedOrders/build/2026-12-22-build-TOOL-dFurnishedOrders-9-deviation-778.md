# TOOL-dFurnishedOrders-9 deviation 778 — the matrix JSON carries each role item's inputs and return

**Serves:** deviation TOOL-dFurnishedOrders-9

- **Departs from:** `TOOL-dFurnishedOrders-9@rev-5` [2. Scope S4]
- **Hand-off:** spec-to-code
- **Before:** With --json the verb prints the JSON derive_role_matrix returns
- **After:** The verb prints that object's keys beside a fourth fact, items, holding the inputs and return of each item a role acts in; derive_role_matrix itself returns the keys S1 names, and --role prints steps, that role and its items
- **Cause:** builder discovery
- **Reason:** The agent render needs both fields, and a second read of the declarations would derive them twice
- **Evidence:** `tools/loop/loop_items.py#run_matrix`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-9
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
