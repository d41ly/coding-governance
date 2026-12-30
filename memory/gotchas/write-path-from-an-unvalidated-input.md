---
name: write-path-from-an-unvalidated-input
description: a write joins a field read from a remote record, a file or a caller into the path it creates, unchecked, so a field holding `..` puts folders and a file outside the tree it was meant for
kind: class
universal: false
cause: paths
language: python
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1#M1
---

# A write whose path comes from an unvalidated input

## Symptom

A program builds the path of a file it is about to write from a field somebody else wrote: a record on the remote, a row, an
argument. The folders are made as part of the write, so nothing fails on a path that never existed. A field such as `../../x`
creates them outside the repository. A later step may refuse the path, and by then the file is there.

The tell to hand a reviewer is one question: **does any segment of the path this call writes come from a value the program read,
and what refuses a `..` in it before the first folder is made?**

## Where it bit

The closing review of build `dShippedRelease`, area A, round 1, M1. `tools/loop/deploy_items.py#write_landing_report` named the
review folder of a build by the `builds` field of the landing record on the remote, which anyone who may push can write.
`tools/loop/deploy_items.py#check_landing_body` graded the record's form, its commit and its outcome, and not that field. The step
that refused the path returned an exit and raised nothing, so the undo that waits for an exception never ran.

## The fix

- Validate once, where the record is read: each field that names a folder is a plain name by the one check of such names, and the
  record that holds another is refused whole.
- Judge the finished path ahead of the write, by the same test the next step applies to it.
- Undo the write on a refused exit as well as on an exception.

## What this does NOT say

- `tree-removal-path-from-an-unvalidated-input` is the same field in a path that is removed. A write needs its own entry, since it
  succeeds with no sign and its undo is code too.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
writes a file named by data.
