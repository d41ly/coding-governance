# TOOL-aSingleRefusal-3 deviation 1 — the table of readers leaves out the red-fix join's own git runner

**Serves:** deviation TOOL-aSingleRefusal-3

- **Departs from:** TOOL-aSingleRefusal-3@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the readers that take the tuple of `tree_lib.py`, and so follow it without an edit, are the five of the table
- **After:** `routed_commits.py#run_git` takes it too, and is the runner `build_records.py join red-fix --staged` reads its commits through; it follows the tuple as the five do
- **Cause:** builder discovery
- **Reason:** S4 hands the join the index, and the table is where a reader looks for what that reaches; the join's calls through this runner read commits and refs and list no file, so they answer the same under either index, its record list comes from `design_lib.py`, which the table names, and the code is built as the spec designs it
- **Evidence:** tools/memory-tree/routed_commits.py#run_git, and the join in tools/memory-tree/build_records.py, which calls it
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-3
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
