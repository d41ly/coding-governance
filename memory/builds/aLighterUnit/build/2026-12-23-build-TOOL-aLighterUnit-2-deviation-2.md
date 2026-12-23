# TOOL-aLighterUnit-2 deviation 2 — a started unit is never held, whatever its spec path

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** only a unit with a spec is never held
- **After:** a unit whose planState opens with DONE, or that stands in inFlight, is not held either
- **Cause:** builder discovery
- **Reason:** AC5 puts every DONE unit in skippedTerminal, and one passed with no spec path would stand in later instead
- **Evidence:** tools/workflows/unattended-build.template.js, deriveLaterUnits
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
