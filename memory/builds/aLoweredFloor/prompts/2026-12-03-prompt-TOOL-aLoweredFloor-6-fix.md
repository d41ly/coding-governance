# Fix — aLoweredFloor: the scope pass must not scope a child the reuse block chose to execute

**Serves:** research TOOL-aLoweredFloor-6
**Caused-by:** TOOL-aLoweredFloor-6

## The prompt

> Yes, fix it

The owner's answer on 2026-12-03 to the question "Fix the review's high on the scope skip and reuse sampling next?".

## The brief

### Goal
Close item H1 of the closing review `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, findings 8 and 16. The scope pass of `tools/run-gates/run-gates.sh` writes `scoped` into the `.rc` of a child that the reuse block has already marked to execute, by a `.sampled` or an `.aged` marker. The post-dispatch sample block then runs that child, prints `nondeterministic` or `cache disagreement` for a leg that ran once, and writes a quarantine file for its key.

### Items
1. In the scope pass, a child whose `$WORK/$i.sampled` or `$WORK/$i.aged` exists is left running: it is tested beside the `.heldrun` test, and no `scoped` is written for it. A child with neither marker is scoped as today.
2. In the post-dispatch sample block, the `.sampled` arm acts only on a numeric rc. A leg holding a `.sampled` marker and an rc that is not a number is passed over, with no `runleg`, no `nondeterministic` or `cache disagreement` line, no cache deletion and no quarantine file.
3. One arm in `tools/run-gates/run-gates.evidence.test.sh`, beside the scope arms TOOL-aLoweredFloor-6 added: a proven pair whose child holds a cached ok, run with `GATE_REUSE=1` and `GATE_REUSE_SAMPLE=1` while the parent executes. It asserts that the child executes as a sampled leg, that no `GATE skip` line with `scoped` is printed for it, and that no `nondeterministic` line, no `cache disagreement` line and no `quarantine.` file names it. The arm is red against the runner before items 1 and 2. `FLOOR_ASSERTIONS` rises by the count of its pass lines.
4. The scope paragraph of `tools/run-gates/README.md` says a sampled or aged child runs, and `KIT_RUN_GATES_VERSION` moves.
5. The unit's acceptance ledger gains a record of what the pass observed, and states that the suite arm's run is owed.

### Acceptance
A probe that cuts the scope pass and the sample block from the runner's text and sources them over staged `$WORK` files shows: a child with a `.sampled` marker and no `.rc` gets no `scoped`; a child with no marker is scoped as before; a `.sampled` leg whose rc reads `scoped` is passed over by the sample block. Each is red against the runner at `199a3068e`.

### Gates
`run-gates evidence` · `run-gates canary` · `run-gates gov canary`. The pass runs no bar and no suite. The evidence suite is a slow suite and runs only on the owner's typed opt-in.

### Non-goals
No change to which pairs are proven, to `tools/run-gates/scope-proof.txt`, to `tools/run-gates/pass_legs.py`, or to the reuse block that writes the markers. No other item of the review.

### Limitations
The arm is written and not run by the pass. A fixture bar is the main loop's.

### Reuse
The scope pass and the sample block of `tools/run-gates/run-gates.sh`, and the scope arms and their stub pair in `tools/run-gates/run-gates.evidence.test.sh`.

## Drawn from the session

> the reuse block draws a child holding a cached ok as its sample, writes `$WORK/$i.sampled` and leaves no `.rc`, meaning the leg is to execute. The scope pass runs after both reuse blocks and tests only `.rc` and `.heldrun` on child and parent. It therefore writes `scoped` into the sampled child's `.rc` and removes no marker.
— agent, the closing review's item H1
