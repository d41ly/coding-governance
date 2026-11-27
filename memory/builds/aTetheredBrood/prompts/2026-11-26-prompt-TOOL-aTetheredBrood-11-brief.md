# Brief — TOOL-aTetheredBrood-11, -12 and -13: the closing review's round-2 findings, promoted

**Serves:** research TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-12 TOOL-aTetheredBrood-13
**Caused-by:** TOOL-aTetheredBrood-11

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage these units serve:

> - D3 The review of kill and refusal code has converged, with no open high or medium finding.

## The brief

### Goal
Close every finding of the closing review's round 2, `reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md`, as its items state them, with the skeptic's corrected fix for M1 (id 1, the finder's judged UNSOUND), and each item's left-shift gate where it names one a row can carry.

### Items
The round exited NON-CONVERGENT with disposition promote: one unit per HIGH, the MEDIUMs and LOWs batched into one. TOOL-aTetheredBrood-11 carries item 1, TOOL-aTetheredBrood-12 item 2, TOOL-aTetheredBrood-13 items 3 to 7. All three write `tools/hooks/leak-rows.js` or `tools/hooks/scratch-guard.test.sh`, so they run in that order.

1. H1 (ids 3, 5): a substitution opened inside a heredoc body stays inside that body; a flat-count row and a 30-heredoc cost row under 1 s, each red against unit 10's `scanCode`; a cost and depth row for every recursive walk of `leak-rows.js` (PINNED).
2. H2 (id 6): the comment rows in a form the walk would otherwise report, and a `steps` twin removing the comment branch.
3. M1 (id 1): a here-string and an arithmetic `<<` open no heredoc span, per the skeptic's corrected fix, with miss rows for each non-heredoc `<<` and the R2 row for `grep a <<< hello` then a following `tail`.
4. M2 (id 4): `scanHeredocBodies` returns the opener index it holds, and the walk tests that index; a miss row with a quoted `<<` after the real opener.
5. M3 (id 7) and M4 (id 8): every disjunct and guard of the walk has a hit row only it decides and a removal twin.
6. L1 (id 9): the AC6 here-string row, and one verdict line per command of the cross comparing `buildCommandView` with the base algorithm's view.
7. L2 (id 11): the hook's state-table header and the kit README's step 2 describe the aged `off` heartbeat.

### Acceptance
Each finding has a criterion whose red case is the defect the review describes, and its red case is seen red against the code before the fix. The promotion rule re-reviews none of them; the full bar and the seen-red observations at the close are their check.

### Gates
The spec-format check over the three specs; the scratch-guard self-test and the census selftest at the close.

### Non-goals
Any change beyond what each finding needs; any finding another of the three units carries; any other unit's spec; any edit of a file this build may not touch. The diff to `tools/hooks/scratch-guard.js` stays to what the spec needs: another branch rewrites that file.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries the word PINNED on its line.

### Reuse
The review record's fixes, unit 10's walk in `leak-rows.js` and its table in `scratch-guard.test.sh`.
