# TOOL-dFurnishedOrders-42 deviation 858 — the runner walk names the tree kill

**Serves:** deviation TOOL-dFurnishedOrders-42

- **Departs from:** `TOOL-dFurnishedOrders-42@rev-6` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC13 names seven functions a process may start in outside the run_bounded_py block, and run_tree_kill is not one of them
- **After:** The runner case of arm 76 admits run_tree_kill too, whose taskkill call is the block's own cut-off
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-39 inlined run_tree_kill as a canonical block of its own beside run_bounded_py, so the walk of a faithful tree prints it and the criterion as written cannot hold
- **Evidence:** `tools/roles/roles_lib.py#run_tree_kill`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-42
- **Made-by:** owner
- **Origin:** written
