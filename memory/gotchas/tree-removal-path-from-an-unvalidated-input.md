---
name: tree-removal-path-from-an-unvalidated-input
description: a recursive removal joins a field read from an input file into the path it deletes, unchecked, so a field holding `..` or a separator steers the removal outside the folder it was meant for
kind: class
universal: false
cause: paths
language: python
platform: any
from: 2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1#L1
---

# A tree removal whose path comes from an unvalidated input

## Symptom

A tool builds a path by joining a field it read from a file, a slug or a folder name, onto a root
it owns, then removes that path recursively with `shutil.rmtree` or `rm -rf`. Nothing checks the
field's shape, and nothing checks that the joined path still sits under the root. A field such as
`../../x` resolves outside the root, and once the path exists the removal deletes whatever folder it
names: the operator's tree, a sibling clone, a home folder. The tool works on every input its author
wrote, so the bug shows only on the first hostile or mistyped row.

The tell to hand a reviewer is one question: **does any segment of the path this call removes come
from a value the tool read rather than one it built, and what refuses a `..` in it?**

## Where it bit

The closing diff review of build `dLinkedLibrary`, round 1, confirmed it as L1. The bench verb of
`tools/codebase-map/house_index.py`, `--bench`, removed `<tree>/memory/builds/<slug>` with the slug
taken straight from its cases file, whose reader `tools/codebase-map/house_index.py#read_cases` only
skipped the head lines before parsing. The case's `short` and `repo`, which name the folders the
bench builds and clones from, were unchecked too.

## The fix

Validate once, at the read: each field that becomes a path segment matches one plain segment whole,
`[A-Za-z0-9][A-Za-z0-9._-]*`, and the tool refuses the whole input, naming the record and the field,
before it builds or removes anything. Then, at the removal, check containment as a second, separate
rule: the resolved path sits strictly under the resolved root it was meant for, and the removal is
refused where it does not. TOOL-dLinkedLibrary-116 did both, in `read_cases` and in
`tools/codebase-map/house_index.py#check_inside` before the `shutil.rmtree` of `run_bench`.

## The check

No machine gate covers the class. The `bench` plant of `tools/codebase-map/house_index.py` refuses
three traversal cases of this one instance, which is not the class: a new removal elsewhere is
graded by nothing. This record is the checklist entry, selected by `gotchas.py --for-paths` for a
diff touching the bench, and a reviewer of any diff adding a recursive removal asks the question
above.
