# TOOL-dFurnishedOrders-14 deviation 741 — the spawn guard holds a carried repair to the blob its stale mark names

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** spawn-guard.js changes by two exported names, and a carried fact whose source moved carries a stale mark
- **After:** its re-cut also compares a fact whose `stale=` names its own source with the blob that mark names
- **Cause:** builder discovery
- **Reason:** the re-cut refused every key whose source moved, so an open repair with a moved read source would have refused every spawn of the orders that carry it
- **Evidence:** `tools/roles/spawn-guard.js#checkFactKeys`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
