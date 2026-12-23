# TOOL-aLighterUnit-2 deviation 1 — every cycle of parents is refused, not only one that leaves no unit due

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the design refuses a roster on which no unit is due
- **After:** the harness refuses any units whose parents form a cycle, also where another unit is due, and names them
- **Cause:** builder discovery
- **Reason:** AC3 says that two units naming each other throw, and in its own fixture the first unit is due when the other two do so
- **Evidence:** tools/workflows/unattended-build.template.js, the loop under deriveLaterUnits
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
