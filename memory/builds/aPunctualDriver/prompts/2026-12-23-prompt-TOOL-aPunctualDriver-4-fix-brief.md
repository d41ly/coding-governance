# Brief — aPunctualDriver: the one fix pass after the closing review

**Serves:** research TOOL-aPunctualDriver-4
**Caused-by:** TOOL-aPunctualDriver-1

## The prompt

> Then a spec, a builder, and one closing review through the role agents.

— the task of 2026-12-23. The review found no blocker and no high item, and confirmed eight below them. The owner ruled on
2026-12-22 that a repair of a just-built unit is a fix pass with a record and no spec.

## The brief

### Goal

Items M2, M3, M4, M5, L1 and L2 of
`memory/builds/aPunctualDriver/reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md` are closed. That report
holds each item's place, defect, fix and test. Read each of the six whole. Where the report says a finder's fix was rejected or
cures the instance alone, build the corrected fix it gives.

### Items

One pass of TOOL-aPunctualDriver-4, the unit still open, whose spec lists every file this pass writes.

1. **L2**, the one change of shipped behaviour: the count line of `print_owner_writes` says DEFERRED where it read DEFERRED specs. The
   verbs guide and its template quote the new wording, and one arm covers it.
2. **M2, M3 and M5**: arms in `tools/unattended/unattended.test.sh`. For M3 write the one helper the report describes and use it at all four
   places. Raise the floors by the assertions added.
3. **M4 and L1**: sub-cases of `reader-coverage-added` in `tools/policy/check_policy.py`.

### Acceptance

- Each of the six has the arm or sub-case its report entry names, and each was seen red on the break that entry names, by a direct check.
- `write_card_route`, `print_main_changes`, `read_added_keys`, `derive_live_readers` and `check_handoff_product` do not change, unless a new
  arm shows one of them wrong. Then the fix is made and named.
- `python tools/memory-tree/check-arms.py --check` still reads the driver at 352 refusal sites of 352 (PINNED 2026-12-23).

### Gates

`harness arms (fail branches armed or pinned)` · `lexicon naming predicates` · the quick checks after the pass, by the main session.

### Non-goals

- M1. Its files belong to two sessions that are changing them now, so it is a filed ask.
- M6. The main session moved the `closes` verb from unit 5 to unit 4.
- A suite run whole, or a copy of a suite with its opt-in guard taken out. Both wait for the owner's typed opt-in.
