# Brief — aHeldSuite: the codebase-map and drift-audit held self-tests green again

**Serves:** research TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

The prompt arrived as the first message of a session started from another session. Its task paragraphs are
quoted below; the owner answered this session's READY card directly.

## The prompt

> Two kit self-tests that the bar holds fail on `origin/main` (`9dcc07a99` when this was written), by another session's run in a detached checkout. The bar runs them only under `GATE_SELFTESTS=1`. Never set that yourself; run the two suites directly.
> - `python3 tools/codebase-map/selftest.py`: `No module named 'coverage_join'` in the e2e install fixture, a `resolve()` lint, a remedy-path arm and a baseline arm.
> - `python tools/drift-audit/selftest.py`: four waiver-row arms ("not a ledger row, so it waives nothing"), then `FileExistsError` in its asksignals fixture.
>
> Re-run both suites at `origin/main` first, and attribute each failure to the commit that introduced it before fixing anything.
>
> Done means:
> - Both suites exit 0 directly.
> - Each failure's cause is recorded in a red-fix record.
> - Each fix is seen red on its break.
> - The bar is green.
> - It is landed by `bash tools/push-main.sh` only on the owner's explicit ask.

## The brief

### Goal
`python tools/codebase-map/selftest.py` and `python tools/drift-audit/selftest.py` both exit 0 run directly, each
red fixed at the commit that caused it.

### Items
1. `tools/codebase-map/map_lib.py@50f0bb52:53` takes its kit dir through `os.path.abspath`, never `resolve()` — the kit's
   own lint arm "kit commits to abspath, never resolve()" reds on it. Caused by 3b9d71f75, TOOL-dTotalRecall-13's red fix.
2. `tools/codebase-map/selftest.py`: the e2e fixture of "printed remedies name real paths" copies the memory-tree
   kit beside the map kit, as `test_shell_layer`'s fixture already does, and the stub kit of "gate template finds the
   kit at any prefix" carries a `coverage_join.py` stub, which the template now imports. Caused by 9cb93347d,
   PLAY-dOrderedCharter-19, which made the map require memory-tree's `coverage_join`.
3. `tools/codebase-map/selftest.py`: the baseline arm asserts the note `derive_baseline_additions` actually gives,
   `compared at upstream/main tip`, the compare's own why. Caused by 3a7a51471, TOOL-dWitnessedBar-16, whose new
   assertion wanted the base sha in a note that never carries it.
4. `tools/drift-audit/selftest.py`: the trace-waiver fixture rows are written in the ledger's five-field grammar,
   `<spec path>\t<unit>\t1\t<sha>\t<note>`, as `memory/project/trace-waiver.txt` is, and the asksignals arm's
   stub generator dir is made `exist_ok`, since `make_repo` already lays out that kit. Caused by 3a7a51471.

### Acceptance
Both suites exit 0 run directly at the branch head, where each named arm FAILed at origin/main 9dcc07a99. Each arm
FAILs at its causing commit and passes at that commit's parent. `build_records.py join red-fix` joins every
`Red-fix:` commit to its record.

### Gates
`codebase-map kit selftest` and `drift-audit selftest`, run directly; the full bar `bash tools/run-gates/run-gates.sh`,
when no lander runs.

### Non-goals
No change to `coverage_join.py`, `legacy_ledger.py`, `compare_base.py` or `drift_report.py`. Nothing under
`tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`. No `GATE_SELFTESTS=1` bar, no other
held suite, no landing without the owner's explicit ask.

### Limitations
Each fix commit fits the inline lane's limits (at most 3 paths and 69 lines under `ROUTED_PATHS` (PINNED, 2026-11-28), no spec path, no
added path) and carries `Red-fix: <leg>`, so each owes one red-fix record, filed under the causing unit's build.

### Reuse
`test_shell_layer`'s fixture (`tools/codebase-map/selftest.py`, the `shutil.copytree(m.MEMORY_TREE_DIR, …)` line)
is the memory-tree copy the e2e fixture lacks; `memory/project/trace-waiver.txt` is the row form the drift fixture
must write; `build_records.py new red-fix` is the record door. Recall terms used: held selftest red-fix codebase-map
drift-audit coverage_join waiver ledger row fixture.

## Drawn from the session

> Go with the aHeldSuite Tier-1 fix as scoped?
— agent, 2026-11-28, the READY card's hand-back question

## Owner confirmation

Asked: Go ahead with the aHeldSuite Tier-1 fix as scoped?
Answer: Go
