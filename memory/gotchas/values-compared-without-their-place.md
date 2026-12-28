---
name: values-compared-without-their-place
description: a change detector compares values as a set or a count, so an exchange, a reorder or a rebinding reads as no change
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2#H1
---

# The same numbers in other places

## Symptom

A check has to refuse a change of a limit. It collects the values of the old and the new text and compares the two
collections. A change that exchanges two limits, points a rule at another constant or turns two bindings round leaves
both collections equal.

## Where it bit

`scan_constant` of `tools/improve/prove.py`, at `71c21a7de2`, one round after it was built to refuse a loosened limit.
`LIMIT = HARD` made `LIMIT = SOFT` and `n > 3 or m > 200` made `n > 200 or m > 3` both read as no change.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md`, H1.

## The fix

- Compare sequences in source order, each value keyed by where it stands.
- Count the name a rule loads as part of the value: a rebinding is a change.
- Plant an exchange and a rebinding, and not only another number.

Related: `containment-tested-one-way`, where a comparison asks for one side alone.
