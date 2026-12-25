# TOOL-aQueuedLanding-1 deviation 5 — the commit holds generated files the files-touched list leaves out

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / Files touched]
- **Hand-off:** spec-to-code
- **Before:** four paths: the lander, its suite, the landing page and the help index
- **After:** those four, the codebase map's symbols.json, the build's regenerated index, this unit's records and its three prompts
- **Cause:** builder discovery
- **Reason:** new shell functions move the symbol map, and the pre-commit check refuses a commit that leaves it stale
- **Evidence:** memory/map/generated/symbols.json
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
