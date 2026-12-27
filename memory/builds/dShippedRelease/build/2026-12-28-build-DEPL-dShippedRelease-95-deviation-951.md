# DEPL-dShippedRelease-95 deviation 951 — a lease released by hand is no hand-over of a landing

**Serves:** deviation DEPL-dShippedRelease-95

- **Departs from:** `DEPL-dShippedRelease-95@rev-6` [4, Supersedes]
- **Hand-off:** spec-to-code
- **Before:** Only the reading of a released build lease by the close is superseded; the closer of DEPL-dShippedRelease-69 still prints `already handed over` over any released lease of a carry-forward landing with no mail left.
- **After:** `already handed over` is said only where the lease's history names this landing. A lease released any other way is refused, exit 2, on a line that says to acquire it first.
- **Cause:** builder discovery
- **Reason:** Such a release names no landing, so the epoch to write is unknown, and the unit leases and mail of the run may still stand, which a close passing on the field would no longer read.
- **Evidence:** `tools/unattended/unattended.sh#run_unlease`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-95
- **Made-by:** lease-dShippedRelease
- **Origin:** written
