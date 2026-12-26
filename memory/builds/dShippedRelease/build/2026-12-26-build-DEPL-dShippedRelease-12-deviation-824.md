# DEPL-dShippedRelease-12 deviation 824 — the lander asks the queue, so `land` admits once

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [2, S9]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_land` enqueues, admits, then runs the lander, and the lander admits again by S6.
- **After:** `run_deploy_land` enqueues and runs the lander, whose own call of `check_landing_admitted` is the one admission.
- **Cause:** builder discovery
- **Reason:** An admission before the lander would stop a held build with no outcome record and with the ticket its `--prepare` took still on the remote, both of which S6 and AC9 ask the lander to settle, and it would read the queue twice.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_land`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
