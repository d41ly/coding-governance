# TOOL-aLighterUnit-3 deviation 8 — the renders and the ratchet write three files the spec does not list

**Serves:** deviation TOOL-aLighterUnit-3

- **Departs from:** `TOOL-aLighterUnit-3@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the sources, their renders and the kickoff note
- **After:** the pass commits .claude/roles.json, memory/project/shell-role.txt and the build's own index rows too
- **Cause:** builder discovery
- **Reason:** the role index holds the hash of the builder role, the longer suite needs its line row widened, and the index render reads the new records
- **Evidence:** `.claude/roles.json#gov-builder`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-3
- **Made-by:** owner
- **Origin:** written
