# TOOL-dFurnishedOrders-72 deviation 880 — the hold row a stubbed owner answer leaves is dropped before the asked-live arms

**Serves:** deviation TOOL-dFurnishedOrders-72

- **Departs from:** `TOOL-dFurnishedOrders-72@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S2 restores the run-state file before the owner-turn dispatch alone, and names no other arm of the blocks above it
- **After:** The row the stubbed bare owner answer writes for the same fork is removed from the run-state file before the window arms and before the copy the asked-live block restores
- **Cause:** builder discovery
- **Reason:** With the row keyed by item and kind that standing row answers for every later attended dispatch, so the announce arm would find no row of its own and read red
- **Evidence:** `tools/unattended/unattended.test.sh#run_stub_dispatch`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-72
- **Made-by:** owner
- **Origin:** written
