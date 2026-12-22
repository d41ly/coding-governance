# TOOL-dFurnishedOrders-32 deviation 792 — each later member alone is planted by the single-slot rows

**Serves:** deviation TOOL-dFurnishedOrders-32

- **Departs from:** `TOOL-dFurnishedOrders-32@rev-5` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S5 plants for each group entry one order handing every member and one handing each later member alone
- **After:** The row the arm already draws per slot is the order handing a later member alone, its kind now read from the members; the group rows hand every member, the first one last, and once more with the first member as text
- **Cause:** builder discovery
- **Reason:** A second plant of the same order would repeat a row, and the text order is the case the design reads headings for
- **Evidence:** `tools/roles/answered-calls.test.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-32
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
