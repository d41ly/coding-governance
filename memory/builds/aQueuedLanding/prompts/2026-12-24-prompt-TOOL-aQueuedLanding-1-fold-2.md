# Fold — aQueuedLanding: the second fix pass's departures, folded into the specs of units 1 and 2

**Serves:** research TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2
**Caused-by:** TOOL-aQueuedLanding-1

## The prompt

> Land both

— the owner, 2026-12-24, asked whether to land this build and aProvenMerge. The closing review's round 2 held the landing
until its items were fixed; the six records below are what those fixes changed.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into the spec named above it: `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-1-deviation-25.md`, `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-1-deviation-26.md`, `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-1-deviation-27.md`, `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-2-deviation-22.md`, `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-2-deviation-23.md`, `memory/builds/aQueuedLanding/build/2026-12-24-build-TOOL-aQueuedLanding-2-deviation-24.md`.

### Items
1. Into `memory/builds/aQueuedLanding/spec/2026-12-23-spec-TOOL-aQueuedLanding-1.md`, each at the section its **Departs from** line names:
   - record 25 — a failed read counts the last holder only until that holder's own expiry
   - record 26 — a read that fails after a lost write is one more poll where a holder was seen
   - record 27 — the second fix pass adds five arms, one bug class and the generated files they move
2. Into `memory/builds/aQueuedLanding/spec/2026-12-23-spec-TOOL-aQueuedLanding-2.md`, each at the section its **Departs from** line names:
   - record 22 — a whole bar at HEAD that was not green owes the whole bar
   - record 23 — a refused replay names the filed row to edit
   - record 24 — the two plants print 25 and 24 cases
3. Where the spec states the replaced behaviour in a second place, S6 and S3 of the scope and the acceptance criteria
   included, that place changes too. Check each sentence against the code: `run_ticket_take` and
   `write_landing_ticket` in `tools/push-main.sh`; `check_bar_judged` and `write_owed_ask` in
   `tools/memory-tree/build_records.py`; `write_new_ask` in `tools/memory-tree/gov_record.py`.

### Acceptance
- `python tools/memory-tree/build_records.py fold` over each unit's records exits 3, already folded.
- Each of the two specs gains one revision, dated 2026-12-24, and its Revision log line names the records it folded.
- Neither spec states a behaviour that a later record of its unit replaced.

### Gates
None in this pass. The main loop runs the memory checks after the commit.

### Non-goals
- Change no product code, no design of a unit, and no other spec.
- Commit nothing: the main loop commits.

### Limitations
- The two units are CLOSED and stay CLOSED. The fold records what their passes already built.
- A figure with a unit is pinned on its line: an id, a `path@blob:line`, PINNED with its date, or DERIVED.

### Reuse
- The **After** line of each record holds the sentence to state.
