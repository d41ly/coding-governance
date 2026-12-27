# DEPL-dShippedRelease-94 deviation 931 — the close asks the lease's rule as a last term, and the driver still makes the landing

**Serves:** deviation DEPL-dShippedRelease-94

- **Departs from:** `DEPL-dShippedRelease-94@rev-4` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_close` calls `run_late_records_landing` when its copy is not on the default branch and S1 holds.
- **After:** `run_deploy_close` exits 0 there, on which the landed driver runs `run_late_records_landing`, as before. Where S1 does not hold it exits 3, `held · test_late_records_lease`, and prints the line of S1 in both cases.
- **Cause:** builder discovery
- **Reason:** The landed route is the driver's, in shell. The rule asked in the close spares a worktree and a turn that the lander would refuse.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_close`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-94
- **Made-by:** lease-dShippedRelease
- **Origin:** written
