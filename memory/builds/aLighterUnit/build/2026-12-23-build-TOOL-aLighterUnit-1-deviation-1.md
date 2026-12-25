# TOOL-aLighterUnit-1 deviation 1 — the charter render also writes the instructions lock

**Serves:** deviation TOOL-aLighterUnit-1

- **Departs from:** TOOL-aLighterUnit-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the charter and its catalogue, and not the lock the same render writes
- **After:** the pass commits .governance/instructions.lock too, one blob value moved by the playbook render
- **Cause:** builder discovery
- **Reason:** the lock records the blob of the catalogue the charter was rendered from, so a commit without it is stale
- **Evidence:** .governance/instructions.lock
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-1
- **Origin:** written
