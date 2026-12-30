# DEPL-dShippedRelease-78 deviation 1292 — the prepared merge is judged stale where a commit above it moves more than records, and with no verdict asked where the tip moved

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S30, 2 S65, 6 AC20, 6 AC55]
- **Hand-off:** spec-to-code
- **Before:** The merge is found as the lander finds it, and the verdict is read for its tree.
- **After:** Also stale: a commit above the merge that moves a file outside the memory root. A tip that moved is stale before any verdict is asked. `HELD`, `NONE` and `DEAD PROBE` exit 2 with no record, and the line for `NONE` says to run the bar.
- **Cause:** builder discovery
- **Reason:** The verdict of the merge does not cover a tree that a later commit changed, and the pre-push bar would be the first to say so. The criterion of DEPL-dShippedRelease-4 that called a tree with no verdict stale is moved with it.
- **Evidence:** `tools/loop/deploy_items.py#derive_merge_stale`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
