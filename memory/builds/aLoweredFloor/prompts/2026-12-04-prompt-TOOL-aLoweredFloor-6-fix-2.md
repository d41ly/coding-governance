# Fix — aLoweredFloor: a child whose parent was reused is not scoped

**Serves:** research TOOL-aLoweredFloor-6
**Caused-by:** TOOL-aLoweredFloor-6

## The prompt

> Run slow suites

The owner's answer on 2026-12-04 to the question of how the landing should proceed, after the pre-push bar refused the push. The owner then typed the opt-in `slow suites: all`, and the main loop ran the four owed suites at `4bcf07ff9`.

## The brief

### Goal
Close the canary red the main loop observed at `4bcf07ff9`. Arm 15f of `tools/run-gates/run-gates.test.sh` (lines 4879 to 4890) fails two assertions. When the parent `big` is reused (`GATE reuse big`), the child `kid` still reads `(scoped: …)` in the bar output, and the verdict record's `scoped` count reads 1 where 0 is wanted. A reused parent does not execute in this bar, so its child must run or be reused on its own key. Scoping it means grading it by a run that never happened.

### Items
1. Find where the scope choice treats a reused parent as executing. Since TOOL-aLoweredFloor-12 that choice lives in `tools/run-gates/pass_legs.py`, which the runner reads once per bar. The runner's reuse block also writes the parent's state before the scope pass reads it. Fix it at the one place every caller routes through, so a child is scoped only when its parent executes in this bar. A reused, held, sampled, aged or held-and-run parent keeps today's behaviour for its child where the suites already pin it.
2. The H1 rule of the first fix pass holds: a `.sampled` or `.aged` child is never scoped.
3. `KIT_RUN_GATES_VERSION` moves. The README's scope paragraph says a reused parent does not scope its child, if it does not already.
4. The unit's acceptance ledger records what the pass observed. It states that the canary and evidence suite runs are the main loop's.

### Acceptance
A direct probe of the scope choice over staged state is red against `4bcf07ff9` and green as built. The state has a proven pair whose parent reads as reused and whose child holds no rc. The probe shows the child is not given `scoped`. A control pair whose parent executes still scopes its child. Arm 15f is not edited.

### Gates
`run-gates canary` · `run-gates evidence` · the pass legs. The pass runs no suite and no bar beyond its own fixture bars. The main loop re-runs the canary and evidence suites on the owner's typed opt-in.

### Non-goals
No change to which pairs are proven, to `tools/run-gates/scope-proof.txt`, or to the assertions of arm 15f. No change to the two inherited suite reds: evidence AC2 (`GATE_CAUSE`) and the gov canary's map claims on the `portability` legs, both red on main at `6dbd38193`.

### Limitations
The pass proves the fix with its probe. The arm's own run is the main loop's.

### Reuse
The scope choice in `tools/run-gates/pass_legs.py` and its caller in `tools/run-gates/run-gates.sh`. Arm 15f and its fixture helpers `run_hv_bar` and `read_hv_record` in `tools/run-gates/run-gates.test.sh`.

## Drawn from the session

> canary: honest verdicts — scope: a child whose parent was reused is not scoped: got [1], wanted [0]
— `run-gates.test.sh` at `4bcf07ff9`, run under the owner's `slow suites: all`
