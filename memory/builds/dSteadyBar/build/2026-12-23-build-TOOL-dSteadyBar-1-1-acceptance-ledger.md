# TOOL-dSteadyBar-1 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-1
**Caused-by:** TOOL-dSteadyBar-1

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing
to grade. It started from base `75c5747732`. Every run below is a probe on node d over section 14's fixture,
a scratch repository with no ignore file, its helpers cut from the text of
`tools/run-gates/run-gates.test.sh` and `GIT_CONFIG_GLOBAL=/dev/null` set. "The base runner" is
`tools/run-gates/run-gates.sh` at `e0f261ed`.

**Evidences:** TOOL-dSteadyBar-1
- AC1 — `pass-legs.sh --base HEAD~1` — the first run exited 0 and the porcelain listing was empty. Over the
  base runner it exited 3 with the `held_halves`, `pass_legs` and `profile_bar` bytecode untracked
  (PINNED 2026-12-23).
- AC2 — `pass_legs.py` — with its limit rewritten and committed the run exited 0, and again after `regen.py`,
  `kit.toml` and the two evidence files were committed; the base runner exited 3 at both. After the second
  run two `.pyc` files of the freshness preflight stood untracked, the write section 3 leaves out
  (PINNED 2026-12-23).
- AC3 — `delegating tree kills to process-monitor` — printed, with exit 0 and an empty porcelain listing.
  With `-B` taken out of the `$PROCMON_SCOPE` spawn alone, the run printed the same line and exited 3 with
  the `census` bytecode untracked (PINNED 2026-12-23).
- AC4 — `grep -cF '"$PYBIN" "$PROCMON_' tools/run-gates/run-gates.sh` — printed 0, and the `-B` form printed 3;
  over the base runner the two read 3 and 0 (PINNED 2026-12-23).
- AC5 — `run_pl_legs` — in a shell exporting `PYTHONDONTWRITEBYTECODE=1`, the new helper read `PL_RC` 3 over the
  base runner and 0 over this one. The helper at `e0f261ed`, with no `env -u`, read 0 over the base runner
  (PINNED 2026-12-23).
- AC6 — `grep -n 'bytecode' tools/run-gates/README.md` — printed the exit 3 paragraph's new sentences, and over
  the two suites it printed one comment each, both naming the proof verbs as the writer.
- seen-red — `run-gates canary` — red `facf0c1c33` — green `facf0c1c33` — `-B` taken out of the manifest program: section 14's green-exit and finding arms read exit 3; excerpt run alone and cut at its limit, no arm red over the restored runner before the cut

Owed to the close: the arm of `tools/run-gates/run-gates.test.sh` section 14 observed RED on its staged break,
`-B` taken out of the manifest program, and GREEN restored, as a seen-red line. The whole runs of the
`run-gates canary` and `run-gates evidence` suites wait for the owner's typed opt-in. S5, the daily held
job's green, is read after the landing.
