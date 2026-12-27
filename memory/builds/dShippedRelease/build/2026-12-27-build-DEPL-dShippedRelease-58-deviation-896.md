# DEPL-dShippedRelease-58 deviation 896 — the documented order lands through the deploy item under in-place alone

**Serves:** deviation DEPL-dShippedRelease-58

- **Departs from:** `DEPL-dShippedRelease-58@rev-4` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** The guide states one order, with `--deploy land <slug>` between `--close` and `--landed`.
- **After:** The order is stated so, and beside it that under `primary` the landing stays the lander's own, as it stays where no loop kit resolves or `RUN_CLAIMS` is off.
- **Cause:** builder discovery
- **Reason:** The item runs the lander's `--land`, which refuses a tree with no prepared merge, and `primary` makes none.
- **Evidence:** `tools/push-main.sh#check_prepared_merge`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-58
- **Made-by:** lease-dShippedRelease
- **Origin:** written
