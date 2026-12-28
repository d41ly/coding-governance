---
name: printed-remedy-discards-unchecked-work
description: a refusal prints a destructive command as the way out without checking that what it discards is only what the message names
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3#M2
---

# The way out throws away more than it names

## Symptom

A command refuses and prints what to run next. The printed command restores or deletes files. The files also hold work
that the refusal does not know about, and whoever follows the advice loses it.

## Where it bit

`run_drop` of `tools/improve/improve.py`, at `8c39628888`, refused while a batch was staged and printed
`git restore --staged --worktree` for the batch's files, also where the owner had staged an edit of their own there.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md`, M2.

## The fix

- Before a destructive command is printed, check that the content it discards is the content the message names.
- Where that does not hold, print the command that keeps the work, or name the file and leave the choice.
- An arm puts a foreign edit in the way.

Related: `destructive-step-before-its-precondition`, where the tool runs the step itself.
