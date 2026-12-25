---
name: held-suite-guard-misses-a-sibling-kit
description: a held self-test reads another kit's file, but its leg's guard names only its own kit, so an edit to the sibling skips the leg or reuses its stale green
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-11-05-review-TOOL-dFairHearing-43-47-diff-review#3, 2026-11-05-review-TOOL-dFairHearing-43-47-diff-review#7, 2026-11-05-review-TOOL-dFairHearing-43-47-diff-review#12, 2026-11-05-review-TOOL-dFairHearing-43-47-diff-review#16, 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#M3, 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#M8
gate: python reads (a name never bound, an import outside its guard)
planted: memory/gotchas/held-suite-guard-misses-a-sibling-kit.patch
---

# A held suite whose guard misses a sibling kit it reads

## Symptom

A leg in `tools/gate-legs.json` runs a suite that imports, sources or resolves a file from a SIBLING
kit — a parity arm comparing two implementations, a fixture built from another kit's engine. Its
`guard` names only the suite's own kit. An edit to the sibling alone moves the verdict the suite would
print, yet a scoped bar skips the leg, and the leg's reuse key, which hashes only the guarded paths,
carries the earlier green forward. The parity arm reads green for a check it never ran.

## Where it bit

aHeardState's `format-guard self-test` (`tools/hooks/format-guard.test.sh`) gained an AC6 arm holding
`tools/runlog/prose.py` to `tools/hooks/format-guard.js`, and its guard named only the hook files.
Closing review round 1 ids 2, 10, 14 and 25 found it from three lenses. The same shape stands in
`tools/hooks/scratch-guard.test.sh`, which resolves the run-gates kit through `resolve_kit_dir` while
its guard names none of it.

The closing review of dFurnishedOrders found two more shell suites
(`memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`, M3 and M8). `tools/roles/answered-calls.test.sh`
gained rows built from the role files and the rendered role index, and `skills/session-kickoff/manifest-check.test.sh`
an arm that runs the codebase-map kit's `map_diff.py`; neither leg's guard moved. A suite that gains an arm gains
the files that arm reads in its guard, in the same commit.

## The fix

When a suite reads a sibling kit, add the exact files it reads to that leg's guard: the module it
imports, what that module imports, and `{prefix}/lib/` when the suite inlines a resolver. Prefer exact
files to the sibling's directory, which can tip a shared guard past `BROAD_LEG_FLOOR` in
`tools/check-spec-tokens.py` and drop it out of the spec-tokens join.

Gated by the leg `python reads (a name never bound, an import outside its guard)` for a Python suite:
`tools/run-gates/py_reads.py` walks the import closure of each guarded leg whose argv runs a Python file and
reds a module its guard does not cover. A shell suite is not walked, `tools/hooks/scratch-guard.test.sh` among
them, because a shell walker is a build of its own. For those this record stays the checklist entry, selected
by `gotchas.py --for-paths` for a diff touching `tools/gate-legs.json`.

The `policy fixtures` leg's guard trace narrows this for one leg and no further: the guard trace joins
what the two runners hand a child, never what a child reads, so a checker's own reads stay this
record's question (memory/builds/dFairHearing/reviews/2026-11-05-review-TOOL-dFairHearing-43-47-diff-review.md,
ids 3, 7, 12 and 16).
