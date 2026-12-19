# TOOL-dQuickFold-5 deviation 6 — the staged check reads the worktree, so AC6 observes a stale README beside the staged spec

**Serves:** deviation TOOL-dQuickFold-5

- **Departs from:** `TOOL-dQuickFold-5@rev-1` [§6 AC6]
- **Hand-off:** spec-to-code
- **Before:** after the fold and gen_build_index.py --write, with the spec alone staged, gen_build_index.py --check --staged exits non-zero, and with the README staged too it exits 0
- **After:** the probe ran with the spec alone staged and the README left at HEAD in the worktree, which exits 1 naming the README stale, then rendered and staged it, which exits 0; with the README rendered but unstaged it exits 0
- **Cause:** builder discovery
- **Reason:** check_staged_render decides whether a render is owed from the index but the renderer reads the worktree, as its docstring says, so a README rendered and left unstaged reads clean; the partial commit is refused by the pre-commit hook through check_staged_write instead
- **Evidence:** tools/memory-tree/gen_build_index.py#check_staged_render
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-5
- **Made-by:** lease-dQuickFold
