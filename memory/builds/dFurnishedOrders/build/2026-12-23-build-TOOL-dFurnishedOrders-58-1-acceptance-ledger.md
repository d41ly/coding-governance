# TOOL-dFurnishedOrders-58 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-58
**Caused-by:** TOOL-dFurnishedOrders-58

No merge bar, no self-test suite and no gate leg was run by this pass. The observations are probes and reads on node a, 2026-12-24, from base `35696d6024`, the file name being the one the spec declares. The probe of the case `interrupt` cuts its body out of `tools/roles/adopt-roles.test.sh` and runs it by `python -B` over `tools/roles/roles_lib.py#run_bounded`, with stubs, pid files and venvs in the run's scratch directory. OWED at the close: the gates of the spec's section 7, and the RED-first observation, inside its suite, of the case `interrupt` of arm 75 under the break the `New arm:` line stages, the landed launch word under a venv's interpreter.

**Evidences:** TOOL-dFurnishedOrders-58
- AC1 — `tools/roles/roles_lib.py#run_bounded` — with the stub that writes a reaped process's pid the case printed `DEAD PROBE: stub pid is not the child's pid`; with the stub that exits while its helper writes the stub's pid, the one line `DEAD PROBE: stub pid <n> not live before the interrupt`, `<n>` equal to the `Popen` pid. S1 and S2 are held.
- AC2 — `git grep` — neither `read_process_created` nor `os.kill` is spelled in the suite, and after each run of AC1 the held handle's `poll()` answered an exit code. S3 is gone.
- AC3 — `sys._base_executable` — the grep prints the stub's launch line. Under a scratch venv's interpreter the case passed, and with the launch word put back to `sys.executable` the same run printed `DEAD PROBE: stub pid is not the child's pid`. Both readings were taken under a venv of Python 3.12 and under one of 3.15. S4 is built.
- AC4 — `os.name` — the case's own list of steps, evaluated, is `reap` and `return` for `posix`, and `taskkill`, `reap` and `return` for `nt`. S5 is gone.
- AC5 — `DEAD PROBE: stub never started` — with the stub that exits before it writes, the case printed it after the 5 s that `TOOL-dFurnishedOrders-52` gives an ended child; with that early stop taken out of the body it printed the same only after the whole 45 s bound of `TOOL-dFurnishedOrders-46`. Unit 52's `New arm:` line for the suite names both stagings. Both figures are PINNED in the `interrupt` case of `tools/roles/adopt-roles.test.sh`. S6 is held.
- AC6 — `tools/run-gates/selftest-budgets.txt` — the `govkit selftest` row's budget is over the formula of the `t` and the `u` its own note states. S7 is held.
- AC7 — `tools/run-gates/selftest-budgets.txt` — the `roles adopter self-test` note says `R` is the worst of the readings whose second field is `ok`. With that clause taken out, the row equals the one at the base byte for byte, its budget included, and no other row moved. Over a scratch `.leg` file holding an `ok` row and a `timeout` row with a larger fourth field, the sentence gives the `ok` row's figure. S8 is built.
- AC8 — `tools/unattended/lib-unattended.sh#read_attribution_tokens` — over this build's commits, the ones it gives units 45 and 46 that write outside `memory/` are the ones whose `Pass:` trailer names each, and the trailerless commit of a scratch repository carried the id its subject names. S9 and S15 are held.
- AC9 — `**Evidences:**` — in the ledgers of units 48 and 49 every line under it opens `- `. Over a scratch ledger with a token that wraps, the join of each bullet with its continuation lines found the token and `grep -n` did not. S10 is held.
- AC10 — `tools/unattended/lib-unattended.sh#resolve_generated_indexes` — its answer holds `memory/map/generated`. S11 to S13 are gone.
- AC11 — `git ls-files` — the pathspec prints unit 46's acceptance ledger alone, and unit 49's spec does not spell `-46-ledger`. S14 is gone.
- AC12 — `tools/govkit/selftest.py` — it spells neither `read_legs_for` nor `legs-for`. S16 is held.
- AC13 — `tools/govkit/selftest.py#derive_guard_misses` — the suite names `check-spec-tokens` on the line of `late` alone, and over that checker's path and the landed guard the function answers that path. S17 is gone.
- AC14 — `tools/govkit/upgrade_steps.py#target_context` — `apply` over the four scratch targets exited 2 each, naming `prefix`, `kit`, `kit.check-wiring` and `answers` in turn, with no `Traceback`; over a fifth whose `prefix` is a string it exited 0. S18 is held.
- AC15 — `tools/govkit/selftest.py#read_receipt_lines` — every line holding `/RECEIPT]` stands in it or in its own case. S19 and S20 are held.
- AC16 — `tools/govkit/selftest.py#read_emit_problems` — over the stated stdout it answered `(2, ['a', 'b'], [])`. S21 is held.
- AC17 — `memory/builds/dFurnishedOrders/BACKLOG.md` — one SEV and one KEEP row stand for each of `TOOL-dFurnishedOrders-68` and `TOOL-dFurnishedOrders-69`, and `govkit selftest` is on their two ask rows alone. S22 and S23 are held.
- AC18 — `tools/check-spec-tokens.py#derive_guarded_legs` — the broad set over the landed manifest equals the one over a copy in memory without the leg's home rows, and a copy whose leg gains `{prefix}/workflows/` differs by that guard. S24 is held.
- AC19 — `git show` — `0a255d782e` names `tools/gate-legs.json` and no waiver file, and `ec8714d53a` adds rows that open `govkit selftest <- `. S25 is gone.
- AC20 — `memory/builds/dFurnishedOrders/RUN.md` — unit 50's `dispatch` rows name `memory/builds/dFurnishedOrders/README.md` and `memory/backlog/TOOL.md`, and the AC4 line of its ledger names both ask ids. S26 and S27 are held.
