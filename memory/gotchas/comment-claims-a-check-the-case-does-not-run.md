---
name: comment-claims-a-check-the-case-does-not-run
description: a comment over a group of test cases says that every case is checked a certain way, and a case added later is not
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2#11
---

# A comment claims a check the case does not run

## Symptom

A comment above a block of test cases says that every case is asked twice, or in every state. A later case joins the
block without the second question. The next reader takes the comment for coverage, and the untested state stays untested.

## The instance

The closing review of units 36 to 39, round 2, item L2: the comment in `tools/unattended/check-unattended.test.sh` said
that every UNHELD history is asked on the run's branch and on its prepared merge. Two histories were asked on the
branch alone.

## The fix

Give the new case the check the comment names, or name in the comment the cases that go without it. Better, put the two
questions in one helper that every case calls.

## Gating

No machine gate: what a comment promises is prose. A reviewer of a new case reads the comment above its block.
