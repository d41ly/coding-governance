# Fold — aNumberedPlace: the twelve departures of its unit, folded into the spec

**Serves:** research TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

## The prompt

> Build it now

— the owner, 2026-12-25, on the waiting order. The spec states what was built, so its twelve departures are folded into it.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into `memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md`.

### Items
1. Each record at the section its **Departs from** line names:
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-1.md` — a refused removal of a dead place does not count against the landing's own place
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-2.md` — row 99 is staged by a TERM trap that removes the place, since no exit trap runs on that TERM
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-3.md` — a landing that ends its wait without the ticket removes its place too
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-4.md` — the blocker is recorded before the second read of a listing
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-5.md` — a place that cannot be fetched holds the turn open for three sleeping polls
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-6.md` — AC12 is observed by three commands, each failing on the page before the unit
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-7.md` — nine more rows, 103 to 111, and two longer ones
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-8.md` — a place that cannot be read and is numbered behind the own live place holds nothing back
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-9.md` — exit 6 for a place that cannot be read has a hint of its own
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-10.md` — five more rows, 112 to 116, and one row that asserts another hint
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-11.md` — row 116 is removed, and no arm compares the operator page with the lander
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-12.md` — the hint of exit 6 for a place that did not come names that place
2. The sentences of section 4 and section 5 that the three reviews found false: detail 3 on a place left behind, step 4 and
   step 6 of the take, and the claim that a refused write is the only way to lose a place.
3. Where two records speak of one behaviour, the later number is what was built, and the spec states that alone. Row 116
   does not exist, and the rows of this unit are 92 to 115.

### Acceptance
- `python tools/memory-tree/build_records.py fold` over the records exits 3, already folded.
- Each sentence on the take equals the code of `run_ticket_take` and `read_landing_places` at a2b21b6dad.
- Section 6 carries each behaviour that a record added, and section 7 names every arm and the floor's rise.
- The revision log holds one rev-2 row, dated 2026-12-25, that names the twelve records.

### Gates
`memory hygiene` · `spec tokens (a spec's own names resolve)`

### Non-goals
No change to the goal, the non-goals or the design the owner approved, and none to any other file. No commit.

### Limitations
The status stays as it is: the main loop closes the unit.
