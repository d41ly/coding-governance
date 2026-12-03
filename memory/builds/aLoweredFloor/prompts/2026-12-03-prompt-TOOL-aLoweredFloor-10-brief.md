# Brief — aLoweredFloor: the runner's path and scope reasons are one closed set, each checked, and its record counts what it scoped

**Serves:** research TOOL-aLoweredFloor-10
**Caused-by:** TOOL-aLoweredFloor-7

## The prompt

> Fix all of them now.

The owner's answer on 2026-12-03 to the question about the closing review's open findings.

## The brief

### Goal
Close items H2, M7, L2, L3 and L4 of the closing review `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, in `tools/run-gates/run-gates.sh` and its two suites.

### Items
1. **H2.** Arm P5 of `tools/run-gates/run-gates.evidence.test.sh` runs on a fresh proof: re-prove `pp` after P4 and assert the PROVEN line, or move P5 to sit after P1. Add a control that P5's run prints no `paths — pp is keyed on the whole tree` line, so the arm fails whenever its fixture is on the fallback.
2. **M7.** One arm per reason word the runner's read loop can print, over the lineage fixture: a proven, unguarded row whose `reads.paths` holds a non-plain element, asserting stderr names `not plain` and the leg is not reused after an outside commit; `py_reads.py` deleted from the scratch kit, the bar still runs, `pp` executes after an `other` commit, stderr names `no proof reader`; the proof row deleted, asserting `no proof row`; a row with `paths` and a guard, asserting item 3's wording and that its key moves with its guard; a guarded leg whose argv names a tracked file with a non-plain byte, asserting no `GATE reuse` under `GATE_REUSE=1`.
3. **L2.** For a row whose reason is `guarded`, the runner prints its own wording, for example `run-gates: paths — <leg> keeps its guard's key: its reads.paths is not used`, in place of the whole-tree line.
4. **L3.** The verdict record writes `scoped` beside `skipped`: the count in the GREEN and RED writers, 0 in the REFUSED one. The runner README's record key list names it. A scope arm of `tools/run-gates/run-gates.test.sh` asserts the record's `scoped` equals the count the summary prints.
5. **L4.** Delete the `keypaths` array nothing reads. `SCOPE_REASONS` in `tools/run-gates/pass_legs.py` and `PATHS_REASONS` in `tools/run-gates/py_reads.py` become the single source of the words the runner prints for each, adding the runner-side words (`no proof was read`, `no proof reader`, `guarded`, `not plain`, and any other). One selftest assertion checks that every `!reason` literal in the runner's manifest program and read loop is a member of the matching tuple.
6. `KIT_RUN_GATES_VERSION` moves; `tools/run-gates/README.md` and `help/pass-legs.md` are current. `FLOOR_ASSERTIONS` of each suite rises by its new pass lines.
7. The unit's acceptance ledger records what the pass observed, including H2's break (the guard pass reading `keyspecs[$i]` in place of `guards[$i]`) observed red by a probe, and that each arm's run is owed to the owner's slow-suite opt-in.

### Acceptance
Probes outside the suites: the H2 break staged in a scratch copy of the runner leaves `pp` unskipped on P5's fixture with a fresh proof, red, and skipped with the runner as built; the `guarded` wording prints for a hand-made row carrying both; a fixture bar's verdict record carries `scoped` equal to its summary count.

### Gates
`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · the pass legs. The pass runs no bar beyond fixture bars of its own probes, and no suite; the slow suites are left owed by the owner.

### Non-goals
No change to which legs reuse or scope. No manifest row gains `reads.paths`. No change to `pass_legs.py` or `py_reads.py` beyond the two tuples and their selftest assertion.

### Limitations
The arms are written and not run by the pass.

### Reuse
The lineage fixture and arms P1 to P5 in the evidence suite; the scope arms in `run-gates.test.sh`; the runner's existing verdict-record writers.

## Drawn from the session

> P5 claims "the paths never scope a run", but there are no paths for pp to be scoped by.
— agent, the closing review's item H2
