# DEPL-dShippedRelease-57 deviation 1216 — the case of a red baseline is inverted in the whole set

**Serves:** deviation DEPL-dShippedRelease-57

- **Departs from:** `DEPL-dShippedRelease-57@rev-6` [6 AC3]
- **Hand-off:** spec-to-code
- **Before:** Every case line of the whole set prints a baseline of zero, and the case `baseline-red`, which that set holds, exits 1.
- **After:** Named alone `baseline-red` exits 1 by its baseline. In the whole set that miss is what holds it, its line prints the red baseline, and any other miss of it, or none, is a miss of the set.
- **Cause:** builder discovery
- **Reason:** Both criteria cannot hold of one line. DEPL-dShippedRelease-106 S61 states the same inversion and the same exemption by name.
- **Evidence:** `tools/integrations/ci/ci_emit.py#run_case`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-57
- **Made-by:** lease-dShippedRelease
- **Origin:** written
