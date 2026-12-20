---
name: retired-name-reintroduced-by-a-fix-pass
description: a unit takes a name out of the tree and shows its absence, then a later fix pass of the same unit writes the name back, in a comment or a message, and nothing runs the absence probe again
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1#L2
---

# A fix pass writes a retired name back

## Symptom

A unit retires a name, and one of its acceptance criteria is an absence probe: a `git grep` for the name
that may hit only a few listed homes. The first pass makes the probe hold. A fix pass then repairs something
else and explains its repair, and the explanation spells the retired name. The unit closes with its own
criterion failing as written.

## Where it bit

Unit 28 of the dWellOiledMachine build retired a conf key family. AC8 of its spec,
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md`, admits four homes for
the name. The unit's fix pass 72aef58e3 re-keyed an arm of `tools/unattended/adopt-unattended.test.sh` and
named the family in the arm's comment, a fifth home. The closing diff review found it, as its L2.

## Cause

The absence was observed once, at the first pass, and recorded as held. A fix pass is written against the
red it repairs, so its author reads that red and not the unit's acceptance criteria. A comment is where the
name comes back most easily, because saying what a line used to do invites the old spelling, and no code
path reads a comment.

## The fix

Say what the retired thing was without spelling it: "the retired resume-schedule keys", not the key itself.
Where a record must spell the name, put it in a home the criterion already admits.

The neighbouring class is
[retirement-inventory-misses-readers-by-value](retirement-inventory-misses-readers-by-value.md): that one
misses readers that do not spell a name, and this one brings a spelled name back.

## How to see it before shipping

After the last fix pass of a unit that retired a name, run every absence probe in its spec's §6 again, over
the committed tree, and compare the files it lists with the homes the criterion admits.

## Detection

No machine gate: nothing re-runs a unit's §6 absence probes after its last fix pass. This is a documented
check of the review checklist, selected by `gotchas.py --for-diff` when a diff touches a file named above.
