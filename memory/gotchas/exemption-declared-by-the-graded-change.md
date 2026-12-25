---
name: exemption-declared-by-the-graded-change
description: a check reads the list of what it lets off from the very change it grades, so a change can write its own exemption
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1#10, 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1#28
---

# An exemption is declared by the change that it exempts

## Symptom

A rule has an exception list, a declaration or a marker in the tree. The check reads that list as the graded change leaves it. A change
that adds itself to the list, or weakens the check the list names, passes.

## Where it bit

The red-fix limits of aLapsedWaiver, found by the audit of its specs before any code stood
(`memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md`, H1). A fix could hand-edit a guarded file and declare it as generated in the same commit.

## The fix

- Read the exemption from the first parent of the graded commit, and never from the commit.
- Count the item where the commit changes the file that declares the exemption.

## Its gate

The AC13 arm of `tools/memory-tree/routed_commits.py` holds this instance. For the class, ask where each input of a check comes from.

## What this does NOT say

It narrows `inputs-inside-the-subjects-reach` to one input, the exemption. Two commits can still do in two steps what one may not.

- It coexists-with `check-grades-one-layer-of-a-layered-config`: there the check never reads the layer that holds the value; here it reads the
  right list, but from the change it grades.
