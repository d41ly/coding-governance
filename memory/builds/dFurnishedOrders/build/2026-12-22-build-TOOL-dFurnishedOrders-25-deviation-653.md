# TOOL-dFurnishedOrders-25 deviation 653 — the files-touched list omits the unit's own records

**Serves:** deviation TOOL-dFurnishedOrders-25

- **Departs from:** `TOOL-dFurnishedOrders-25@rev-2` [files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the step program and the deployer suite alone
- **After:** The pass also writes the unit's acceptance ledger, its spec's status header and these deviation records
- **Cause:** builder discovery
- **Reason:** The build closes a unit on its ledger and its header, both in the pass commit
- **Evidence:** `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-25-1-acceptance-ledger.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-25
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
