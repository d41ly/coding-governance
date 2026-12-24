# TOOL-dFurnishedOrders-40 deviation 690 — the files-touched list omits the records the pass writes

**Serves:** deviation TOOL-dFurnishedOrders-40

- **Departs from:** `TOOL-dFurnishedOrders-40@rev-2` [files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the step program and the deployer suite alone
- **After:** the pass also writes its acceptance ledger and these records; the status header of its spec and the generated lists are the main loop's
- **Cause:** builder discovery
- **Reason:** a unit closes on its ledger, and the write guard refuses this role the header
- **Evidence:** `tools/hooks/scratch-guard.js#checkRoleWrite`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-40
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
