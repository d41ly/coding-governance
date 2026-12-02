# Brief — TOOL-aTetheredBrood-22: TOOL-aTetheredBrood-21's review, its medium and its low

**Serves:** research TOOL-aTetheredBrood-22
**Caused-by:** TOOL-aTetheredBrood-22

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D3 The review of kill and refusal code has converged, with no open high or medium finding.

## The brief

### Goal
Close both items of `reviews/2026-11-27-review-TOOL-aTetheredBrood-21-diff-round1.md`, the review of unit 21's reader fix, which converged in round 1 with no blocker and no high, as the items state them.

### Items
1. Item 1, MEDIUM: S1's moved-start and refused-start clauses of `owner.py#read_identities` are claimed observed by AC1, but no arm stages either one. Add the pure arm the review's fix names, in `test_an_ended_row_has_no_verdict`, which stubs `owner.read_process_table` for the second read and stubs the Windows and Git Bash identity reads. It stages three rows: a known start, 5, that the second table shows as 6, which has no identity; a start of None at the first read that the second table shows as 6, which stays present and unread; and a start of None at both reads, which takes the normal read. Each row is seen red over a copy of `owner.py` with its clause removed: the `row["start"] is not None` guard, then the moved-start disjunct.
2. Item 2, LOW: the rule "an ended row is left out" is stated in `owner.py`'s module docstring and in `leak_shapes.py`'s LIMITS for both platforms, but `read_posix_identities`, which has no second table read, keeps such a row unread. Take the review's class-level fix that changes no behaviour: scope both statements to the Windows read, and say the POSIX read keeps the row unread.

### Acceptance
Each item has a criterion whose red case is its line above: item 1 by the arm's three rows over the two broken copies, and item 2 by a grep showing each of the two statements names the Windows read.

### Gates
The spec-format check; the census selftest at the close.

### Non-goals
Any change to how either reader judges a row, the POSIX read included; any other finding; any other unit's spec, unit 21's included.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`test_an_ended_row_has_no_verdict` and its existing pure half; the review record's fixes.
