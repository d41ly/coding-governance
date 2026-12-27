# DEPL-dShippedRelease-92 deviation 918 — the rule already read the range, and one read of it serves both tests

**Serves:** deviation DEPL-dShippedRelease-92

- **Departs from:** `DEPL-dShippedRelease-92@rev-3` [3 Edges, 4 Supersedes and 10]
- **Hand-off:** spec-to-code
- **Before:** Unit 59's rule is that the range is one commit, and the one reader of the `Pass:` trailer reads one message and no range.
- **After:** The range rule stood already, by DEPL-dShippedRelease-59 and DEPL-dShippedRelease-68. `read_records_commits` is new: it takes the range with its paths from the memory-tree kit's `read_commits` in one git process, `test_records_commit` takes a row of it, and `read_foreign_commit` reads the same rows.
- **Cause:** builder discovery
- **Reason:** Two readers of what lies outside the build's folder could part, and a git process for each commit is a cost that every landing pays.
- **Evidence:** `tools/loop/deploy_items.py#read_records_commits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-92
- **Made-by:** lease-dShippedRelease
- **Origin:** written
