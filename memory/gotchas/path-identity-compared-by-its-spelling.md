---
name: path-identity-compared-by-its-spelling
description: two spellings of one file, in another letter case or with backslashes, are compared as text and read as two files
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1#3
---

# A path is compared by its spelling

## Symptom

A guard asks whether two records name one file, and compares the two texts. On a file system that ignores letter case,
or takes a backslash as a separator, one file has several spellings. The guard answers that they differ, and admits
what it exists to refuse.

## The instance

The closing review of units 36 to 39, round 1, item H1: `check_path_held` in `tools/unattended/lib-unattended.sh` read
a path as free where a sibling pass had declared it as `Tools/lib/x.sh` or `tools\lib\x.sh`.

## The fix

Refuse the odd spelling where the path is first written down, and name the tracked one. Then fold letter case in the one
comparison every reader shares, where `core.ignorecase` is true.

## Gating

Two arms of the `unattended self-test` leg hold the instance. The class has no machine gate: whether a comparison of two
texts is a comparison of two paths is not in the line.
