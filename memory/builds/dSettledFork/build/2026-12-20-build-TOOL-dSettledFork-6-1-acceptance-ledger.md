# TOOL-dSettledFork-6 — acceptance ledger

**Serves:** log TOOL-dSettledFork-6
**Caused-by:** TOOL-dSettledFork-6

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which answered OK with
the verb offenders unmoved at 1456 over the tree holding `tools/unattended/landing_run.py`. Every
observation below is the builder's pass-time reading on 2026-12-21, node d, from base `06b44c7018cf`, by
the AC commands themselves run from the worktree root; `$LR` is `tools/unattended/landing_run.py`. The
`New arm:` line of section 7 is owed its RED-first observation at the close, which AC2's reading below
already shows: the same command over `--kits 21816741` stops at `park`.

**Evidences:** TOOL-dSettledFork-6
- AC1 — `run_landing` — `python "$LR" --fixture` exited 0, every step of `STEPS` printed `ok`, and the summary read `landing-run: LANDED · 12 of 12 steps · first red none · 9 driver calls · 67 s · kits the tree`; `park` showed the row ending ` · pick one.txt`, `close` the row ending ` · pick land with the leg OWED`, `landed` `phase LANDED (derived: …)` with origin's record reading LANDING, `picks` `2 pick line(s) for 2 picked row(s)`. Its four runs that reached LANDED took 63 s, 68 s, 66 s and 67 s. (PINNED, observed)
- AC2 — `write_kit_files` — `python "$LR" --fixture --kits 21816741` exited 1 with `landing-run: STOPPED · 4 of 12 steps · first red park · 10 driver calls · 59 s · kits 218167411ae7f78c0984db4c5eb56d0fda7bbd06`; `park` red on `unknown argument … --pick`, `position` red on `answer awaiting`, `fix-write` and `fix-commit` red on `BLOCKED by scratch-guard: actions.free (read-only-probes)`, `verifying` red on the `--handoff tRun --code owner-decision` line, `close` red on `gates-green`, `landed` red on the phase VERIFYING, `picks` red with none; `preflight`, `dispatch`, `fix-record` and `owner-free` green. An earlier reading took 62 s. (PINNED, observed)
- AC3 — `resolve_kit_source` — `python "$LR" --fixture --kits 0000000` exited 2 printing only `landing-run: REFUSED — --kits 0000000: no commit of this repository answers to that revision`, no step line.
- AC4 — `build_landing_repo` — `git status --porcelain` and `git rev-parse HEAD` read before AC1 and after AC1, AC2, AC6 and AC3 were byte-equal, and `ls -d D:/tmp/lr*` found no directory under the temp directory.
- AC5 — `selftest-budgets.txt` — `grep -n 'landing_run.py'` shows the row `unattended landing-run fixture` at 102 s, `python {prefix}/unattended/landing_run.py --fixture`, and `landing_run.py` in the kit's `project-owned` list; `grep -c 'landing_run' tools/gate-legs.json` printed 0. 102 is the worst AC1 reading, 68 s, x1.5, under `DIRECT_CHECK_BOUND`'s 300; a Python parse of the row read four fields, a digit budget and `python`, a launcher the leg manifest's argvs open with. (PINNED, observed)
- AC6 — `FOREIGN_PREFIX_PROBE` — `FOREIGN_PREFIX_PROBE=1 python "$LR" --fixture` exited 0 printing `landing-run: preflight · ok · exit 0` then `foreign-prefix-probe: stopped after 1 arm`, and no later step.
- AC7 — `README.md` — `grep -n 'landing_run.py' tools/unattended/README.md` shows the section `## The landing run` naming both commands, `--kits`, exits 0, 1 and 2, and saying the lander and the bar are stubs and it is no proof of the real lander.
