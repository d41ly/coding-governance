# DEPL-dShippedRelease-138 deviation 1343 — a walk over a remote that is gone does not say that the record stands

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S4 and 6 AC2]
- **Hand-off:** spec-to-code
- **Before:** With the remote killed a first record exits 2 and a re-walk exits 0, since the check for a record that stands comes first.
- **After:** The check for a record that stands comes ahead of the read of the lease, so over a lease that does not read a re-walk exits 0. Where the whole remote is gone the read of the record is dead too, and both walks exit 2. The case plants the two.
- **Cause:** builder discovery
- **Reason:** The record is a ref on the remote. This node keeps a copy, and a copy says what stood at the last fetch, which no other read of a landing record takes for an answer.
- **Evidence:** `tools/unattended/unattended.sh#write_landing_record`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
