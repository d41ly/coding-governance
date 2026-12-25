# TOOL-dFurnishedOrders-6 deviation 761 — the wiring suite's fixture gains the merger

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** The arm of AC9 stages a settings file lacking the entry in the suite's existing roles fixture.
- **After:** The arm also copies the merger into that fixture, ahead of the return-check rows, which could not read ok without it.
- **Cause:** builder discovery
- **Reason:** The wiring check reads a fragment only through the merger, and the fixture held none, so every fragment there read as declaring no hook path.
- **Evidence:** `tools/check-wiring.sh#read_fragment_keys`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
