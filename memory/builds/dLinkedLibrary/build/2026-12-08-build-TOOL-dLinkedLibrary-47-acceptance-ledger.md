# TOOL-dLinkedLibrary-47 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-47
**Caused-by:** TOOL-dLinkedLibrary-47

No merge bar, no self-test suite and no gate leg ran in this pass, and it named no new function.
The pass declared the `adopt program selftest` leg through `tools/run-gates/leg_factory.py#run_new`, wrote
its subject pin with `python tools/govkit/govkit.py selfcheck --write`, its budget row, its whole-run
entry in `tools/run-gates/foreign-prefix.gov.test.sh` and its claim in
`memory/map/features/memory-tree-hygiene.md`, then re-rendered the map with `gen_map.py --write`. Its
probes ran on 2026-12-08 on node a from base `b0836ca38d36bce6c0bb65343a1474d402117166` (DERIVED), each
the criterion's own command or an in-process call of the function it names. Every line marked OWED is
the main loop's at the close, as are the legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-47
- AC1 — `tools/gate-legs.json` — `python leg_factory.py --list` in `tools/run-gates` printed `adopt program selftest` beside `tools/memory-tree/kit.toml`; the factory, not a hand edit, rendered the manifest row, whose argv reads `python3`, `{prefix}/memory-tree/adopt_program.py`, `--selftest`, with chunk `selftests`, subject `kit`, `enforces` `practice.verify`, stage `step.test` and ceiling 1672, twice the budget row (DERIVED). OWED: `gate-leg conformance` and `govkit selfcheck`, which read the row.
- AC2 — `derive_candidate_routes` — with `tools/memory-tree/adopt_program.py#derive_candidate_routes` patched in process to settle every split candidate `("major", True)`, `run_fixture("split")` printed `MISSED split never major` and returned 1; unpatched, `python tools/memory-tree/adopt_program.py --fixture --plant split` printed `held` and exited 0 (DERIVED). OWED: the New arm, the `adopt program selftest` leg seen RED on that staged break and GREEN restored.
- AC3 — `selftest-budgets.txt` — `grep -c "adopt program selftest"` over `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt`, `tools/run-gates/foreign-prefix.gov.test.sh` and `memory/map/features/memory-tree-hygiene.md` printed 1 for each (DERIVED). The budget row is an ESTIMATE from one direct `--fixture --plant` run per plant of `tools/memory-tree/adopt_program.py#PLANTS`, its nine plants summing 557.1 s, x1.5 rounded up to 836 (DERIVED). OWED: `every held leg is budgeted, every budget row resolves`, `foreign-prefix parity (every self-test at three prefixes)` and `codebase-map coverage + freshness`.
- AC4 — `seen-red` — the home of `TOOL-dLinkedLibrary-8`'s AC1 to AC8 arm is the `adopt program selftest` leg, which runs `tools/memory-tree/adopt_program.py#run_selftest`; `record-kinds` runs `tools/memory-tree/record_kinds.py#check_record_kinds` and no plant. OWED: the main loop's seen-red line for `adopt program selftest` under this block, its staged break `derive_candidate_routes` settling a split candidate major.
- AC5 — `--guards` — `python tools/run-gates/py_reads.py --guards "adopt program selftest"` walked the leg's import closure across `memory-tree`, `loop`, `memory-recall`, `playbook`, `policy`, `roles` and `runlog`, printed no gap and exited 0; the silence was checked to speak: `tools/run-gates/py_reads.py#derive_guard_gaps` over the same row with `{prefix}/runlog/` dropped from its guard named `tools/runlog/runlog_lib.py` (DERIVED). OWED: the `python reads (a name never bound, an import outside its guard)` leg.
