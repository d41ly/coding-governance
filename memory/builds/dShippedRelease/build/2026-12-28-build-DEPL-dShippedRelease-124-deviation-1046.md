# DEPL-dShippedRelease-124 deviation 1046 — a dead read of the verdict, of the halted landing or of the owner's answer ends the pick in the same words

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** ReleaseReadDead is raised by the read of the release records.
- **After:** check_line_green raises it for a landing record or a core verdict that did not read, and check_halt_over for the landing the environment halted at and for the mailbox that holds the owner's answer. A record that was read and is no record, and a shallow clone, stay refusals with their own words.
- **Cause:** builder discovery
- **Reason:** Each is read under the lease on the way to a pick, and an answer nobody read is neither a green nor a no. A reader of the tick needs one line for a remote that went away.
- **Evidence:** `tools/integrations/release.py#check_halt_over`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
