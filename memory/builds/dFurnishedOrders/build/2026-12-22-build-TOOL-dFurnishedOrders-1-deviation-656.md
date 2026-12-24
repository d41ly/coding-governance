# TOOL-dFurnishedOrders-1 deviation 656 — the staleness rule takes the scope keyword the dossier read gained

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S1]
- **Hand-off:** spec-to-code
- **Before:** measure_claim_staleness takes commits, owner and claimed
- **After:** It takes a scope keyword too, and an anchored dossier calls it a second time over its unanchored paths
- **Cause:** builder discovery
- **Reason:** measure_dossier_staleness gained scope and anchors after the spec's base, and one rule has to serve both
- **Evidence:** `tools/codebase-map/map_lib.py#measure_claim_staleness`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
