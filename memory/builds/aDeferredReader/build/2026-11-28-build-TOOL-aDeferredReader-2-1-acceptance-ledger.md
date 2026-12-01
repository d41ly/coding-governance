# TOOL-aDeferredReader-2 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-2
**Caused-by:** TOOL-aDeferredReader-2

Every reading below is the main loop's, node a, 2026-11-28 and 2026-11-29. Each was taken at the built commit
`24351f3aa` over the unit's base `a299aecfa`. No merge bar ran. The staged breaks ran in detached scratch worktrees
of `24351f3aa`, which were removed afterwards.

AC3's `run_reader_carried` break does not print the line the spec names. With the hold removed, the probe never
reaches its `import state` line. `run_reader_coverage` then dies with `FileNotFoundError`, copying
`tools/memory-tree/tree_lib.py` from the carried repo's deleted temp kit. The leak is the one the spec names: the
next runner reads a `tree_lib` bound to the deleted copy. The probe reds, so the arm is seen red, though not in the
spec's words. AC4 sees the same break red in the exact words.

The whole `policy fixtures` suite is not green at `24351f3aa`. It ends at exit 1 with 24 `WRONG` lines across 23
cases, all inherited:
- `dbb85e5e7` holds the same 24.
- `9dcc07a99` holds the same 22 lines (PINNED, the AC2 runs of 2026-11-28), plus 230 `guard-trace` lines in place of 2.

The reds are the `budgets-cap-*` cases, two `fixtures-guard-census` files, `presets-core-only` and `guard-trace`.
No `reader-coverage` case and no `module-state` line is among them. The brief's whole-suite observation therefore
holds for this unit's arm only. That arm reads `186 case(s) fingerprinted, 0 left a kit module outside <lib>` in the
whole run.

**Evidences:** TOOL-aDeferredReader-2
- AC1 — `--fixture reader-coverage-deferred` — exit 0 and `grep -c WRONG` 0. It prints ten case lines in `RC_DEFERRED`'s order. `carrier-deferred`, `carrier-malformed` and `carriers-both-deferred` read `green`, and `carrier-inprogress`, `carrier-mixed`, `carrier-untracked`, `carrier-unmatched-name`, `carrier-fenced`, `carrier-unparsed-header` and `carrier-other-build` read `red`. It also prints `policy-fixture: module-state · 1 case(s) fingerprinted, 0 left a kit module outside <lib>`.
- AC2 — `--fixture reader-coverage-deferred` — each of the seven breaks in the spec's table was staged alone and uncommitted. Each exits 1 with exactly one `WRONG`, on its named sub-case. Five sub-cases read `green` where `red` is expected: `carrier-untracked`, `carrier-unmatched-name`, `carrier-fenced`, `carrier-unparsed-header` and `carrier-other-build`. `carrier-malformed` reads `raised`, a `DesignRefusal` naming the bPlanted unit-2 spec, under the `strict=True` break. `carriers-both-deferred` reads `green` as expected. Its WRONG comes from its disposition line failing the exact-line check, because the paths print unsorted. (Corrected after closing review round 2's L2. The first version of this line said six sub-cases read `green` where `red` is expected.)
- AC3 — the spec's probe — prints three `wrong 0` lines and `import state: equal`. With the hold removed from `run_reader_coverage`, it prints `import state: differs` naming `design_lib` and `tree_lib`, with `path equal False`. With the hold removed from `run_reader_carried`, it dies with the `FileNotFoundError` the paragraph above records.
- AC4 — `--fixture reader-coverage-carried` — exit 0 with one line, `policy-fixture: module-state · 1 case(s) fingerprinted, 0 left a kit module outside <lib>`. With the hold removed, it exits 1 with eight `module-state · WRONG: reader-coverage-carried left <module> at <path>, which no longer exists` lines, `tree_lib` and `id_grammar` among them. With the hold and `remove_repo(t)` both removed, the same eight lines end `, outside <lib>`.
- AC5 — the spec's second fenced block — first run against the live `origin/main`. By then `origin/main` sat at `03ef4e6c0`, 483 commits past `9dcc07a99` (PINNED, `git rev-list --count`, 2026-11-29), with dBoundRoles landed. The base checker printed 13 findings, and the built one exited 0 with 13 dispositions. Ten of those are dBoundRoles keys whose carriers read DEFERRED on this branch and CLOSED on `03ef4e6c0`. The run was therefore re-done in a `--shared` scratch clone with `origin/main` pinned to `9dcc07a99` and HEAD at `24351f3aa`. There, `inputs equal=0`, the base run exits 1 and the built run exits 0. The filtered `diff` prints exactly the four `<` and four `>` lines AC5 names, in its order, `help.atlas` naming the TOOL-dTotalRecall-26 spec and the other two the TOOL-dTotalRecall-14 spec. AC5's first red-when trips: the two `arm_summaries` lines differ. Both name base `9dcc07a99dc3` with the same counts, and differ only in the label, `(origin/main tip)` against `(merge-base of HEAD and origin/main)`. `arm_summaries` resolves its compare base at `kit`, not `repo` (`tools/policy/check_policy.py@24351f3a:510`). The base checker therefore reads its own worktree's HEAD, `9dcc07a99`. This is the `kit-root-threaded` bypass §3 leaves out, so the spec's sentence that both runs resolve HEAD to the built commit does not hold for this line, and no edit of this unit can make it hold.
- landing tree — `python tools/policy/check_policy.py` — on a scratch merge of `24351f3aa` into `origin/main` `03ef4e6c0`. The two record conflicts were resolved by taking the union of `memory/project/readme-contract.txt` and this branch's `memory/LIVE.md`. The run exits 1. The three dTotalRecall keys print as dispositions. `arm_reader_coverage` keeps 4 findings, `prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and `roles.effort.default`, owner dBoundRoles, landed at `03ef4e6c`. Their only carriers, TOOL-dBoundRoles-10 and TOOL-dBoundRoles-21, are CLOSED there, so the disposition rightly leaves them as findings. No other arm reds.
- AC6 — the spec's greps — each of the seven sub-case names is in the README paragraph. The two gotcha records carry their lines under `## Symptom`, `## The fix` and `## Where it bit`. `grep -n "read_import_state\|module-state" tools/policy/check_policy.py` names the module docstring, the six runners and `run_fixture`. `gotchas.py --check` exits 0 with an advisory only.
- AC7 — `grep -c '"id": "<name>"' memory/map/generated/symbols.json` — prints `1` for each of `read_import_state`, `read_kit_modules` and `check_module_state`.
- seen-red — `policy fixtures` — red `24351f3aa` — green `24351f3aa` — `reader-coverage-deferred` run alone under each AC2 break in turn. Each break makes its own sub-case WRONG, and each run exits 1.
- seen-red — `policy fixtures` — red `24351f3aa` — green `24351f3aa` — `reader-coverage-carried` run alone with `held = read_import_state()` and `held.close()` removed from `run_reader_carried`. The module-state arm prints eight WRONG lines and the run exits 1.

## Rev-3 re-observation

The main loop took these readings on node a, 2026-11-29, at `442e1b408`. That commit holds the rev-3 fix pass, `df29b6f11`, and the re-rendered gotcha index. The spec's rev-3 restates AC3's `run_reader_carried` red-when and AC5's compared lines. Each reading below is taken against rev-3's text.

**Evidences:** TOOL-aDeferredReader-2
- AC1 — `--fixture reader-coverage-deferred` — exit 0, `grep -c WRONG` 0. It prints the same ten case lines in order, with `carrier-deferred`, `carrier-malformed` and `carriers-both-deferred` green, and the `module-state · 1 case(s) fingerprinted, 0 left a kit module outside <lib>` line.
- AC3 — the spec's probe — prints three `wrong 0` lines and `import state: equal`. With the hold removed from `run_reader_carried` it prints no `import state:` line and exits 1. Its traceback runs through `run_reader_coverage` (`:4173`) and `build_reader_coverage_repo` (`:4158`) and ends in `FileNotFoundError` on `…\pol-0lprhai3\r\tools\memory-tree\tree_lib.py`, under a removed temp directory, which is rev-3's red-when word for word.
- AC5 — the spec's second fenced block, run verbatim — prints `inputs equal=0` and `built 442e1b408… pinned 442e1b408… origin/main 9dcc07a99…`. The base exits 1 and the built run exits 0. The `diff` prints exactly four `<` lines (the `arm_reader_coverage · 3 finding(s)` line and the three `has no reader` lines) and four `>` lines (the three DEFERRED dispositions, `help.atlas` naming TOOL-dTotalRecall-26's spec and the other two TOOL-dTotalRecall-14's, then `arm_reader_coverage · 0 finding(s)`). The `arm_summaries` line is excluded, as rev-3 states.
- AC6 — the spec's greps — `grep -c "naming unit 2's spec" tools/policy/check_policy.py` prints `0`. `kit root` appears under the gotcha's `## The fix`, and `red-when tripped` under `## Where it bit`. `gotchas.py --check` exits 0 after `442e1b408` re-rendered `memory/gotchas/INDEX.md`. The builder's commit left that index stale, so the check exited 1 before the re-render.
