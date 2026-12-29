# DEPL-dShippedRelease-62 deviation 1110 — a rollback is not asked, as the landed code has it

**Serves:** deviation DEPL-dShippedRelease-62

- **Departs from:** `DEPL-dShippedRelease-62@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** update runs the check on the commit --to resolves to, and says nothing of --rollback.
- **After:** update --rollback reads the tags and records what it finds, and refuses nothing, as before this pass.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-25 ruled that a target must be able to leave a release, and DEPL-dShippedRelease-101 F1 decides which rollbacks are asked. That unit is open, so this one moves neither.
- **Evidence:** `tools/govkit/govkit.py#_cmd_update`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-62
- **Made-by:** lease-dShippedRelease
- **Origin:** written
