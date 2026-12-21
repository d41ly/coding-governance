---
name: timestamp-units-mixed-in-one-comparison
description: one predicate compares timestamps read in two units, nanosecond integers beside seconds, so one half of the comparison always holds and the check reduces to its other half
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1#M3
---

# Two clocks, one inequality

## Symptom

An overlap or ordering check reads its bounds from two sources that stamp time in different units. A
nanosecond integer beside a seconds reading is larger by nine orders of magnitude, so every comparison
between the two halves comes out the same way. The predicate still evaluates, and it reports on one
half of the condition it names: it goes red where nothing overlapped, or green where something did.

## Where it bit

Section 9x's AC4 awk in `tools/run-gates/run-gates.test.sh` compared field 6 of a `.leg` row with
`$EPOCHREALTIME` readings taken by the fixture's sleeper. `runleg` in `tools/run-gates/run-gates.sh`
writes that field as `${EPOCHREALTIME/[.,]/}000`, an integer in nanoseconds, while the sleeper's
`.start` and `.end` files hold seconds. So `v[1] < v[4]` always held, and the check read only whether
x started before o's retry ended. The closing diff review of dLeanLanding found it (its M3).

## The fix

Read every bound of one predicate from one source, in one unit, converting at the read where two
sources must meet. Then assert that the values share a magnitude before comparing them, so a unit that
moves turns the check red instead of half-true. Unit 3's fix pass reads every bound from the `runleg`
stamps and asserts each is a nineteen-digit integer.

## Gating

No machine gate for the class: which fields of a record are which unit is not declared anywhere a scan
could read. This record is the checklist entry.

## Related

- It coexists-with `refusal-message-prints-a-figure-its-check-does-not-compare`: both leave a check
  comparing two figures that count different things, but there the refusal prints a figure its check
  never compares, and here the check itself compares readings taken in two units.
