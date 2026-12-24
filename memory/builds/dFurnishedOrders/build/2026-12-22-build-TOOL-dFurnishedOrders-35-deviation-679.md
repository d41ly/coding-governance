# TOOL-dFurnishedOrders-35 deviation 679 — unit 25's ledger names AC2 without the AMENDED form

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S4 has the ledger of unit 25 answer its AC5 in the AMENDED form, naming AC2 of this unit
- **After:** The AC5 line of that ledger keeps its witness form and says AC2 of this unit replaces it
- **Cause:** builder discovery
- **Reason:** The form names the revision that changed the criterion, and no revision of TOOL-dFurnishedOrders-25 did; the deviation join would read the line as a revision no record joins
- **Evidence:** `tools/memory-tree/deviation_join.py#LEDGER`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
