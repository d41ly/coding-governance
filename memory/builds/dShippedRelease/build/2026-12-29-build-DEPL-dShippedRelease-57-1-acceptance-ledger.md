# DEPL-dShippedRelease-57 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-57
**Caused-by:** DEPL-dShippedRelease-57

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was run
alone by `--case`. Where a repair answers a leg, the reader that leg calls was called over this tree by `python -c`, which stands
in for the leg and does not replace it.

**Evidences:** DEPL-dShippedRelease-57
- AC1 — `python ci_emit.py --fixture --case baseline-red` — the copy names its action by a tag before anything is planted. It exits
  1 and its line reads `MISSED · baseline 1`, with the finding of the red copy and not the plant's, an unused row that exits 1 over
  a green copy too.
- AC2 — `python ci_emit.py check --root <scratch copy> --workflow <copy of gov's workflow>` — a row for `actions/cache` that no file
  uses exits 1 naming the row, and with that row taken back out it exits 0. The case `rows` of DEPL-dShippedRelease-8 holds it too.
- AC3 — `python ci_emit.py --fixture` — driven case by case: every line of a plant prints `baseline 0`, and that value is the exit
  the step read. `baseline-red` is exempt by name, by deviation. OWED: the leg `emitted ci self-test`, which runs the set whole.

**What the unplanted command of each case answers.** `pins`, `permissions`, `rows` and `malformed` read a fresh copy for each plant,
and it exits 0. `render`, `refusals` and `values` read a project that opted in, and it exits 0. Before this pass the plants
`no-table` and `no-file` of `render` printed a baseline nobody had read, and `no default branch` of `refusals` printed one read
before its project had changed. Each reads its own now. `baseline-red` is the one whose baseline is 1.

**Seen to miss.** With the baseline step made to answer 0 unread, `baseline-red` held alone and the whole set counted it missed:
`was not stopped by its baseline: it held`.

**The guard arm.** The reader of the leg `python reads` named a gap on each leg whose entry imports the loop kit, and names none
now. Four imports were cut. `deploy_items.py` asks the backend by `verdict_backends.py read` alone, reads the point registry as
TOML data as the policy kit does, and has the supervisor fill a runner's argv in a process. `kit_walk.py` asks the kit factory for
its order in a process. The guards of `offer selftest` and `kit walk selftest` gain the files `secret_scan.py` brings:
`facts.py`, `grants.py`, `harness.py`, `hosts.py`, `launch.py`, `points.py`, `preflight.py`, `redaction.py` and itself, all of the
runtime kit. `record door fixtures` needed none.

**The params arm.** Each of the nine was dead and is out of its signature and its calls. None was a value the body forgot:
`check_halt_over` reads the landing record afresh, `run_deploy_current` judges HEAD, and the two of `kit_walk.py` take what
they need from the target and the row. The stale row of `run_hole_probes` is out of the `unread-params` ledger.

**The core's ledger.** `practice.security` was a pending row whose practice a leg enforces, and it is deleted. The reader names no
such row now.

**NOT REPAIRED: the leg `loop termination`.** Its stale rows of `dIndexedDesign` stand. With them deleted `check_stale_rows` is
quiet and `check_counted` reds each of the same cycles, since the definition still holds them with no bound, and every other
build's composition loses its excuse for them. The repair is a bound on those item routes, which is the design of that build.

**Cases driven.** `deploy_fixture.py --case core-ci` and `release_fixture.py --case slot` held, each after its stub or its plants
were widened: the first reads the refusal of the kit's own program, and the second a supervisor that fails and one that does not end.
Unchanged but for a dropped parameter, `release-hold` and `engine-walk` of the loop kit held, and so did `on-fail` of the integrations
kit, `cadence-daily` of `kit_release.py`, and `install-order`, `attend-dies` and `install` of `kit_walk.py`.

**Not driven.** `check_refused` lives inside the suite `settings-merge selftest`, so its calls were counted against its signature and
not run.
