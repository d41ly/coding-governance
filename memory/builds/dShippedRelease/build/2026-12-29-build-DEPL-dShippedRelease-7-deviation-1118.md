# DEPL-dShippedRelease-7 deviation 1118 — gov's releases are read from its remote first, and the versions through derive_kit_deltas

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [2 Scope S7]
- **Hand-off:** spec-to-code
- **Before:** behind goes through resolve_entry_version_at over the span of read_release_tags(), and steps-pending through derive_pending_steps.
- **After:** The tags are read_published_tags after read_remote_state, behind is derive_kit_deltas of each step of the span, which calls that reader at both ends, and steps-pending is the first of derive_pending_steps' pair. A dead remote of gov refuses the run.
- **Cause:** builder discovery
- **Reason:** The tags of a clone that did not fetch are too few, so an adopter that is behind would read level.
- **Evidence:** `tools/govkit/adopter_reading.py#run_read`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
