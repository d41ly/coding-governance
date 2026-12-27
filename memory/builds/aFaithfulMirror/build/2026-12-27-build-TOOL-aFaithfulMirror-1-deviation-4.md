# TOOL-aFaithfulMirror-1 deviation 4 — the unit's research record gains its kind line, a path the spec does not list

**Serves:** deviation TOOL-aFaithfulMirror-1

- **Departs from:** `TOOL-aFaithfulMirror-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the files touched do not name the record `2026-12-27-build-TOOL-aFaithfulMirror-1-research-live-worktrees.md`
- **After:** that record holds the line `kind: research-return` below its header; no other word of it moves
- **Cause:** builder discovery
- **Reason:** the commit hook refused the fix pass's commit. A research-named record dated on or after `RESEARCH_RETURN_CUTOFF` must declare its kind, and this one was committed at a666858493 with none. The record answers a question of the unit's brief by measurement, so its kind is a research return
- **Evidence:** the memory hygiene refusal the hook printed, whose verdict is `research-return` arm (d) with that path; `tools/memory-tree/research_returns.py#check_research_returns`
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of TOOL-aFaithfulMirror-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFaithfulMirror-1
- **Made-by:** owner
- **Origin:** written
