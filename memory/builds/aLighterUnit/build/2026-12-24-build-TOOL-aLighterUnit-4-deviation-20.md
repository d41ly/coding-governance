# TOOL-aLighterUnit-4 deviation 20 — a deferred unit leaves the roster and comes back as setAside

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-2@rev-3` [§4, §7]
- **Hand-off:** spec-to-code
- **Before:** the deferred list is left out of the parents taken from the order alone, later is empty wherever nothing is left to build, and that return calls every unit terminal
- **After:** a deferred unit is neither graded by attended mode nor in any roster, every return lists the ids as setAside, and the return over an empty roster names the units set aside and held instead of calling them terminal; eight LU2 rows hold it
- **Cause:** builder discovery
- **Reason:** the second closing review's M3: attended mode threw on a deferred unit it graded FORKED or THIN, and handed out one it graded READY
- **Evidence:** `tools/workflows/unattended-build.template.js#buildUnits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
