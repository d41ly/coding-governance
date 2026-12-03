# Brief — aMendedHold: the held self-test legs that fail alone, repaired at their causes

**Serves:** research TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30
**Caused-by:** TOOL-aDietedBar-1

## The prompt

The task reached this session from the session that ran build `aDietedBar`, which relayed the
owner's ask of 2026-12-02 for a repair build. Its words:

> Open and run a repair build for the held-tier self-test legs that fail alone.
>
> Scope (in). The 30 legs (PINNED) [TOOL-aDietedBar-1] with status `fail` in
> `memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.tsv`. Each leg's command
> is its `argv` in `tools/gate-legs.json` with `{prefix}` = `tools`. The first failing lines were
> read but none is diagnosed; treat nothing in those records as a diagnosis.
>
> First reproduce each of the 30 alone on your tree and record red. Drop from scope, with the
> evidence, any that is green alone now. Diagnose each at its cause and group legs that share one
> cause into one unit. Decide per leg whether the defect is in the product code or in the suite, and
> say which in the spec. Fix at cause. Each fixed leg must be observed red before and green after,
> alone, with its assertion count not lower than before.
>
> Hard constraints. A fix may not make a leg check less. Without the owner's explicit approval: no
> raised ceiling or budget, no new hold, guard, skip, exemption, waiver or baseline growth, no
> deleted or loosened assertion, and no editing a grader so its own red goes away. A leg that can
> only close that way goes on an owner-decision list with its evidence instead of being fixed. Do
> not write a slow-suite grant or route around `check_suite_grant`.

## The brief

### Goal

Each held self-test leg that fails alone is green alone again, fixed where its defect lives, or is
listed for the owner with the evidence that it cannot close inside the constraints below.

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

## Drawn from the session

> The owner ruled on 2026-12-02 that a test needing thousands of seconds in this repo is itself
> broken, and asked for a repair build for the 30 defects.
— agent, the starting session's task message

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: not asked of the owner in this session. The starting session's task message is the standing instruction: "Open and run a repair build for the held-tier self-test legs that fail alone."
