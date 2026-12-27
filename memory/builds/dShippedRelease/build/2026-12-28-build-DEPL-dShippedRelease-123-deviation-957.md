# DEPL-dShippedRelease-123 deviation 957 — a record written after the hand-over takes that hand-over's epoch, and a build with no lease a dash

**Serves:** deviation DEPL-dShippedRelease-123

- **Departs from:** `DEPL-dShippedRelease-123@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 writes the lease epoch read at `--deploy record`, and says nothing of a build with no lease. S5 passes only an integer at or above it.
- **After:** `derive_record_epoch` writes the epoch of this landing in its own hand-over where the history of the lease holds one, else the epoch of the lease now, else `-`. A bound of `-` compares nothing, so the lease and its history decide.
- **Cause:** builder discovery
- **Reason:** `deploy.unlease` can hand over before the landing has a record, and names `--deploy record` as the repair. The next run may hold the lease one epoch on by then, and its epoch as the bound would read the true hand-over as forged for good. The landings with no lease are recorded today, and a refusal would end that.
- **Evidence:** `tools/loop/deploy_items.py#derive_record_epoch`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-123
- **Made-by:** lease-dShippedRelease
- **Origin:** written
