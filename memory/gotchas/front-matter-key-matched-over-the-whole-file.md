---
name: front-matter-key-matched-over-the-whole-file
description: a reader of one front-matter key matches its line pattern over the whole file, so a body line opening with the same word is read, dropped or rewritten as if it were the key
kind: class
universal: false
cause: logic
language: python
platform: any
from: 2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2#1
---

# A front-matter key matched over the whole file

## Symptom

A check leaves one front-matter key out of what it measures, or reads or rewrites that key, with a
pattern such as `^budget:[^\n]*` in multi-line mode over the whole file. Every body line that opens
with the same word matches too. A measure that ignores the key ignores any amount of body text put on
such a line, so the check passes on the growth it exists to catch.

## Why

In multi-line mode `^` means the start of any line, and a front-matter block has no mark on its lines
that a body line lacks: only the position between the two `---` fences makes a line a key. The files
at hand carry no such body line, so the pattern looks right on every one of them.

## Where it bit

dFreeFlow's follow-up diff review, id 1: `BUDGET_LINE_RE` in `tools/roles/check_roles.py` was
substituted over the whole role source, so R5's growth rule measured a role and the same role plus a
4000-character body line opening `budget:` as equal (PINNED, 2026-12-20, the review's probe).
TOOL-dGradedGrowth-1 cut the text at the end of `FRONT_MATTER_RE`'s match and looks for the key in
the first part alone.

## The rule

**Cut the front matter off first, then look for the key in it.** Use the parser's own fence pattern
for the cut, so the two agree on where the block ends, and admit the key shapes the parser admits,
such as a space before the colon. A change that says "this key is ignored" owes a case where the same
text sits in the body and is not ignored.

## Gate

The `body-key` case of arm 55 in `tools/roles/adopt-roles.test.sh`, the `roles adopter self-test`
leg's suite: a role with one long body line opening `budget:` must be an R5 defect carrying
`grew from`. It covers that one reader; no gate looks for the class elsewhere.
