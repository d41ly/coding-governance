# TOOL-aNarrowedTick-1 deviation 2 — under `--build` the tick reads the one lease, not `--claims`

**Serves:** deviation TOOL-aNarrowedTick-1

- **Departs from:** `TOOL-aNarrowedTick-1@rev-2` [4. Design / The tick]
- **Hand-off:** spec-to-code
- **Before:** under --build the tick reads --claims once and skips every row but the one named, and the start then reads that lease a second time for its epoch
- **After:** under --build run_supervisors reads --lease status build <slug> once, takes the fleet tag, the status and the epoch from that row, and the start makes no second read; an unanswered read prints not checked, naming that call; with no --build both reads stay; the fixture's second lease is a row of lease.tsv too, and its driver answers --lease status for the slug it is given
- **Cause:** external
- **Reason:** the fix pass's own handoff asks for it: each lease read costs seconds on a loaded node, and the second one guards nothing: a lease that moves after the first read has a higher epoch, on which the supervisor's first beat ends it through run_fence
- **Evidence:** tools/runtime/resume-tick.sh#run_supervisors
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aNarrowedTick under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNarrowedTick-1
- **Made-by:** owner
- **Origin:** written
