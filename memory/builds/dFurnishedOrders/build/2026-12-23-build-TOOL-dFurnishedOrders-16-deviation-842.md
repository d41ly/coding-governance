# TOOL-dFurnishedOrders-16 deviation 842 — a fork hold names the unit where section 8 marks no F-item

**Serves:** deviation TOOL-dFurnishedOrders-16

- **Departs from:** `TOOL-dFurnishedOrders-16@rev-6` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 writes one hold row per open F-item, its item <unit>#<F-id>
- **After:** A FORKED unit whose section 8 has no open F-item to name is held as one row on the unit id itself
- **Cause:** builder discovery
- **Reason:** S4 states no item for that case, and holding nothing would refuse the dispatch while asking the owner no question
- **Evidence:** `tools/unattended/unattended.sh#verb_dispatch`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-16
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
