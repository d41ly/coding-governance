# TOOL-dLinkedLibrary-61 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-61
**Caused-by:** TOOL-dLinkedLibrary-61

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `308ec10bc50c6b319699d3139b825f68de6e884a` on node d (Windows), each a run of the criterion's own
command at the worktree root, or a direct probe of `tools/memory-tree/gotchas.py#cmd_observe` over a
scratch fixture under the run's scratch directory, removed after. Every line marked OWED is the main
loop's at the close, as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-61
- AC1 — `observe-tree-hang` — a direct probe of `cmd_observe` over the case's stub, the `tree hang leg` of `ceiling` 2 whose `bash -c` argv starts a `python -c` grandchild that writes its pid and sleeps 10 s, printed `observed — c-tree · tree hang leg · unobservable` with `    past 2s` beneath it, returned in 2.8 s, and one second later `tasklist` named no process for the grandchild's pid (DERIVED from the builder's probe). The same probe with HEAD's `subprocess.run(capture_output=True)` body of `run_bounded` swapped in printed the same verdict but returned in 10.8 s, past the case's 5 s bound, so the case's condition reads RED there (DERIVED from the builder's probe; the Windows red the criterion names). OWED: the `New arm:` arm in `tools/memory-tree/gotchas.py#cmd_selftest` seen RED at the close, and the `gotchas selftest` leg.
- AC2 — `run_tree_kill_py` — `git grep -n "^# >>> run_tree_kill_py" -- tools/memory-tree/gotchas.py` printed one line, and `diff` of the two `awk`-cut, `tr -d '\r'`-piped slices of `tools/lib/run_tree_kill.py` and `tools/memory-tree/gotchas.py` printed nothing, exit 0 (DERIVED by the criterion's own commands). OWED: the `python resolver (behaviour + inline parity + idiom ban)` leg, whose `run_tree_kill_py` row grades the copy, at the close.
