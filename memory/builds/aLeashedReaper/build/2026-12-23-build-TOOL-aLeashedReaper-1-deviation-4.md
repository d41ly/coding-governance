# TOOL-aLeashedReaper-1 deviation 4 — the runner ends no process by its Windows id; the verb is asked a second time

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** from the second kill round on, a pid still in a timed-out leg's group also gets taskkill with its Windows id, and the verb is called once, at the bar's start
- **After:** the group gets three rounds of kill -9 alone; where a member is left, runleg writes its start record again, unchanged, and makes the one bounded tether.py residue call a second time through run_own_residue, which the bar's start uses too
- **Cause:** review finding
- **Reason:** a bare Windows id can name another process by the time taskkill opens it, and the verb pins the process and asks all four proofs; the record's fresh time is what shows, before the leg's end row exists, that the run still held the group
- **Evidence:** tools/run-gates/run-gates.sh
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aLeashedReaper that folds the closing review, under build.divergence proceed-recorded; the fix brief 2026-12-23-prompt-TOOL-aLeashedReaper-1-fix-brief orders it
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
