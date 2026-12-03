# Revision — TOOL-aMendedHold-3: the builder's divergence, returned to the spec writer

**Serves:** research TOOL-aMendedHold-3
**Caused-by:** TOOL-aMendedHold-3

## The prompt

> Revise the spec of TOOL-aMendedHold-3 at rev-2 so that its code citations name the blobs and
> lines the builder's divergence lists, and change nothing else of its design.

## The brief

### Goal

DIVERGENCE: spec section 4 (Design, "The cause, and where the defect sits" and "The fix") and section 5 (AC3's `figure:` line) pin their code citations to blobs that are not the files they name, and three cited gate lines are wrong. Nothing was written; the tree is as I found it.

1. `tools/workflows/check-review-join.sh@a1cc7710` — the oid `a1cc7710` is `tools/memory-tree/record-kinds.toml`. The gate's blob at HEAD and at base `41554698` is `36a91f7a`.
2. `tools/workflows/check-review-join.test.sh@ce07553f` (the two table rows, the "35 call sites ... at blob `ce07553f`" sentence, and AC3's `figure:` line) — the oid `ce07553f` is `tools/memory-tree/record_kinds.py`. The suite's blob at HEAD and at base is `f7a6fea1`. Both wrong oids are unit 1's files.
3. Gate line numbers, read at `36a91f7a`: `SELF_EXCLUDE` is defined at line 38 (spec says 40), the population filter is at line 120 (spec says 119), and the empty refusal's `echo` is at line 125 (spec says 124).

What the spec would have to say: section 4 cites `tools/workflows/check-review-join.sh@36a91f7a:38`, `:120` and `:125`, and `tools/workflows/check-review-join.test.sh@f7a6fea1:470` and `:507`; section 4's "35 `arm '` call sites" sentence and AC3's `figure:` line name blob `f7a6fea1`.

I returned rather than built because closing the spec freezes it, and the builder may not correct the citations.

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
