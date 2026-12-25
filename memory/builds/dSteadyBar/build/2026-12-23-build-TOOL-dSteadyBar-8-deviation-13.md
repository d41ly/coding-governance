# TOOL-dSteadyBar-8 deviation 13 — two shell files shrink, not one

**Serves:** deviation TOOL-dSteadyBar-8

- **Departs from:** `TOOL-dSteadyBar-8@rev-1` [2. Scope (IN), S10]
- **Hand-off:** spec-to-code
- **Before:** each shell file that grows keeps its row through one widen record, and the one that shrinks lowers its row
- **After:** nine files widen in one record, and two rows are lowered: tools/workflows/check-review-join.sh and .githooks/commit-msg
- **Cause:** builder discovery
- **Reason:** commit-msg loses the case arm for code 2 and gains no code line, so it ends one line shorter and AC10 needs its row to follow
- **Evidence:** memory/project/shell-role.txt#.githooks/commit-msg
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-8
- **Made-by:** lease-dSteadyBar
- **Origin:** written
