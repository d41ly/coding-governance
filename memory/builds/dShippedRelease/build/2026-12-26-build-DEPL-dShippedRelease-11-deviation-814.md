# DEPL-dShippedRelease-11 deviation 814 — the parent-landing wait is on the parent's mailbox prefix

**Serves:** deviation DEPL-dShippedRelease-11

- **Departs from:** `DEPL-dShippedRelease-11@rev-4` [2, S5]
- **Hand-off:** spec-to-code
- **Before:** the wait is `on` the build's own mailbox prefix `refs/gov/mail/<build>/`, where the `landed` notice arrives.
- **After:** the wait is `on` `refs/gov/mail/<parent>/`, the parent's prefix.
- **Cause:** builder discovery
- **Reason:** a message is written on its sender's mail ref, so the parent's `landed` notice to the build lands under the parent's prefix, and a wait on the build's own prefix never wakes, which AC9 refuses. The `parent-landing` case with the build's prefix planted stayed open after the notice.
- **Evidence:** `tools/unattended/unattended.sh#build_landing_notice`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-11
- **Made-by:** lease-dShippedRelease
- **Origin:** written
