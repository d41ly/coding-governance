---
name: remedy-rewrites-the-sha-a-record-is-keyed-on
description: a refusal's remedy orders a rebase or an amend, and a record made for the old commit id is never joined again
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1#15
---

# The remedy rewrites the sha a record is keyed on

## Symptom

A check stores its verdict under a commit id. Later a refusal tells the caller to rebase or amend, which gives the work a
new id. The stored verdict now names a commit outside the history, so a red under it is never seen as open, a green never
closes it, and the commit that lands has no verdict.

## The instance

The closing review of units 36 to 39, round 1, item M6: the held-path refusal of `--merge` in `tools/unattended/pass-tree.sh`
ordered a rebase and a second merge, and said nothing of the check already started over the old commit.

## The fix

A remedy that makes a new commit id also orders the check of the new commit, and says the old verdict no longer counts.

## Gating

The refusal arm of the `pass-tree self-test` leg reads the remedy. The class has no machine gate: which records are keyed
on a commit id is not in the refusal's text.
