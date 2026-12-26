# DEPL-dShippedRelease-103 deviation 856 — every landing the queue did not admit writes no exit row, told by a file admission makes

**Serves:** deviation DEPL-dShippedRelease-103

- **Departs from:** `DEPL-dShippedRelease-103@rev-3` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** The row is written on a refusal the lander reached, and never on admission's exit 1 or 2; no reader that tells the two apart is named.
- **After:** The row is written only where admission answered its exit 0. `land` hands the lander a path in `GOV_ADMIT_MARK`, `admit` makes that file where it admits, and without it the build keeps its place, any other exit and an admission not reached included. The second read of the queue which DEPL-dShippedRelease-71 used in its place is gone.
- **Cause:** builder discovery
- **Reason:** The lander records a gate's refusal and an admission's as one class, and an exit nobody defined is a crash too. A second read cannot see an admission that crashed.
- **Evidence:** `tools/loop/deploy_items.py#run_queued_lander`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-103
- **Made-by:** lease-dShippedRelease
- **Origin:** written
