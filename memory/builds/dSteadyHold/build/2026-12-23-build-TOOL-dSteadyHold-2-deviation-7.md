# TOOL-dSteadyHold-2 deviation 7 — the AC1 AC2 AC4 pathspec-mode arm's probed count moves from 4 to 9 with the five rows

**Serves:** deviation TOOL-dSteadyHold-2

- **Departs from:** `TOOL-dSteadyHold-2@rev-1` [1. Goal]
- **Hand-off:** spec-to-code
- **Before:** the Goal moves the eight arms and S3 to S5 name seven, the AC1 AC2 AC4 arm grading the new rows with no edit
- **After:** the AC1 AC2 AC4 arm's wanted literal reads probed=9 empty=[] moved=[] in place of probed=4, the eighth arm edit
- **Cause:** builder discovery
- **Reason:** that arm counts every non-exempt probes23 row in its answer, so five added rows move its literal from probed=4 to probed=9 and the arm reds on the count alone without the edit
- **Evidence:** tools/memory-tree/gen_build_index.py#cmd_selftest
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-2
- **Made-by:** lease-dSteadyHold
- **Origin:** written
