# Revision — TOOL-aMendedHold-24: the owner's answer to fork F1, marked in the spec

**Serves:** research TOOL-aMendedHold-24
**Caused-by:** TOOL-aMendedHold-24

## The prompt

> Revise the spec of TOOL-aMendedHold-24 at rev-2 so that fork F1 carries the owner's resolution
> mark in its own span, with the `ratified` pointer and a revision-log line, and change nothing else
> of its design.

## The brief

### Goal

The owner answered fork F1 in this session on 2026-12-03. Asked "May a suite's exit table gain
exempt: rows for exits that can write no run-log line?", the owner typed "Approve rows", which is
option (a). The builder's pass was refused at commit by the hygiene check 12: a terminal status with
F1 carrying no conforming resolution mark in its own span. `memory/TEMPLATE-SPEC.md` gives the form,
`RESOLVED (owner, 2026-12-03): (a)`, and asks for the `ratified 2026-12-03` pointer on the header
tail. The builder's staged change matches the spec as written, so no scope item, criterion or design
choice moves. The status header stays as the dispatcher left it in the tree.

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
