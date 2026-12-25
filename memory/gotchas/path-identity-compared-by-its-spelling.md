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

The closing review of dBridgedDrive, round 1, item M2: a junction gives one directory two spellings. The census of
`tools/lib/rel_path.py` derived a prefix from its own `__file__`, which keeps the junction's spelling, and used it to
leave files out of the list git printed, which holds the physical one. The prefix matched no path, the exclusion dropped
out in silence, and a clean tree read red.

## The fix

Refuse the odd spelling where the path is first written down, and name the tracked one. Then fold letter case in the one
comparison every reader shares, where `core.ignorecase` is true.

Test a prefix derived from `__file__` before it filters git's paths: one that is absolute, or whose first segment is
`..`, names nothing under the root, so refuse and name both directories.

## Gating

Two arms of the `unattended self-test` leg hold the first instance, and the `census` row of part 2u of
`tools/lib/resolve-python.test.sh` the second. The class has no machine gate: whether a comparison of two
texts is a comparison of two paths is not in the line.
