---
name: tip-equality-where-containment-is-meant
description: a reader asks whether the tip of a branch is the commit it looks for, and one further commit on top makes a landed commit read as absent
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1#M9
---

# A test for the tip where containment is meant

## Symptom

A reader wants to know whether a commit landed, or which landing is the newest. It compares the tip of the branch with the commit,
or looks for a record at the tip alone. That holds in the moment after the landing. Then anything lands on top, often a commit of
records by the same build, and the answer turns to "not landed" with no error.

The tell to hand a reviewer: **push one more commit on top and ask again. Does the answer change, and should it?**

## Where it bit

The closing review of build `dShippedRelease`, area A, round 1, M9. The wake of a landed commit in `tools/runtime/cadence.py` looked
for a landing record on the advertised tip alone. The walk of that same build lands its records a little later, and that commit has
no landing record, so the wake that cuts a release of the kits never came. `DEPL-dShippedRelease-149` names a second instance.

## The fix

- Ask whether the branch contains the commit, `git merge-base --is-ancestor`, and keep "cannot be asked" apart from "no".
- Where the newest of a kind is wanted, walk the first-parent line back to it, bounded, as
  `tools/runtime/cadence.py#read_newest_landing` does.
- Plant the commit on top in the fixture. A fixture that reads straight after the landing passes on the broken code.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
compares a branch's tip with a commit.
