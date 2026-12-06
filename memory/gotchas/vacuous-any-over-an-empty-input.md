---
name: vacuous-any-over-an-empty-input
description: an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
kind: class
universal: true
coexists-with: guard-fed-the-value-it-supersedes
cause: logic
language: python
platform: any
from: 2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1#1
gate: leak shapes (every leftover ends within its bound)
---

# A quantifier guard over an empty input says nothing about the input

## Symptom

A guard stands for "something in the input was judged": `if any(p in verdicts for p in members):`
then stop. On an empty input `any()` is False and `all()` is True, so the guard is vacuous and the
code below it runs, on input it was never meant for. Nothing reds: the branch below does real work
and can turn a case that should fail into a pass.

## Where it bit

The re-take in `Fixture.check_verdicts`, `tools/process-monitor/leak_shapes.py`, and the two alive
checks that call it with whatever `read_members()` returned, unguarded. It was found by item 1 of
`memory/builds/aTetheredBrood/reviews/2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md`.
Handed no member, the re-take's break never fired, so it listed what the oracle held and judged
that instead: a row that should red `no member` could pass on a process it was never handed.

## The fix

Test the empty input in the guard itself, `if not members or any(...)`, so the empty case takes
the branch the author meant for it. Then stage a row with an empty input and see it red over a copy
of the guard without that clause: a row that only ever hands a non-empty input cannot tell the two
guards apart.

## Gated by

The `empty-hand` row of `check_handoffs` in `tools/process-monitor/leak_shapes.py`, which hands `{}`
and wants a red holding `no member`.

## Related

`vacuous-selector-empty-population`, the same silence at a path selector: there a selector matches
nothing and the check prints nothing; here a quantifier over nothing answers for the input.
