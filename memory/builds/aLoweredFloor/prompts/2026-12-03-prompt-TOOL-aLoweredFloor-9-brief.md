# Brief — aLoweredFloor: `--prove-paths` counts every read it cannot see as a gap, and its refusing side is gated

**Serves:** research TOOL-aLoweredFloor-9
**Caused-by:** TOOL-aLoweredFloor-7

## The prompt

> Fix all of them now.

The owner's answer on 2026-12-03 to the question about the closing review's open findings.

## The brief

### Goal
Close items M2, M3, M4 and M6 of the closing review `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, all in `tools/run-gates/py_reads.py`'s `--prove-paths` and `--paths-check` verbs.

### Items
1. **M2.** The traced leg runs under an environment with every `GATE_*` and `GIT_*` name dropped. In `run_prove_paths`, a `read` or `list` row whose path is outside the root, and not under `sys.prefix`, `sys.base_prefix` or the system temp directory, is a gap of kind `read` whose detail is the absolute path. That makes an out-of-root read a gap by construction, whichever variable retargeted it.
2. **M3.** `run_prove_paths` resolves `git rev-parse --git-dir` and `--git-common-dir` once, and a `read` or `list` row under either is a gap of kind `read` whose detail is the path relative to that git dir. Design it together with item 1, so a linked worktree and the main checkout reach the same verdict.
3. **M4.** `TRACE_HOOK` records `os.fork` and `os.forkpty` as a `spawn` row, and `scan_trace_gaps` grades it as a gap of kind `spawn` with detail `os.fork`.
4. **Selftest plants** for items 1, 2 and 3 in `py_reads.py`'s own selftest.
5. **M6, arms** in `tools/run-gates/run-gates.evidence.test.sh` over the `pp` fixture, one per change: the reader also opens `other/b`; it lists the root; it spawns `git ls-files` with no pathspec; it spawns `bash`; the row declares `unused/`; `gp/f` holds `broken`. Each asserts exit 1, `prove-paths: UNPROVEN pp`, the named gap kind, and no `pp` row in `paths-proof.txt` after one was present. Add an arm that proves the fixture with `GATE_LEGS` exported to an out-of-root file, ending UNPROVEN or with the same set as the clean run. Add one `--paths-check` arm for `proof stale` and one for `no proof row`. `FLOOR_ASSERTIONS` rises by the count.
6. `tools/run-gates/README.md` and `help/` say what changed where they describe `--prove-paths`; `KIT_RUN_GATES_VERSION` moves if a shipped file changes.
7. The unit's acceptance ledger records what the pass observed, and that each new arm's run is owed to the owner's slow-suite opt-in.

### Acceptance
Probes outside the suites, each red against `py_reads.py` at `18ba23293` and green after: a stub leg reading a file outside the root ends UNPROVEN with a `read` gap; a stub leg run from this linked worktree that opens `<git-common-dir>/HEAD` ends UNPROVEN; a synthetic trace carrying an `os.fork` row grades a `spawn` gap.

### Gates
`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · the pass legs. The pass runs no bar and no suite; the slow suites are left owed by the owner.

### Non-goals
No manifest row gains `reads.paths`; unit 7 stays off. No change to which git forms `check_git_admitted` admits. No change to `pass_legs.py` or to the runner; `PATHS_REASONS` belongs to unit 10.

### Limitations
The fork arm of item 3 is not exercised end to end on this Windows node; its selftest plant is synthetic.

### Reuse
`py_reads.py`'s existing `scan_trace_gaps`, `derive_rel` and selftest plants; the `pp` fixture and arms P1 to P5 in the evidence suite.

## Drawn from the session

> make the out-of-root gap mandatory.
— agent, the closing review's item M2
