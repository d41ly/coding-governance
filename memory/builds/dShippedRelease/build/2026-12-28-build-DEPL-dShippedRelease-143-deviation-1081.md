# DEPL-dShippedRelease-143 deviation 1081 — a head cut off from its rows keeps the reason of unit 137

**Serves:** deviation DEPL-dShippedRelease-143

- **Departs from:** `DEPL-dShippedRelease-143@rev-3` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 tests table[1], and lets the no-appendix answer over fewer than two lines stand.
- **After:** The test is asked only where there is a line under the head. A head alone with a row further below keeps the answer that names that row.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-137 landed after the spec was written, and lets a head alone pass the no-appendix test where a row stands below it. That table has no second line to test, and the line of the row tells a person more.
- **Evidence:** `tools/workflows/replay_scorer.py#read_appendix_table`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-143
- **Made-by:** lease-dShippedRelease
- **Origin:** written
