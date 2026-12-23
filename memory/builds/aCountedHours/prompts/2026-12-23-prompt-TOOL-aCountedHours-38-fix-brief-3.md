# Brief — aCountedHours: the last fix pass of unit 38, after round 3 of the closing review

**Serves:** research TOOL-aCountedHours-38
**Caused-by:** TOOL-aCountedHours-38

## The prompt

> Build all four

— the owner, 2026-12-23. Round 3 of the closing review found no blocker and confirmed two items in check 23. The owner
ruled on 2026-12-22 that a repair of a just-built unit is a fix pass with a record and no spec.

## The brief

### Goal

Check 23 reads what the commit check read, at the state the commit check read it. Items H1 and M1 of
`memory/builds/aCountedHours/reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md` are closed. Read
both whole, and rows 1, 2, 3 and 4 of its appendix.

### Items

1. **H1, by its root cause.** Three rounds each found one more history where the two checks read different states. So
   take one commit to read from, and read both the spec statuses and the run-state file there. It is the pass commit
   itself where the pass was committed on the run's own line, which is where `resolve_landing_parent` leaves `_lp` at
   the pass commit's parent. It is P for a pass merged from its own tree. The history and the side-by-side comparison
   stay at P. A failed read still holds every path. The header's limit line then names what is left: a status or a row
   that was on disk and not staged. Row 2 of the appendix judged this shape sound.
2. **M1, step 1 only.** `read_unit_statuses` prints a unit once, from the first spec by path, with an empty status where
   that spec has none. Step 2, the window-release lookup, is not built: no build holds two specs of one unit, and the
   effect needs a bypassed commit check. Name that limit in the header.
3. **Row 3 of the appendix.** Three arms of `tools/unattended/check-unattended.test.sh` call `build_commit` with the
   library alone, which declares no launcher, so they cannot pass. Source the driver there, as the selector arm of that
   suite does.

### Acceptance

- **The two checks agree over a table, asked once as a probe and not shipped.** Five states of the sibling: CLOSED,
  WONTDO, DEFERRED with its defer row, DEFERRED with no row, a defer row with the spec still INPROGRESS. Three moments: committed
  before the pass, staged into the pass commit, committed after it. For each of the 15 histories the exit code of
  `--check-commit` and the answer of check 23 are read, and the return lists all 15 rows with both answers. An
  admitted write that check 23 counts, or a refused one that it reports free, is a fault to fix in this pass.
- The report's arm for H1 ships, on the branch and on the prepared merge, and was seen red on the code before the fix.
  So does one arm for M1: a READY first spec, and a CLOSED second spec of the same unit.
- Each of the three arms of item 3 was seen red before its change and green after.
- Every verdict the shipped tests pin today stays.
- One deviation record per place where the code now differs from the unit's spec.

### Gates

`memory hygiene` · `unattended kit gate` · the quick checks at the pass's end. The full bar runs once, after it.

### Non-goals

- A suite run whole. That waits for the owner's typed opt-in, so each new test is run by itself.
- A gate that refuses two specs of one unit.
