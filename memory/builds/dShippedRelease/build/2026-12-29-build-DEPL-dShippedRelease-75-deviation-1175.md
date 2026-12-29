# DEPL-dShippedRelease-75 deviation 1175 — the owner's run takes a trust row's command only where it is the one gov writes

**Serves:** deviation DEPL-dShippedRelease-75

- **Departs from:** `DEPL-dShippedRelease-75@rev-4` [2 Scope S3]
- **Hand-off:** spec-to-code
- **Before:** attend runs a row's argv through run_target_argv as a third arm.
- **After:** attend runs codex for a trust row whose argv is gov's own, found on the PATH first. A row with any other argv is named, left alone and exits 1. A row of an older release has no argv and runs as before.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-17 reads no command from the receipt, since a person can edit it. The spec was written before that. A program planted as codex still fires, which is what the third criterion asks.
- **Evidence:** `tools/govkit/kit_walk.py#read_attended_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-75
- **Made-by:** lease-dShippedRelease
- **Origin:** written
