# DEPL-dShippedRelease-27 deviation 1030 — nothing is counted as outside before the first landing record

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S6 walks back from the prior tip to the newest commit with a landing record, up to a bound, and does not say what it reads where the remote holds no record at all.
- **After:** With no landing record on the remote nothing is counted. Where one exists the walk is as S6 states it.
- **Cause:** builder discovery
- **Reason:** Without one, nothing says where the last landing before this one was, and the first landing of every project would count its whole history up to the bound.
- **Evidence:** `tools/loop/deploy_items.py#derive_outside_commits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
