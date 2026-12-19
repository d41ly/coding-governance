# TOOL-dEarlyRed-5 deviation 18 — AC6's anchor moves to the add_attr_worktree call inside derive_attribution, the function it grades

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC6 bounds the one attr_cache.py read before the line holding add_scratch_worktree, which sits in add_attr_worktree outside derive_attribution, so the bound measures nothing inside the function AC6 grades
- **After:** AC6's anchor is the add_attr_worktree call inside derive_attribution: the one attr_cache.py read sits after the line holding the diff against R touches its comparator and before that call, both inside the function, bounded by its closing brace
- **Cause:** review finding
- **Reason:** round 1's M6 of the closing diff review: the ledger's AC6 line cited a bound outside the function it grades; TOOL-dEarlyRed-13's S4 moves the criterion by this record, and the unit-5 ledger's AC6 line is re-observed against it
- **Evidence:** tools/run-gates/run-gates.sh#derive_attribution
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-13
- **Made-by:** lease-dEarlyRed
