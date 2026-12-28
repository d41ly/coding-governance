---
name: counts-compared-across-two-units
description: a completeness test compares a count of one thing with a count of another, such as report items with raw findings, so a merge reads as a gap and a gap can read as whole
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2#M1
---

# Two counts of two populations, compared as one

## Symptom

A reader wants to know that it saw every entry of a record. It counts what it read and compares that with a tally the
record carries. The two numbers count different things: lines against items, items against raw findings, files against
rows. Where the writer merges, the count read is the smaller and a whole record reads as cut short. Where one entry is
written twice, or one entry fills in for another, the counts agree and a gap reads as whole. The fixture plants one of
each, so both sides are one and no arm can tell the two populations apart.

## Where it bit

`tools/memory-tree/gen_build_index.py#read_blocked_units` answers which units a blocked spec audit's blockers name, or none
where it cannot tell, which holds every unit the audit pinned. It counted the report's `**Specs:**` lines, of which the
review writes one per item, and compared them with the shape line's `blocker=`, which the review tallies over raw confirmed
findings. One item over two findings held every unit. Two lines under one item covered for a second item with none, and
released its unit. Its one arm with a tally of two over one line was described as a blocker that names no unit, so it
asserted the wrong answer for a merged item. The closing review found it as M1, beside H1, in
`memory/builds/dIndexedDesign/reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md`.

## The fix

Count both sides over one population, and name it:

- the completeness test is per entry: each item has a line of its own, which no total can stand in for;
- a tally in another unit is compared only after it is converted: the raw ids the item headings list are counted against the
  raw tally, and the items against it as a bound alone, since a merge makes items fewer and never more;
- what cannot be converted answers as unread, and the caller takes its strict branch;
- the arms plant a merge, one entry written twice beside one written never, and a population of none.

## The check

No machine gate: that two integers count two populations is meaning and not shape. This record is the checklist entry. For a
comparison of two counts, name what each one counts, and find the writer of each. Where the nouns differ, plant the record
in which one of the first holds two of the second. The arms of the instance stand in `test_coverage_region`, beside the
reader. [[parser-drops-rows-it-cannot-place]] is the sibling where no second count is taken at all, and
[[an-attested-count-must-count-what-the-grader-counts]] the one where a person writes the tally. It coexists-with
[[a-combined-diff-read-as-what-a-merge-changed]], whose merge is git's: that class reads a list too short, and this one compares
two counts that were never of one thing.
