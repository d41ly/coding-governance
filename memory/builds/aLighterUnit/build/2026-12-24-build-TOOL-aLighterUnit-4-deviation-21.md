# TOOL-aLighterUnit-4 deviation 21 — the WONTDO: route is closed to a unit that answers a finding

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-4@rev-4` [§4, §7]
- **Hand-off:** spec-to-code
- **Before:** on any why that opens WONTDO: the main loop sets the spec to WONTDO and goes on to the next unit
- **After:** for a unit promoted from a review finding, added for a closing-review BLOCKER or reopened for a fix pass the builder gives the plain reason, the loop stops and the spec keeps its status; the guide, the Skill and the untyped close each say so, and three LU4 rows hold it
- **Cause:** builder discovery
- **Reason:** the second closing review's H1: a builder's own words could retire a unit that closes a finding, which the verbs guide forbids elsewhere
- **Evidence:** `tools/workflows/instructions.toml#close-untyped`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
