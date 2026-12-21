# TOOL-dEarlyRed-3 deviation 15 — P at the spec's base finds 160 suite lines, not the pinned 162

**Serves:** deviation TOOL-dEarlyRed-3

- **Departs from:** `TOOL-dEarlyRed-3@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the spec pins P run at 0ce348c9 over the *.test.sh files alone at 162 lines in 21 suites
- **After:** P re-run at 0ce348c9 over the *.test.sh files prints 160 lines in 21 suites, by python re and by git grep -E alike, and the sweep record states its own measured figures at the pass commit, 222 hits in 29 files
- **Cause:** builder discovery
- **Reason:** the spec says the record states the figures its own run measured, so the pinned figure is context, and the suite count and every member agree; the two-line gap is in the spec's own reading of P
- **Evidence:** memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-3.md@f30d795e:76
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-3
- **Made-by:** lease-dEarlyRed
