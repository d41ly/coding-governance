# DEPL-dShippedRelease-22 deviation 1447 — the plain bar of the WSL mirror measures the releases behind first

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-26@rev-9` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** `--bar` runs the plain bar in the WSL mirror at the SHA, with a partition that leaves out the `platform matrix` leg, and does nothing else there.
- **After:** `run_half` with the word `bar` first runs `check_currency.py measure --record-only` in the mirror's tree, its output kept as `currency.log` of the half and its exit passed over. A held half measures nothing, since no held leg reads the record.
- **Cause:** builder discovery
- **Reason:** The closing review's H5: the mirror is a clone of its own and reached the same red.
- **Evidence:** `tools/integrations/ci/ci_emit.py#run_half_plant`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
