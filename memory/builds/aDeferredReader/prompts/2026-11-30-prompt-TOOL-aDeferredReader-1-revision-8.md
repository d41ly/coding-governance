# Revision — aDeferredReader: TOOL-aDeferredReader-1, the round-5 closing review's two items

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Fix pass now (Recommended)

> Fix pass for both

## The brief

### Goal
Revise `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md` from rev-8 to rev-9, then build it. The revision closes both items of `memory/builds/aDeferredReader/reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md`, CLEAN WITH FIXES, with the fixes their skeptics judged sound.
- Item 1, medium: `read_key_carriers` loads `design_lib` through `policy.load_design_lib` (`tools/policy/check_policy.py@0494bb8a:768`). That resolves the kit with `policy.py`'s own `resolve_kit_dir` (`tools/policy/policy.py@92e58bd5:1264`). The `kit-root-threaded` sub-case swaps only check_policy's global (`tools/policy/check_policy.py@0494bb8a:4712`), so the swap never guards the `design_lib` load.
- Item 2, low: the round-4 fix added no record to `memory/gotchas/rule-stated-with-no-check-that-fails.md`. That gotcha has no rule that a rule of several clauses needs one red per clause.
- The owner chose to fix item 1 here, although the original brief left the `kit-root-threaded` bypass out of scope. The full-fixture-run bypass that rev-4's non-goal names stays out of scope.

### Items
1. **The design_lib load (spec, then builder).**
   - Load `design_lib` through a check_policy-local loader that reads the module-global `resolve_kit_dir`, for example `load_design_lib(kit)` beside `load_tree_lib`. `read_key_carriers` calls it through `load_or_refuse`.
   - Staged alone, the load reverted to `load_or_refuse(policy.load_design_lib, KIT)` makes `reader-coverage-carried`'s `kit-root-threaded` sub-case red as `refused`, naming the non-copy root. Unbroken, it holds.
   - The README's kit-root-threaded sentence then holds for the `design_lib` load.
2. **The gotcha (spec; builder).**
   - `memory/gotchas/rule-stated-with-no-check-that-fails.md` gains a `## Where it bit` paragraph for aDeferredReader's round 4, item 1 (TOOL-aDeferredReader-1 rev-7 to rev-8).
   - It gains a `## The fix` bullet: a rule made of several clauses gets one sub-case per clause, each seen red with that clause alone dropped, and one full revert does not count.
   - `memory/gotchas/INDEX.md` is re-rendered.

### Acceptance
- `python tools/policy/check_policy.py --fixture reader-coverage-carried` exits 0 with 0 WRONG, run alone.
- With `read_key_carriers`' load reverted to `load_or_refuse(policy.load_design_lib, KIT)`, uncommitted, that run prints `kit-root-threaded` WRONG and exits 1.
- `python tools/policy/check_policy.py --fixture reader-coverage-deferred` still exits 0 with 0 WRONG, run alone.
- `python tools/policy/check_policy.py` exits 0 on the tree with `arm_reader_coverage · 0 finding(s)` and the three dTotalRecall dispositions.
- The gotcha's new paragraph and bullet are present, and `python tools/memory-tree/gotchas.py --check` exits 0.

### Gates
The `policy check` leg, `policy fixtures` (the reader fixtures run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- The `kit-root-threaded` bypass in the full fixture run, which rev-4's non-goal names.
- Both left-shift gate suggestions of the round-5 review: an arm over direct `policy.load_*` calls, and a `memory hygiene` arm over class dispositions.
- Changing `read_spec_token`, the disposition, its printed line, or which keys it disposes.
- TOOL-aDeferredReader-3, `tools/policy/policy.py`, `tools/memory-tree/gen_build_index.py`, `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.

### Limitations
The staged break runs from the main loop's scratch driver, one detached worktree per break. The fixture shows the load's kit thread in a planted repository, not on the real tree.

### Reuse
`load_tree_lib` and its use of the module-global `resolve_kit_dir`, `load_or_refuse`, and the `kit-root-threaded` sub-case of `RC_CARRIED`, unchanged. The review record names each fix and its file:line.
