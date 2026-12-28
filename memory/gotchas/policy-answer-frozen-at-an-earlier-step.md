---
name: policy-answer-frozen-at-an-earlier-step
description: a policy key is read once at an early step, and the later step that does the governed act uses the stored answer after the policy has moved
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1#H8
---

# The key said auto when the work began

## Symptom

A long step reads a policy key at its start, stores what follows from it and finishes hours later. The owner changes the
key in between. The act that the key governs then happens under the old answer, and nothing says so.

## Where it bit

`run_settle` of `tools/improve/improve.py`, at `8f3fbd1e36`, read `improve.gates` before a grading of up to four hours.
`--apply` staged a gate batch from the stored answer and never read the key, also after `owner` had landed.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`, H8.

## The fix

- Read the key where the governed act happens, right before it, as well as where the plan is made.
- Give the act a way out that keeps the work when the answer has moved. A plain refusal can leave a state with no exit.
- An arm changes the key between the two steps.

Related: `retired-escape-leaves-a-state-with-no-remedy` is what a plain refusal here turns into.

## What this does NOT say

- It coexists-with `started-mark-outlives-a-finished-run`: there a mark outlives the run it speaks of, and here the run is still
  going and the answer it stored is no longer the policy's.
