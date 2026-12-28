# TOOL-aHonedEdge-12 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-12
**Caused-by:** TOOL-aHonedEdge-12

One builder pass, committed as `4da2e0e78b` and merged at `2425e751e0` on 2026-12-28, node a. "Builder" marks what the
pass observed by direct calls; "main loop" marks what was observed over the pass's tree before the merge, by
`check_applies` of `tools/improve/selftest.py` and by the driver in a scratch clone with a bare remote of its own. No held
suite was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-12
- AC1 — `run_step("forged", land=False)` — builder: the forged commit is graded and none is kept; one is kept under `broken='derive_state_file'`.
- AC2 — `run_step("open")` and `derive_state_file` — builder: a planted state is replaced, a second worktree gives the same path, a stopped settle grades nothing twice.
- AC3 — `run_apply` after `improve.gates` landed as `owner` — builder and main loop, inside `check_applies`: refused, nothing staged, the patch and one ask, WONTDO, `owed` answers `done`.
- AC4 — the wrapper of `measure_batches` — builder and main loop, inside `check_applies`: the gate batch gets no unit and one ask.
- AC5 — `run_apply` for the second unit of `two` first — builder and main loop, inside `check_applies`: refused both times, nothing staged; staged once the first stands.
- AC6 — `run_drop` and then `run_apply` — builder and main loop, inside `check_applies`: `reads WONTDO`, nothing staged, both rows end in the reason.
- AC7 — `run_drop` with the first unit's spec deleted — builder and main loop, inside `check_applies`: `Units` holds the second alone and `derive_answer` gives exit 0.
- AC8 — `bash tools/unattended/unattended.sh --trigger <slug> --subject <slug> --cause owed` — builder and main loop: exit 1 with check 37, no JSON, the run state unchanged; `<slug>-specs` prints its line. After a drop, by the builder: one JSON line, and the `done` line on stderr.
- AC9 — the same call for a build with no key — builder: old and new driver give equal stdout and stderr, also with `tools/improve/` moved away. Main loop: one JSON line and no line of the step.
- AC10 — `--review` on the slug that owes the step — builder and main loop: `run the closing review again over the head that holds its commits`, and nothing recorded.
- AC11 — the arms of §4 by hand, over the builder's own fixture — builder: the opt-in is refused with check 37, the three failures print one line each and record their round, and both breaks show, `--anchor=` and the test for `improve: owed`.
- AC12 — the module head of `tools/improve/improve.py`, the README, `help/improve.md`, `help/loop.md` and the verbs guide — builder: each states the rule, and the `git grep` for `state.json` prints nothing.
- AC13 — `python tools/memory-tree/check-arms.py --report` — main loop: the driver at 352 of 352, as before the pass.
- seen-red — `improve selftest` — red `4da2e0e78b` — green `4da2e0e78b` — by the main loop, `check_applies` with `improve.py` of `6cde7e89f8`: the second unit is staged first and the part stops; with the built one 34 assertions hold
- seen-red — `unattended driver selftest shard 4/8` — red `4da2e0e78b` — green `4da2e0e78b` — by the main loop in a scratch clone: with the ask taken out of `run_trigger` the review of a build that owes the step is fired

The new arms of `tools/unattended/unattended.test.sh` themselves were checked for syntax and never run: they stand in a
held suite.
