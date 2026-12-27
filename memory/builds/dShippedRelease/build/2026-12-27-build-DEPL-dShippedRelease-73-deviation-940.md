# DEPL-dShippedRelease-73 deviation 940 — the read at a commit is built in breakpoints.py and composition.py, which the spec does not name

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names deploy_items.py and deploy_fixture.py.
- **After:** breakpoints.py gains the rev, composition.py the scratch tree it is read in, build_commit_tree, which read_composition_at now shares, and read_tag_policy the commit its policy is read at. No open unit holds either file.
- **Cause:** builder discovery
- **Reason:** The one reader S1 names sits in breakpoints.py and took no commit. The scratch worktree of read_composition_at was the second instance of its kind, so it became one function with an option that checks out the build's folder and the top files alone.
- **Evidence:** `tools/loop/composition.py#build_commit_tree`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
