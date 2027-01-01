---
name: normaliser-hides-a-changed-figure
description: a rule that removes volatile text from a comparison also removes a value that the change was not allowed to move
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1#H6
---

# The clock and the limit are both a number of seconds

## Symptom

Two outputs are compared after the volatile parts are replaced by a mark. The pattern knows the shape of the volatile
part and not its source, so a figure of the same shape that is no reading at all is replaced too, and a change to it
compares as equal.

## Where it bit

`NORMALISE` of `tools/improve/prove.py`, at `8f3fbd1e36`, turned each number before a unit of seconds into a mark. A
printed bound of `300 s` changed to `900 s` read as the same output.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`, H6.

## The fix

- Find what is volatile by running the same side twice, and take out only what differed.
- Compare every other figure as it is printed. A clock that happens to repeat then reads as changed, the safe side.
- Plant a changed figure of each shape that the pattern removes.

Related: `two-answers-to-one-question`, where the two values are both kept and disagree.
