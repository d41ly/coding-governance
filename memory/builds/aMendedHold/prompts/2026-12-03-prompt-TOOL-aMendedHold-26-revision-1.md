# Revision — TOOL-aMendedHold-26: the builder's divergence, returned to the spec writer

**Serves:** research TOOL-aMendedHold-26
**Caused-by:** TOOL-aMendedHold-26

## The prompt

> Revise the spec of TOOL-aMendedHold-26 at rev-2 so that its files-touched section names the
> generated files the builder's divergence lists and says the pass regenerates the codebase map,
> and change nothing else of its design.

## The brief

### Goal

DIVERGENCE: spec section 4 "Files touched (estimate)" lists only `tools/branch-reconcile/selftest.py`, but the pre-commit hook refuses the commit without a regenerated codebase map. Adding the module-level `seed_skeleton_links` (S1) changes the symbol inventory, and the hook's freshness check answered `FAIL test_generated_artifacts_are_fresh` / `STALE symbols.json — regen: python tools/codebase-map/gen_map.py --write`. The section would have to name `memory/map/generated/symbols.json` (plus whatever else `gen_map.py --write` re-renders under `memory/map/generated/` for a new function in that file) and say the pass runs that regen. It should also name `memory/builds/aMendedHold/README.md`, whose roster row the hook re-renders from the status header (as every sibling pass commit carries). The only alternative is a nested function, which contradicts S1 and AC1. Nothing else in the spec failed: the cited lines 663, 705 and 1357, `check_holds_file`, the floor of 96 and the untouched product all hold on the tree. Nothing is committed and the tree is as the builder found it.

### Items

1. Each unit of the build README's roster names one leg, or the legs that share one cause, and the
   leg's first failing reading. The spec diagnoses that reading to its cause.
2. The spec says whether the defect is in the product code or in the suite, and why.
3. The fix lands at the cause. Where the product is wrong the product changes; where the suite's
   fixture or expectation went stale against a deliberate product change, the suite changes to
   assert the current contract at least as strictly.
4. A leg that can close only by one of the forbidden moves is not fixed: the spec states the
   evidence, and the unit's outcome is a row of the owner-decision record.

### Acceptance

The leg's argv from `tools/gate-legs.json`, with `{prefix}` = `tools`, run alone exits 1 at the
build's base `41554698f` and 0 at the fix commit. The count of assertions the suite prints at the
fix commit is not below the count at the base. A unit over several legs holds for each of them.

### Gates

Each in-scope leg, alone. The pass legs after each unit's commit. No merge bar is run in this build
unless the owner asks for one.

### Non-goals

No speed-up of a slow leg. Not the twelve legs that reach their ceiling alone, nor any leg over
1000 s (PINNED) (TOOL-aDietedBar-1). Not the seven standing owner decisions: `routed commits name a specced unit`, `portability
(shell lines only shrink)`, `shell hygiene (a quoting hazard)`, `slow suites carry the opt-in
block`, `roles catalogue`, `writing practice (records and units)`, `instruction envelopes`. Not
`govkit acceptance matrix`, `routed commits`, `spawn budget` or `leak shapes`, which two sibling
branches own. No charter change.

### Limitations

- A fix may not make a leg check less: no raised ceiling or budget, new hold, guard, skip,
  exemption, waiver, baseline growth, deleted or loosened assertion, and no grader edited so its own
  red goes away.
- A role agent runs no suite. The main loop observes each leg red and green.
- A slow suite starts only on the owner's typed opt-in in this session. No agent writes a grant or
  routes around `check_suite_grant`.
- Nothing is merged or pushed. Commits stay on `branch/selftest-repair-eed124`.
- Node `a` is Windows with Git-Bash: `git -C` takes forward-slash paths.

### Reuse

Each leg's own suite and the code it grades are the seam; no new mechanism is planned. The alone-run
driver is `memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.py`. Recall
returned TOOL-aBenchedProbe-1, TOOL-aBenchedProbe-2, TOOL-aBoundedCeiling-10, TOOL-dWitnessedBar-5,
TOOL-aLeakedHandle-1 and TOOL-aWarnedSuite-3 for the held tier and its opt-in.
