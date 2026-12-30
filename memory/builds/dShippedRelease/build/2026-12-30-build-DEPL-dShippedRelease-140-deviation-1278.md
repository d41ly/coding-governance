# DEPL-dShippedRelease-140 deviation 1278 — the liveness term plants nothing, and a caller with no clone hands it a planted descriptor

**Serves:** deviation DEPL-dShippedRelease-140

- **Departs from:** `DEPL-dShippedRelease-140@rev-6` [2 S3, 6 AC2]
- **Hand-off:** spec-to-code
- **Before:** `check_answers_armed(deploy, descs)` reads the tracked `.governance/deploy.toml` of `ROOT` and calls `target_context` over a copy of the `integrations` descriptor that holds the plant. `mint-moved-kit` calls it first.
- **After:** It reads the two arguments it is given and makes no copy. Over the answers of `ROOT` and a copy of the descriptor that the caller planted it is true. With no plant it is false. `mint-moved-kit` hands it the clone, right after the row that holds the answers of the clone to be the blob gov tracks.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-127 built it so. A term that planted for itself would read true over a clone that lost its plant, where `mint` would then prove nothing.
- **Evidence:** tools/govkit/matrix.py#check_answers_armed
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-140
- **Made-by:** lease-dShippedRelease
- **Origin:** written
