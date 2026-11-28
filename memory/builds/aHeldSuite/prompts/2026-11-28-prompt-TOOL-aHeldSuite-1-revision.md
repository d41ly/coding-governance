# Revision — aHeldSuite: TOOL-aHeldSuite-1 §7 F1 resolved by the owner

**Serves:** research TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

## The prompt

> Fix it here (Recommended)

## The brief

### Goal
Fold the owner's answer to §7 F1 into the spec as rev-2: mark F1 `RESOLVED (owner, 2026-11-28)` in place, picking
option (a) — a drift-audit arm first reached once S4 lands, and red, is fixed in this unit as one more inline red-fix
commit inside the lane's limits, attributed to its cause as §4 attributes the four — with (b), filing it as a new
unit, for a fix that needs a file a Non-goal names. Add the §8 revision-log line. Change nothing else. The owner's
answer, verbatim: "Fix it here (Recommended)", to the question "Fork F1 in the aHeldSuite spec: once the asksignals
FileExistsError is fixed, drift-audit will run arms it has never reached on main. If one of those is also red, should
this unit fix it or file it?"

### Items
1. `tools/codebase-map/map_lib.py@50f0bb52:53` takes its kit dir through `os.path.abspath`, never `resolve()`. Caused by 3b9d71f75.
2. The codebase-map e2e fixture copies the memory-tree kit and the gate-template stub kit carries a `coverage_join.py`
   stub. Caused by 9cb93347d.
3. The codebase-map baseline arm asserts `compared at upstream/main tip`. Caused by 3a7a51471.
4. The drift-audit trace-waiver fixture rows use the ledger's five-field grammar and the asksignals stub dir is made
   `exist_ok`. Caused by 3a7a51471.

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
