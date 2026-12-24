# TOOL-dSteadyBar-9 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-9
**Caused-by:** TOOL-dSteadyBar-9

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing to grade.
It started from base `131a579396`. Each run below is the spec's one-arm probe on node d: the suite's own fixture and
arms, sourced under a stub harness that runs only the arm named. A staged break is a scratch copy of the suite or of
the policy kit, never an edit of the tree.

**Evidences:** TOOL-dSteadyBar-9
- AC1 — `budgets.enforce warn` — the changed suite over the worktree's kits printed `ok` for the arm. The base's text
  printed `FAIL` with `rc=1`, its output naming `the policy reader refused, so a breach refuses as before`.
- AC2 — `planted_mod.py` — over a scratch kit whose `policy.py` imports that planted module, the changed suite printed
  `ok`. The base's list with `presets.py` added printed `FAIL` with `rc=1` there, and `ok` over the kit as it stands.
- AC3 — `no policy kit beside` — the changed suite printed `ok` for the arm. With `build_repo` putting the kit and a
  `warn` policy beside the gate for every arm it printed `FAIL` with `rc=0`, and the breach read `BUDGET WARN`.
- AC4 — `POLICY_DIR` — the grep printed the comment above the copy line, which gives a module missing beside the reader
  as the reason the copy names no file.
- seen-red — `line-length gate selftest` — red `facf0c1c33` — green `facf0c1c33` — the copy line of the suite at `e0f261ed`; the `budgets.enforce warn` arm run alone, the suite itself not run

The suite's code lines are unchanged at its `shell-role` row, so the unit owes no widening.

Owed to the close: the direct RED check of the `New arm:` line, whose staged break is the base's copy line, and the
whole run of the `line-length gate selftest`, which waits for the owner's typed opt-in. S3, the daily held job's
green, is read after the landing.
