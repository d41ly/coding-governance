---
name: one-merge-base-read-as-the-only-one
description: a reader takes the one line that git merge-base prints as everything two histories share, and a history whose branches merged each other has several
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1#5
---

# One merge base is read as the only one

## Symptom

Code asks `git merge-base A B` and treats the answer as the point up to which the two agree. After two branches merged each other
git has several best merge bases and prints one of them. A commit that both sides hold can then lie outside it.

## Where it bit

What has landed, in `tools/memory-tree/routed_commits.py`, found by the closing review of aLapsedWaiver
(`memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md`, M3). It happens when a branch merges main while an earlier tip of that branch lands.

## The fix

- Ask "is this commit in both" of the two tips, or read `git merge-base --all` and accept what any base holds.
- Where one point is needed, as for a mark that is written, do nothing when there are several, and say so.

## Its gate

No machine gate. The question for a reviewer: is the reader of this merge base right when there are two?

## What this does NOT say

It does not say that every `git merge-base` is wrong. A diff scope that is only an estimate may take one.
