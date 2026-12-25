# TOOL-dSteadyBar-4 deviation 8 — the spec's files touched omit the codebase map its new functions move

**Serves:** deviation TOOL-dSteadyBar-4

- **Departs from:** `TOOL-dSteadyBar-4@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** four paths under tools/run-gates/
- **After:** those four, and the generated memory/map/generated/symbols.json
- **Cause:** builder discovery
- **Reason:** the pre-commit codebase-map gate refuses a commit whose new functions the generated symbol list lacks
- **Evidence:** memory/map/generated/symbols.json#read_job_pids
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-4
- **Made-by:** lease-dSteadyBar
- **Origin:** written
