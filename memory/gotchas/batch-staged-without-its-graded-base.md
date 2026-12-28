---
name: batch-staged-without-its-graded-base
description: a change proven on top of another one is applied after a check of its own files alone, so the other one may be missing
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1#H9
---

# Proven on a tree that is not there

## Symptom

Two changes are graded in order, the second on top of the first. Each is applied by its own command, which checks that
the files it writes stand as they did when it was graded. The first was refused, skipped or reverted, and the check
passes, because the two touch different files.

## Where it bit

`run_apply` of `tools/improve/improve.py`, at `8f3fbd1e36`, compared only the gate batch's own files with its graded
parent. Without the ordinary batch below it, it staged a tree that nobody had graded and called it proved as a whole.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`, H9.

## The fix

- Check the base and not only the files: each file that the graded parent changed stands on the branch as it was graded.
- Refuse by naming the change that is missing.
- An arm applies the second change first.

Related: `compare-sides-read-a-moving-ref`, where the base moves under the comparison instead.
