---
name: comment-claims-a-complete-list
description: a comment or a spec calls the cases it names the only ones left, from the cases its author happened to try, so a reader stops looking where another case exists
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1#3, 2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1#14
---

# A comment claims a complete list

## Symptom

A change replaces one computation by a faster one that answers alike on real input. The author tries some odd inputs, finds
one that differs, and writes that it is THE difference left. The word is a proof nobody made.

## Where it bit

`read_first_commit_date` in `tools/unattended/lib-unattended.sh`, found by the closing review of aBusyIdler
(`memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md`, item 5). The comment named one history shape on which the new walk differs from the old one. The
skeptics ran two more, one of them with no merge at all.

## The fix

- State the condition under which the answers can differ, and give the shapes seen as examples of it.
- Write "the only" or "the difference that is left" where an argument covers every case, and nowhere else.

## Its gate

No machine gate: a claim of completeness is prose. The question for a reviewer who meets one: what argument, and not which
trials, rules out the next case?

## What this does NOT say

It coexists-with `comment-claims-a-check-the-case-does-not-run`: there the false claim is about a test, and here about the
set of inputs.
