# DEPL-dShippedRelease-30 deviation 1088 — the third answer parks wherever it is read, and a verified release still ends a parked hold

**Serves:** deviation DEPL-dShippedRelease-30

- **Departs from:** `DEPL-dShippedRelease-30@rev-5` [2 S8]
- **Hand-off:** spec-to-code
- **Before:** S8 runs `check_keep_waiting_limit(build, sha, root)` in `run_released_wake` straight after a `keep-waiting` answer is written.
- **After:** It runs in `run_release_step`, which the wake, `--deploy released` and `--deploy close` all go through, over the answers just read. A verified release and a missing expansion are read ahead of it, so either still ends a parked hold. `hold-close` ends a parked hold alone and passes on one that is over.
- **Cause:** builder discovery
- **Reason:** The same answer is written on all three roads, and a node that died between the third answer and the park would leave a hold nobody asks about. A release that verified is what the build waited for, and closing it as unreleased would record what is not so.
- **Evidence:** `tools/loop/deploy_items.py#check_keep_waiting_limit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-30
- **Made-by:** lease-dShippedRelease
- **Origin:** written
