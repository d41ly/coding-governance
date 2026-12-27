# DEPL-dShippedRelease-68 deviation 902 — the close judges and the driver lands, so the first landing's closing form is gone

**Serves:** deviation DEPL-dShippedRelease-68

- **Departs from:** `DEPL-dShippedRelease-68@rev-5` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_close` calls S2 when its copy is not on the default branch and the build lease is terminal.
- **After:** `run_deploy_close` judges the terms, writes nothing, and exits 0 where the default branch is owed the transition and 5 where it holds it. The driver's `--deploy close` calls `run_late_records_landing` on the 0. `landing-records --closing` records the transition in that worktree, and the `closing` argument of `run_records_landing` is removed.
- **Cause:** builder discovery
- **Reason:** `check_unleased` holds a close back until the build lease is terminal, so every close that comes due is a late one, and the plain landing it called was refused by the fence each time.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_close`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-68
- **Made-by:** lease-dShippedRelease
- **Origin:** written
