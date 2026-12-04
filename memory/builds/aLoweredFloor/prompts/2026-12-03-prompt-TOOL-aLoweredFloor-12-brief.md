# Brief — aLoweredFloor: the runner's new key, scope and path-read logic moves to Python, and the suites fork no process for builtin work

**Serves:** research TOOL-aLoweredFloor-12
**Caused-by:** TOOL-aLoweredFloor-3

## The prompt

> Runner to Python, widen tests (Recommended)

The owner's answer on 2026-12-03 to the question of how far the shell-ratchet unit should go. Its option read: rewrite the 11 test-suite sites with bash builtins; move the runner's new key, scope and path-read logic into pass_legs.py/py_reads.py so run-gates.sh shrinks back toward its row; widen the test suites' and fork-count.sh's rows with widen records, as approved by the owner.

## The brief

### Goal
`tools/run-gates/run-gates.sh` measures 3967 code lines against its `portability (shell lines only shrink)` row of 3802. This build's units 3, 6 and 7 added most of that growth: the guarded leg's key words (`keyspecs`), the lineage key, the scope pass, and the path-set read loop with its reasons. Move that logic out of the runner into Python, so the runner calls it once per bar and keeps only the shim. The runner's code-line count then falls as far as the moved logic allows, and the pass reports the count it reaches against 3802.

### Items
1. The logic this build added to the runner that decides a value, not one that starts or waits on a process, moves to Python. That covers each guarded leg's key words, the path-set read loop with its fallback reasons, and the scope pass's choice of which child to scope. Its home is `tools/run-gates/pass_legs.py`, `tools/run-gates/py_reads.py`, or a module beside them that the runner kit ships; choose by the existing seam. The runner invokes it once per bar, with one process per bar rather than one per leg, and reads its answer with builtins.
2. **Same end outcome.** For every manifest and work-file state, the runner's keys, `GATE reuse`, `GATE skip ... scoped` and `paths —` lines, its rc words and its verdict record are byte-identical before and after. That includes the H1 rule (a `.sampled` or `.aged` child is never scoped) and unit 10's wording and `scoped` record key. An equivalence probe runs both runners over the same staged work files and fixture manifests, including every reason word, and diffs their output.
3. The `shell hygiene (a fork spent on builtin work)` sites this build added are rewritten with bash builtins: the `var-pipe` sites in `tools/run-gates/run-gates.evidence.test.sh` (87 measured against 78 registered) and `tools/run-gates/run-gates.test.sh` (167 against 165), plus any that units 8 to 10 add. Each suite then measures at or under its registered count. The registry `memory/project/spawn-idiom-sites.txt` is not widened.
4. The ledger of the unit records the runner's code-line count before and after, measured by the `portability (shell lines only shrink)` leg's own counter, and the count of each of this build's suite and `tools/gate-lint/fork-count.sh` rows. The main loop widens those rows afterwards through `tools/memory-tree/ratchet.py widen`, on the owner's approval quoted above. The unit itself widens nothing.
5. `KIT_RUN_GATES_VERSION` moves; the runner README and `help/` are current where they describe what computes a key or a scope.

### Acceptance
The equivalence probe of item 2, red when a planted difference (one reason word changed in the Python side) is staged, green as built. The two `shell hygiene` rows measured at or under their registered counts by the leg's own scanner run alone.

### Gates
`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · the pass legs, among them `portability (shell lines only shrink)` and `shell hygiene (a fork spent on builtin work)`. The pass runs no bar beyond its own fixture bars, and no suite; the slow suites are left owed by the owner.

### Non-goals
No change to which legs reuse, scope or key on paths. No change to the rows of the roughly 40 shell files that grew by merges from main. No move of test arms out of shell.

### Limitations
The runner cannot fall to 3802 if the code that remains is process control. The pass says how far it got, and the main loop widens what remains only with the owner's approval.

### Reuse
`tools/run-gates/pass_legs.py` and `tools/run-gates/py_reads.py`, which already own the scope and path proofs; the runner's existing one-process-per-bar Python calls; the `var-pipe` rewrite advice the leg prints.

## Drawn from the session

> shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
— the `portability (shell lines only shrink)` leg, bar `18ba2329-20261203T145601Z-w8`
