---
name: restated-rule-drops-its-other-arms
description: a rule is carried from the design that reasoned it into the text people follow, and a limit or a second case stays behind, so the shipped rule asks for more or less than was decided
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1#12, 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2#1, 2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1#11, 2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1#M4
---

# A restated rule drops its other arms

## Symptom

A spec states a rule with its bound: do this before each step, but read again only what moved. The shipped guide takes the
first half. Each reads well alone, and the spec's reader believes the bound is in force.

## Where it bit

The comparison rule of `tools/unattended/VERBS.template.md`, found by the closing review of aBusyIdler
(`memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md`, item 3). The design said that one comparison takes the whole remaining set, and that only a corrected or moved
unit is read again. The guide asked for the comparison before every dispatch, with no bound. It would have cost the time the unit was written to save.

The aSparedStart closing review of 2026-12-27 (`memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`, M4): the spec said that nothing is kept where no ref can be named, and
`help/annotations.md` promised the five-minute hold with no exception.

## The fix

- Carry the bound into the text in the same edit, or say in the spec why it is left out.
- When the condition a mode holds under changes, search every text that names the mode. The `/build` Skill moved a hosted
  build with a run to `mode: 'unattended'`, while a help page and a module docstring still gave it the attended mode.
- When a unit's product is text, walk the design section sentence by sentence and point at the shipped line for each limit.

## Its gate

No machine gate: no leg compares a design with the text it ships. The question for a reviewer: which limit in the
spec's design has no line in the diff?

## What this does NOT say

It coexists-with `amendment-leaves-its-other-half-standing`: there an edit leaves an old text behind, and here a new text
leaves part of its source behind.
