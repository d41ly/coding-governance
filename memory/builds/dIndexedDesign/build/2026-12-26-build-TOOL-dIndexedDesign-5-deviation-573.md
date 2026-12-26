# TOOL-dIndexedDesign-5 deviation 573 — the reuse bench's overlay row is the main loop's to commit

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§2 S7]
- **Hand-off:** spec-to-code
- **Before:** S7 has this unit write the reuse-bench row in .governance/instructions.toml
- **After:** The pass commit leaves the row out and returns it as a patch, with the variants file, the harness, the verbs and the point row it needs in place; .claude/roles.json is the render without it
- **Cause:** builder discovery
- **Reason:** The pre-commit guard admits an agent's change to that file only on the branch a live run's run-state file names, and this pass commits on its worktree's own branch; the main loop applies the row on the run's branch and renders the role index after it
- **Evidence:** tools/policy/guard.py#check_run_mandate
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
