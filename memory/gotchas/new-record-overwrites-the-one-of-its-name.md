---
name: new-record-overwrites-the-one-of-its-name
description: a record is written as new under a name that already has one, so the old text, its instances and its gate link are gone
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3#5
---

# A new record overwrites the one of its name

## Symptom

A step hands over a name as new, and the writer creates the file without a look at what stands there. The commit shows
the file as changed and not as added, while its subject says that a record was added. The old text is only in git.

## The instance

The closing review of units 36 to 39 of the aCountedHours build, round 3, M2. Round 2 named two classes as new. Both had
a record. The writer replaced them with a shell redirect, so `tools/run-gates/run-gates.sh` and
`tools/policy/check_policy.py` no longer selected their classes. The review's own test compares a new name only with
the names handed to that run (`tools/workflows/tier2-review.js`).

## The fix

Look for the file before the write. Where it exists, add the instance to it. After the commit, read its name-status
list: a record that is new shows `A`.

## Gating

No machine gate yet. TOOL-aCountedHours-41 asks for one.

- It coexists-with `TOOL-cBriefedPilot-2`: that decision holds a set of directives, and shares only common words with this
  class.
