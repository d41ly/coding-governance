---
name: procedure-omits-a-step-its-gate-demands
description: a guide lists what a commit or a close must hold and leaves out one step a later gate checks, so work done exactly as written passes at the commit and fails at the bar
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1#2, 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1#11
---

# A procedure omits a step its gate demands

## Symptom

A new route is written as a list: this commit holds these files, in this shape. Its author walked the checks that run at
the commit. A check that runs later, at the bar or the push, wants one thing more, and in the older route something else
used to remind the run of it. Whoever follows the list to the letter is told of the gap by a red, an hour on.

## Where it bit

The close of a unit with nothing left to build, in `tools/unattended/VERBS.template.md`, found by the closing review of
aBusyIdler (`memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md`, item 2). The list named one deviation record per changed name and not the fold of it into the spec.
The routed-commits leg reds on an unfolded record. The usual reminder rides the unit harness's return, and this route has none.

## The fix

- Give the omitted step in the same list, with the tool or the role that does it.
- Before a route ships, name every leg that reads a file the route writes, and run each over a fixture that holds the
  optional parts too. The fixture closes of that unit carried no deviation record, so the leg was never met.

## Its gate

No machine gate: nothing derives the steps a leg wants from the leg. The question for a reviewer of a new route: which
later check reads each file this list names, and does the list satisfy it?

## What this does NOT say

It coexists-with `rule-stated-with-no-check-that-fails`, which is the other direction: there a rule has no check, and here
a check has no line in the rule.
