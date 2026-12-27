# DEPL-dShippedRelease-4 deviation 881 — the walk before a landing answers with RUN_CLAIMS off

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [4, Rollout]
- **Hand-off:** spec-to-code
- **Before:** Rollout has the walk print `deploy — dark: RUN_CLAIMS is off` with leases off.
- **After:** The walk after the landing prints that and stops, exit 0. With `--to-land` it prints a line that says so and goes on through `current`, `mandate` and `parents`.
- **Cause:** builder discovery
- **Reason:** Those three read and need no lease. A walk that passes them unasked would let a build land past a parent on every project that keeps leases off.
- **Evidence:** `tools/unattended/unattended.sh#run_deploy_verb`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
