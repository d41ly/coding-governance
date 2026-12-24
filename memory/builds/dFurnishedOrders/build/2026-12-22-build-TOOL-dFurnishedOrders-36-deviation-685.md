# TOOL-dFurnishedOrders-36 deviation 685 — the files-touched list omits the records the pass writes

**Serves:** deviation TOOL-dFurnishedOrders-36

- **Departs from:** `TOOL-dFurnishedOrders-36@rev-2` [files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the step program and the deployer suite alone
- **After:** The pass also writes its acceptance ledger, these records and the generated lists; the status header of its spec is the main loop's to flip
- **Cause:** builder discovery
- **Reason:** A unit closes on its ledger, and the write guard refuses this role the header
- **Evidence:** `tools/hooks/scratch-guard.js#checkRoleWrite`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-36
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
