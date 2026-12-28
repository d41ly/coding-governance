---
name: filter-term-no-fixture-reaches
description: a selector term added to a row filter has no arm feeding the filter a row that the term alone excludes, so the term can be dropped with every arm green
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2#3, 2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1#M3
---

# A filter term no fixture reaches

## Symptom

A row filter is a conjunction, and a new term narrows it. The arms that existed feed it rows every
other term already excludes, or only rows the new term admits. Drop the term and every arm stays
green. The term prints nothing of its own: its effect is an element missing from a list, so a grep of
the suite for a printed line finds nothing to look for.

The tell to hand a reviewer: **for each term of the filter, name the row only it excludes, and find
the arm that feeds that row.** A term with no such row in any fixture is a term no arm covers.

## Where it bit

TOOL-dUnclaimedCitation-2 added the `CLAIMS_KINDS` name test to `read_own_slug_homes` in
`tools/memory-tree/record_kinds.py`, so a row outside that set carrying `claims = "own-slug"` gives
check 13 no own-slug home. The round-2 diff review caught it, MEDIUM 1 of
memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md.
Every arm stayed green with the term reverted, because the `check_row` plant greps a red and the
corpus-ids fixtures put `claims` on the `log` row only. TOOL-dUnclaimedCitation-3 added the corpus-ids
self-test arm whose `spec` row only that term excludes.

TOOL-aPunctualDriver-4 added a pattern test to `derive_live_readers` in `tools/policy/check_policy.py`, and no sub-case declared the
catalogue by a pattern. The closing review of that build found it, L1 of
memory/builds/aPunctualDriver/reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md.

The aSparedStart closing review of 2026-12-27 (`memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`, M3): the filter of `tools/hooks/annotations-read.js#readLandedRefs`
holds every ref under `refs/replace`, and no arm made one. The term could be dropped with 64 assertions green.

## The fix

Add one arm per term, fed a row that passes every other term and fails this one, with a control row
that passes them all, so a fixture whose rows are never read cannot pass. Stage the term's removal and
watch the arm red, then restore it and watch it green.

## Related

[[refusal-branch-with-no-arm]] — there the missing arm is a branch that prints a line of its own, so
a grep of the suite for each line finds the gap; here there is no line to grep.

[[fixture-passes-by-finding-nothing]] — there the arm reads the right surface and finds an empty
population; here the arm's population is real but never holds the row the term decides.

## Its gate

No machine gate. A check that every term of every row filter has an arm feeding it a row that term
alone excludes needs a join from a predicate's conjuncts to the fixtures that reach each, and nothing
in the tree builds one. It is a documented check: a reviewer asks the tell above of each new term.
