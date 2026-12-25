# Brief — aCountedHours: the fix passes after round 2 of the closing review

**Serves:** research TOOL-aCountedHours-38
**Caused-by:** TOOL-aCountedHours-38

## The prompt

> Build all four

— the owner, 2026-12-23. Round 2 of the closing review found no blocker and confirmed eight items on the repairs of
round 1. The owner ruled on 2026-12-22 that a repair of a just-built unit is a fix pass with a record and no spec.

## The brief

### Goal

Every item of `memory/builds/aCountedHours/reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md` is
closed. That report holds each item's place, defect, fix and test. Read each item you are given whole. Where the report
says a finder's fix cures the instance alone, build the class-level fix it gives.

### Items

1. **The fix pass of TOOL-aCountedHours-38, first.** Items H1, M1, M4, L2 and L1, in that order.
   For M1, look first whether the test of the run-state row can stand alone. If every test history of the block passes
   with it alone, the tests of the advertised tip and of the anchor's ancestry leave `resolve_landing_parent`, since one
   sign that needs no remote is better than three. Keep a second sign only for a history that needs it, and name it.
   For L2 the two closed-unit histories get the second question, and so does the history H1 adds.
2. **The fix pass of TOOL-aCountedHours-39, second.** Items M2 and M3, in every carrier and its rendered copy.
3. **The fix pass of TOOL-aCountedHours-37, third.** Item M5.

### Acceptance

- Each item's fix is in the shipped code or text, and each test the report's gate line names exists.
- Each new test was seen red on the code before the fix or on the staged break the report names.
- The commit check, the merge and check 23 apply one status rule: CLOSED, WONTDO or deferred holds nothing.
- Every verdict the shipped tests pin today stays.
- Each pass writes one deviation record per place where the code now differs from its unit's spec.

### Gates

`memory hygiene` · `unattended kit gate` · the quick checks at each pass's end. The full bar runs once, at the end.

### Non-goals

- A suite run whole. That waits for the owner's typed opt-in, so each new test is run by itself.
- Any item the review refuted.
