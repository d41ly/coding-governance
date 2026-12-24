# TOOL-dSteadyBar-3 deviation 4 — the spec's files touched omit the acceptance ledger and the index renders its close needs

**Serves:** deviation TOOL-dSteadyBar-3

- **Departs from:** `TOOL-dSteadyBar-3@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** one path: tools/run-gates/run-gates.evidence.test.sh
- **After:** that path, and also the unit's acceptance ledger under build/, and the index generator's renders of memory/LIVE.md, memory/backlog/TOOL.md and the build README
- **Cause:** builder discovery
- **Reason:** hygiene check 23 refuses a commit closing a unit whose numbered criteria no log record evidences, and the status flip moves the generated files
- **Evidence:** memory/HYGIENE.md#acceptance-ledger
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-3
- **Made-by:** lease-dSteadyBar
- **Origin:** written
