# TOOL-aLapsedWaiver-3 deviation 8 — the leg and the debt verbs print or accept four states that the spec does not spell

**Serves:** deviation TOOL-aLapsedWaiver-3

- **Departs from:** TOOL-aLapsedWaiver-3@rev-3 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** section 4 shows the `LANDED` line with a mark, says nothing of a base that is set and gives no range, gives the state table for a blank conf key and not for a missing conf, and the two verbs no line of their own.
- **After:** with no usable mark the line reads `LANDED on <ref> up to <sha8>`, and where HEAD shares no commit with the tip it says so. A base of zeros, or one naming no commit, prints one more line that says it. A repository with no `.memory-tree.conf` is the blank conf: both verbs exit 0. Each verb ends with one `routed-commits: debt` line.
- **Cause:** builder discovery
- **Reason:** the leg printed why it did not use a base before this unit, and a silent widening would read as a chosen one. A missing conf arms no rule, as the commit hook already reads it.
- **Evidence:** `check_routed_commits` and `read_debt_state` in `tools/memory-tree/routed_commits.py`; the arms `AC3` and `TOOL-aLapsedWaiver-3 AC1` read those lines.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-3, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-3
- **Made-by:** owner
- **Origin:** written
