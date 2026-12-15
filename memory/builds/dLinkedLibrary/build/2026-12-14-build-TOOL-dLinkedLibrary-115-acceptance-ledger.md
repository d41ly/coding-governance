# TOOL-dLinkedLibrary-115 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-115
**Caused-by:** TOOL-dLinkedLibrary-115

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the pass
tree cut from `659db65645c2d6d5571a252a0ef56d312e5f262c`, under `python` (3.12), each a `python -c` call of
`tools/govkit/selftest.py#check_retire_reuse_step`, `tools/govkit/selftest.py#derive_unrun_steps`,
`tools/govkit/selftest.py#derive_step_phases` or `tools/govkit/selftest.py#arm_step_recorder` in process, over
scratch targets under `%TEMP%/rr115a`, `%TEMP%/rr115b` and `%TEMP%/rr115c`. Both `New arm:` lines of the spec's
Gates section are OWED to the main loop at the close, each red on its staged break and then green, and so is
every leg of that section, `govkit selftest` among them, a slow suite run only on the owner's opt-in.

The `tools/govkit/selftest.py#STEP_RUN_EXEMPT` seed is the spec's Scope S3 re-read at this pass's base, and it
differs from the spec's Inventory in one place: `tools/govkit/selftest.py#check_memory_tree_steps` runs the
`witness` of `memory_journal_alias.py` and `memory_front_matter.py` over gov's own root, so those two programs
carry a `down` row alone, where the Inventory exempted `witness` too, which the census would read `stale`.
Whether the seed equals what the whole suite spawns is OWED to the close's `govkit selftest` run (Scope S3).

**Evidences:** TOOL-dLinkedLibrary-115
- AC1 — `FAILURES []` — the call over `%TEMP%/rr115a` printed an `ok` line for every `lookup-step-` case,
  lookup, dangling, bom-override and bom-blank, then `FAILURES []`.
  The arm took 5.42s in process (PINNED by that run, the figure the AC7 clause states).
- AC2 — `dangling` — with `step_py` set to a copy of `tools/govkit/` under `%TEMP%/rr115b/gk` whose
  `retire_reuse_lookup.py` is the blob at `74a38311b^`, the call printed `FAIL lookup-step-dangling ...`, the
  base blob's witness printing "applied" over the missing `house_index.py`; every other case printed `ok`.
  This is the first `New arm:` line's red by a direct check; its red at the close on the staged break is OWED.
- AC3 — `['stale b.py up', 'unknown c.py up', 'unrun a.py witness']` — the criterion's call printed exactly
  that list.
- AC4 — `retire_reuse_lookup.py` — the criterion's call over the tree printed the three pairs `down`, `up` and
  `witness`, then `[]`.
- AC5 — `unrun retire_reuse_lookup.py` — the criterion's call over `%TEMP%/rr115c` printed the three
  `unrun retire_reuse_lookup.py` lines, then `[]`. A further probe armed the recorder twice and saw a
  `tools/govkit/upgrade_steps.py#run_step_isolated` spawn of the floor row's witness recorded as
  `('python_floor.py', 'preflight')` and a direct `Popen` with a tuple argv holding a path recorded, and
  `tools/govkit/selftest.py#check_step_census` printed `ok` for its two LIVENESS checks and its no-row check.
  The second `New arm:` line's red at the close, the `check_retire_reuse_step` call taken out of `main`, is OWED.
- AC6 — `check_retire_reuse_step (TOOL-dLinkedLibrary-115)` — `grep -c` printed `1` over each ledger
  Scope S4 names, and `git diff --stat` showed one changed line in each (DERIVED by those two commands).
- AC7 — `by TOOL-dLinkedLibrary-115's cases` — the `govkit selftest` row of
  `tools/run-gates/selftest-budgets.txt` carries the clause.
  Its figure is 1734, above 1725 at `3ebf5bc67` (PINNED: AC1's 5.42s x1.5, rounded up to 9s added). The `every held leg is budgeted, every budget row resolves`
  leg over it is OWED to the close.
