# TOOL-dFurnishedOrders-43 deviation 712 — unit 40's ledger names AC1 without the AMENDED form

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S3 has the ledger of unit 40 answer its AC1 in the AMENDED form, naming AC1 of this unit
- **After:** the AC1 line of that ledger keeps its witness form and says AC1 of this unit replaces it
- **Cause:** builder discovery
- **Reason:** the form names the revision that changed the criterion, and no revision of TOOL-dFurnishedOrders-40 did; the deviation join would read the line as a revision no record joins
- **Evidence:** `tools/memory-tree/deviation_join.py#LEDGER`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
