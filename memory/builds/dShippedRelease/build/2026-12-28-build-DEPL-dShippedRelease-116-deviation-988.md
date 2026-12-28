# DEPL-dShippedRelease-116 deviation 988 — the resolves row names the kit by its id, which stands there already

**Serves:** deviation DEPL-dShippedRelease-116

- **Departs from:** `DEPL-dShippedRelease-116@rev-6` [2 Scope S3]
- **Hand-off:** spec-to-code
- **Before:** S3 has the `resolves` row of `tools/loop/kit.toml` name `workflows`, and Files touched lists that file for it.
- **After:** That file is unchanged. Its `resolves` row holds `review-harness`, the id of the kit homed at the folder the spec names.
- **Cause:** builder discovery
- **Reason:** The key lists kit ids and not folders, and the row for the review's pin put this one there before this unit.
- **Evidence:** `tools/workflows/kit.toml#id`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-116
- **Made-by:** lease-dShippedRelease
- **Origin:** written
