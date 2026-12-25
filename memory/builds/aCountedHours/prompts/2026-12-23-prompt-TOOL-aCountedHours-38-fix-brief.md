# Brief — aCountedHours: the fix passes after the closing review of units 36 to 39

**Serves:** research TOOL-aCountedHours-38
**Caused-by:** TOOL-aCountedHours-36

## The prompt

> Build all four

— the owner, 2026-12-23. The closing review blocked on one item and confirmed eleven more. The owner ruled on 2026-12-22
that a repair of a just-built unit is a fix pass with a record and no spec.

## The brief

### Goal

Every item of `memory/builds/aCountedHours/reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1.md` is
closed. That report holds each item's place, defect, fix and test. Read each item you are given whole. Where the report
says a finder's fix was rejected or cures the instance alone, build the corrected fix it gives.

### Items

1. **The fix pass of TOOL-aCountedHours-38, first.** Items B1, then M2, H3, H1, M3 and M6, in that order.
   B1, M2 and H3 change one function, `scan_held_writes`, and the later ones depend on what B1 makes the landing be.
2. **The fix pass of TOOL-aCountedHours-37, second.** Items M1, M4 and M5.
   For M1 build the smallest check that keeps a copy whose owner this shell cannot see: an owner line in the copy's git
   directory, compared before the process id is asked. A copy with no owner line, or with another owner, stays and is
   named.
3. **The fix pass of TOOL-aCountedHours-39, third.** Items H2, H4 and M7.
   For H2 take the class-level test: the arm compares the names of the calling functions with a list.

### Acceptance

- Each item's fix is in the shipped code, and each test the report's gate line names exists.
- Each new test was seen red on the code before the fix or on a staged break, by a direct check of that one test.
- B1: one history gives one answer on the run's branch and on its prepared merge, in the three cases the report lists.
- Every verdict the shipped tests pin today stays, the arms the report calls wrong or vacuous aside.
- Each pass writes one deviation record per place where the code now differs from its unit's spec.

### Gates

`memory hygiene` · `unattended kit gate` · the quick checks at each pass's end. The full bar runs once, at the end.

### Non-goals

- A suite run whole. That waits for the owner's typed opt-in, so each new test is run by itself.
- TOOL-aCountedHours-40, the fork count of the quick checks.
- Any item the review refuted.
