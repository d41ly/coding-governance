# DEPL-dShippedRelease-78 deviation 1291 — this host's record under bar is the verdict its runner writes, and no second copy

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S61, 6 AC51]
- **Hand-off:** spec-to-code
- **Before:** The exit of the running bar writes this platform's record.
- **After:** `verify` reads this host's platform off `gate-verdict/<tree>`, which the runner writes as its full bar ends, and off a filed record where there is none. The leg writes nothing and exits 0 for that platform, as DEPL-dShippedRelease-26 left it.
- **Cause:** builder discovery
- **Reason:** The leg runs inside the bar whose verdict it would file, so it cannot know it. The runner's own file is that record already, and a copy could differ from it.
- **Evidence:** `tools/run-gates/platform_matrix.py#derive_own_state`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
