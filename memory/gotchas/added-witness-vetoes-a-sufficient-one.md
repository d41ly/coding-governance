---
name: added-witness-vetoes-a-sufficient-one
description: a second witness is added to strengthen a proof and is held to the full bar, so one that shows too little overrides one that shows enough
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2#M2
---

# The extra check that takes the proof away

## Symptom

A proof stands on one command. More commands are added so that it stands on more. Each is held to the bar of the first,
and one that cannot say anything about the change fails that bar, so a complete proof reads as none.

## Where it bit

`run_steps` of `tools/improve/prove.py`, at `71c21a7de2`: a leg that only imports a gate file joined the file's own check,
moved no altered tree and settled the commit `unproven`.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md`, M2.

## The fix

- Let an added witness bring a contradiction. Do not let its silence count.
- Choose it by whether it ran what changed, and not by whether it loaded the file.
- Where it says too little, say so in the answer and take the next one.

Related: `vacuous-any-over-an-empty-input` is the opposite reading of a silent input.
