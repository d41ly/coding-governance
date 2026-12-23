# TOOL-aLighterUnit-2 deviation 3 — the roster handed out beside a running review follows the same rules

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** two returns carry later, and the DONE filter is described for the terminal hand-out
- **After:** the CONVERGING return carries later too; under reviewPolicy.blocks no its roster skips DONE units and its nextAction says when to call again
- **Cause:** builder discovery
- **Reason:** that return hands out a roster as well, so it would hand a finished unit out and not tell the run to come back
- **Evidence:** tools/workflows/unattended-build.template.js, buildUnits above the CONVERGING gate
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
