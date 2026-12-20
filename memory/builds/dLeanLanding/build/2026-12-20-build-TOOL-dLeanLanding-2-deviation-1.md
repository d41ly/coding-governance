# TOOL-dLeanLanding-2 deviation 1 — AC4's BASE kit needs a git repository around it

**Serves:** deviation TOOL-dLeanLanding-2

- **Departs from:** `TOOL-dLeanLanding-2@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** Section 6 builds $R/base by `git archive 8350e9ec tools | tar -x -C "$R/base"`, and AC4 runs the slice with KITDIR=$R/base/tools/run-gates expecting AC3's output.
- **After:** The AC4 probe ran with `git init -q "$R/base"` after the archive, so the BASE memory-tree kit imports; its output then equals AC3's with one python start. The runner code is as the spec states.
- **Cause:** builder discovery
- **Reason:** BASE's memory-tree kit refuses at import outside a git repository, `memory-recall: <dir> is not inside a git repository`, so as written every subject reads `the attribution failed` under the worktree runner and the BASE runner alike, and AC4 cannot hold for any runner.
- **Evidence:** `tools/memory-tree/id_grammar.py#repo_root`, which raises `ConfError` where the kit dir is not inside a git repository
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-2
- **Made-by:** lease-dLeanLanding
- **Origin:** written
