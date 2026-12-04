# Brief — aLoweredFloor: `--scope-prove` runs its clone clean, bounds every leg it runs, and contains every write it plants

**Serves:** research TOOL-aLoweredFloor-8
**Caused-by:** TOOL-aLoweredFloor-6

## The prompt

> Fix all of them now.

The owner's answer on 2026-12-03 to the question about the closing review's open findings. The same dialog left the slow suites owed ("Leave them owed"), raised the `check-unattended` fork ceiling to 834, left unit 7's path sets off with the ask that this is documented, and asked for landing after the fixes.

## The brief

### Goal
Close items M1, M5, M8 and L1 of the closing review `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, all in `tools/run-gates/pass_legs.py`'s `--scope-prove` verb.

### Items
1. **M1.** `run_scope_case` builds ONE environment that drops every `GIT_*` and every `GATE_*` name, and passes it to `run_git`, to the `git clone`, and to both `run_leg` calls. Started with an absolute `GIT_DIR` exported, the verb then acts on its scratch clone only.
2. **M5 and M8, folded.** `run_leg` starts the leg with `Popen` and reads it with `communicate(timeout=bound)`. On a timeout it kills the leg's whole process tree before the final read (`taskkill /T /F /PID` on Windows, a process group elsewhere), and it returns a timed-out flag, never the number 124, which a leg may exit with itself. `run_scope_case` sets `why` to a word naming which leg ran past its ceiling whenever either leg timed out, before any other rule. The docstring's "bounded by its row's `ceiling`" then holds on Windows too.
3. **L1.** Before each plant or append write, `run_scope_case` refuses when the resolved, case-normalised parent directory is not under the resolved scratch clone, or is its `.git` or under it. `run_scope_prove` keeps an early refusal that compares each component case-folded and stripped of trailing dots and spaces against `.git`.
4. **Arms**, in `tools/run-gates/run-gates.evidence.test.sh` beside the scope-proof arms: M1, a run with `GIT_DIR` exported to the throwaway clone's git dir, asserting the clone's `git log -1 --format=%s` is not a `probe: scope case` subject; M5, a stub parent sleeping past a 1 s (PINNED) ceiling, asserting UNPROVEN with the timeout word; M8, a stub parent that starts a sleeping child and exceeds a ceiling of a few seconds, asserting the verb returns within a stated bound. The selftest that holds the plant-path refusal gains a `.GIT/x` plant. `FLOOR_ASSERTIONS` rises by the count of the new pass lines.
5. `tools/run-gates/README.md` and `help/pass-legs.md` say what changed where they describe `--scope-prove`; `KIT_RUN_GATES_VERSION` moves if a file the runner kit ships changes.
6. The unit's acceptance ledger records what the pass observed, and that each new arm's run is owed to the owner's slow-suite opt-in.

### Acceptance
Probes outside the suites, each red against `pass_legs.py` at `18ba23293` and green after: a scope case run with `GIT_DIR` exported leaves the real repository's HEAD and index unchanged; a stub leg sleeping past its ceiling with a child holding the pipe returns within ceiling plus a few seconds and reads as timed out, not as a red verdict; a planted `.GIT/x` is refused.

### Gates
`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · the pass legs. The pass runs no bar and no suite. The slow suites run only on the owner's typed opt-in, and the owner has left them owed.

### Non-goals
No change to which pairs are proven, to `tools/run-gates/scope-proof.txt`, to `tools/run-gates/py_reads.py`, or to the runner `tools/run-gates/run-gates.sh`. `SCOPE_REASONS` belongs to unit 10.

### Limitations
The arms are written and not run by the pass. The process-group arm of the tree kill is not exercised on this Windows node.

### Reuse
`tools/run-gates/py_reads.py`'s `GIT_`-free environment for its git calls; `tools/gate-lint/fork-count.sh`'s unset of `GIT_*`; the tree kill the runner already uses for a leg past its ceiling in `tools/run-gates/run-gates.sh`, if one is reachable from Python.

## Drawn from the session

> build one env for `run_scope_case` that drops every `GIT_*` name as well as `GATE_*` and pass it to `run_git`, the `git clone` and both `run_leg` calls.
— agent, the closing review's item M1
