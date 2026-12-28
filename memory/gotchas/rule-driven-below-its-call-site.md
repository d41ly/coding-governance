---
name: rule-driven-below-its-call-site
description: an arm drives a rule directly with the right argument, and none drives the caller that has to pass it, so the caller can lose the argument with every arm green
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2#M5, 2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2#M8
---

# The rule is tested and its caller is not

## Symptom

A rule takes an argument that decides its answer. The arm calls the rule and passes the argument by hand. The one caller
in the product could pass nothing, and no arm would fail.

## Where it bit

The self-test of `tools/improve/`, at `71c21a7de2`, twice: the clocks that `measure_speed` hands to `scan_difference`, and
the memory root that `measure_commit` hands to `check_judging_file`.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md`, M5, M8.

## The fix

- Drive the outermost caller at least once for each argument that decides an answer.
- See the arm red with the argument taken out of the call, and not only with the rule broken.

Related: `refusal-branch-with-no-arm`, where the rule itself is never reached.
