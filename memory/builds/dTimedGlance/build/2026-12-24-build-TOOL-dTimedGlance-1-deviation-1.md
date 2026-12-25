# TOOL-dTimedGlance-1 deviation 1 — the arms' case script waits for each child to run its sleep, not only for its pid

**Serves:** deviation TOOL-dTimedGlance-1

- **Departs from:** `TOOL-dTimedGlance-1@rev-1` [4. Design, the arms, and the table probe]
- **Hand-off:** spec-to-code
- **Before:** the case script goes on as soon as the three kid pid files are non-empty
- **After:** it goes on once each kid's /proc cmdline names sleep, and on a host with no /proc once the pid files are non-empty
- **Cause:** builder discovery
- **Reason:** MSYS neither lists nor kills a pid between its fork and its exec, so under three blocks at once a kid outlived the kill and a steady or failrows case read red over a correct runner in 4 of 18 runs (PINNED, 2026-12-24)
- **Evidence:** `tools/run-gates/run-gates.evidence.test.sh#check_alive`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dTimedGlance under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTimedGlance-1
- **Made-by:** owner
- **Origin:** written
