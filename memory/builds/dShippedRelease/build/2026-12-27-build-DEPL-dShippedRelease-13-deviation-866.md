# DEPL-dShippedRelease-13 deviation 866 — the core verb's exits, and the waits with no clock of their own

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [2, S7]
- **Hand-off:** spec-to-code
- **Before:** S7 gives the exits of a running bar and leaves the others to the routes table. It counts the ceiling from the start record.
- **After:** A green and a red exit 0, since both go on to `item.deploy.record`. A second refusal and a run past the ceiling exit 4 with the owner item raised. Where a later landing replaced the start record, the log's last write is the clock. A `ci` run with no verdict prints `running` with no clock.
- **Cause:** builder discovery
- **Reason:** A walk stops at the first exit that is not 0, and a red must reach the record. The start record is one file, and a remote run has none.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_core`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
