# DEPL-dShippedRelease-124 deviation 1043 — a remote that is gone before the tick is refused at the lease, in the words that refusal has

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S3 and 6 AC1]
- **Hand-off:** spec-to-code
- **Before:** The tick with the remote killed prints nothing, dead probe, and the lease reads released.
- **After:** It does where the remote goes away once the lease is taken. Where it was gone before, the tick stops at the lease, which it asks for ahead of any record: refused, the lease is not taken, the remote did not answer, exit 2, with the lease as it stood. help/release.md gives both lines.
- **Cause:** builder discovery
- **Reason:** No record is read there, so there is no dead read of one to name, and the driver's line does not tell a remote that is down from a lease refused for another reason by anything but its text.
- **Evidence:** `tools/integrations/release.py#run_release_pick`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
