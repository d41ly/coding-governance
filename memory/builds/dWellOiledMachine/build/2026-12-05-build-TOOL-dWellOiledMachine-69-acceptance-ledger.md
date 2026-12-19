# TOOL-dWellOiledMachine-69 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-69
**Caused-by:** TOOL-dWellOiledMachine-69

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-06 at base `8b7798551` with this pass's change applied, by the unit's own
`check-wiring.sh` over a fixture clone under `%TEMP%` (`C:/Temp/cw69`): a primary tree with a tracked
`.githooks/pre-commit`, `--fix` run there, a linked worktree, `extensions.worktreeConfig` set true, and the
worktree's `config.worktree` pre-seeded with the primary tree's `.githooks`. The same probe over the base
`check-wiring.sh` (`git show HEAD:tools/check-wiring.sh`, fixture `C:/Temp/cw69b`) left the worktree's value
at the primary's `.githooks`, so AC1 reads red against the base. The section 7 `New arm:` line was written,
not run: its RED-first observation, and the legs section 7 lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-69
- AC1 — `--session` in the linked worktree printed `FIXED    hooks     — core.hooksPath (config.worktree) ->
  C:/Temp/cw69/p/.git/gov/hooks (was 'C:/Temp/cw69/p/.githooks')` then the `ok` line for the trusted copy;
  `git -C <wt> config --show-origin core.hooksPath` printed `file:C:/Temp/cw69/p/.git/worktrees/wt/config.worktree`
  with `C:/Temp/cw69/p/.git/gov/hooks`; the shared config still held the copy's path, the `# planted` line
  added to the copy after the primary's run was still there, and `health.log` held one `config.worktree`
  `hookspath-set` line. Owed: `tools/check-wiring.test.sh` (DW69 AC1).
- AC2 — with `extensions.worktreeConfig` unset and the shared key at the primary's `.githooks`, `--session` in
  the worktree printed the linked-worktree `note` ending `extensions.worktreeConfig is not true, so the
  shared value applies here`, and `git config core.hooksPath` was unchanged. Owed: DW69 AC2.
- AC3 — with the worktree's value at `C:/Temp/cw69/deliberate` holding a `pre-commit`, `--session` printed the
  `note` ending `is not inside a checkout, so it is kept` and `ok … a directory outside every checkout`, and
  `git -C <wt> config --worktree --get core.hooksPath` still read `C:/Temp/cw69/deliberate`; `--check`
  left it too. Owed: DW69 AC3.
- AC4 — with the copy moved aside, `--session` in the worktree printed the `note` ending `no trusted copy yet
  at C:/Temp/cw69/p/.git/gov/hooks; run --fix in the primary tree first`, the worktree's value still read
  the primary's `.githooks`, and no `gov/hooks` directory was created. Owed: DW69 AC4.
- AC5 — `grep -n "config.worktree" help/runtime.md` finds the trusted-copy paragraph naming the
  `config.worktree` value a linked worktree moves with `git config --worktree`; this pass's diff touches no
  path under spec 10's name.
