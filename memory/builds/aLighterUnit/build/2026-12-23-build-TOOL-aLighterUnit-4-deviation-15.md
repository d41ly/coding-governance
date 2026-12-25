# TOOL-aLighterUnit-4 deviation 15 — the build harness takes the deferred units, and an audited call again names its round

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-2@rev-2` [§4]
- **Hand-off:** spec-to-code
- **Before:** a unit's parents taken from the order are every unit of a lower order, and the closing words of nextAction name inFlight alone
- **After:** an optional deferred list is left out of the parents taken from the order, a parents list naming one still holds its unit, and nextAction names both lists and, under a declared audit, the round and the auditIds of the next call
- **Cause:** builder discovery
- **Reason:** the closing review's H1 and M2: a deferred unit held back every later unit, though the driver's order gate skips it, and an audited call made as told audited a finished subject again
- **Evidence:** `tools/workflows/unattended-build.template.js#deriveLaterUnits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
