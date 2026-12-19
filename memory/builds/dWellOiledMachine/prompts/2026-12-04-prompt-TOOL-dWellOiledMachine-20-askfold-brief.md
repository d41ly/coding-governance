**Serves:** journal TOOL-dWellOiledMachine-20
**Caused-by:** PLAY-dClosedLoop-1

# Brief: dWellOiledMachine's waits on other builds folded into its own units, batch b

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who chose the scope "All 11 builds".

## The brief

### Goal

Revise each spec listed under Items in place, one rev bump and one revision-log line each, on this branch at HEAD `418a4dfed`. When you are done, no unit of the batch waits on another build delivering something. Each listed row of the ask table is either re-cited to what serves it, or folded so that a unit of dWellOiledMachine builds the deliverable itself. The table is `memory/builds/dWellOiledMachine/build/2026-12-04-build-TOOL-dWellOiledMachine-1-askfold.md`; the rules its Fold column applies are in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`.

### Items

The spec your handoff names leads this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Read each listed row, then re-read both sides at HEAD before you edit: the spec's sentence, and the code or spec the row names. The readers ran no skeptic, so you are the check.
2. **LANDED rows (re-cites).** Re-cite the fork or precondition to the `path#symbol` the row's At HEAD cell names. Drop the wait. Write the fork's resolution so the landed code serves it.
3. **ANCESTOR and SHARED-WOM rows (re-cites).** Re-cite to the ancestor unit that builds the deliverable in this fold, as the row's Change cell names it. Drop the ask.
4. **OWN rows, at the home unit.** Add a scope item at the next free S-number that builds the deliverable, extending the seam the row names. Add an acceptance criterion taken from the ask's accept line, or written in its form where the spec quotes none. Add the code file to Files touched and the leg it trips to the Gates line, and add one row to the spec's names table for each new name. Rewrite the fork's resolution: the ask is withdrawn and this unit builds the deliverable. Where the row names a filed ask row, say that the build run closes that row when this unit lands.
5. **OWN rows, at a reader that is not the home.** Drop the wait. Write an Edges line that consumes the deliverable from the home unit. If the reader's order is earlier than the home's, name the order inversion in your return, and do not edit either order.
6. Re-open no fork the owner resolved, beyond withdrawing its ask. Decide nothing silently: a row the code does not bear out today is left as it is, and returned under `refused` with the line that refutes it. A home that would need a new unit is returned, never written.
7. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical: the coverage join matches them literally.
8. Cite code as `path#symbol`, never `path:line`, and cite a spec by its id and S-item.
9. Each status header keeps its status and every other cell: bump only `rev-<n>`, once per spec. Add one line at the end of the revision log, in the log's existing form: `- rev-<n> · 2026-12-04 · <headings touched> · <what moved>, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-20-askfold-brief and the record 2026-12-04-build-TOOL-dWellOiledMachine-1-askfold, rows <numbers>.`
10. The batch: 15 specs (DERIVED from the table), each `memory/builds/dWellOiledMachine/spec/*-spec-TOOL-dWellOiledMachine-<n>.md`, with the table's row numbers:

- spec 20: re-cites: rows 15
- spec 23: re-cites: rows 17
- spec 26: builds as home: rows 20; re-cites: rows 19
- spec 27: re-cites: rows 21, 22
- spec 30: consumes as a reader: rows 23
- spec 32: builds as home: rows 24
- spec 39: builds as home: rows 26; re-cites: rows 25
- spec 41: re-cites: rows 27
- spec 43: builds as home: rows 29; consumes as a reader: rows 28
- spec 49: builds as home: rows 30
- spec 51: builds as home: rows 31
- spec 52: builds as home: rows 33; re-cites: rows 32
- spec 58: re-cites: rows 34
- spec 59: SHARED-WOM item below
- spec 61: re-cites: rows 35
- **SHARED-WOM, spec 59.** S1's cadence row grader admits the period `every-session` (TOOL-dWellOiledMachine-13's new kind) and an optional `period-key` row field, as a new scope item with its own criterion. It serves ask TOOL-dTendedCadence-29 and DEPL-dShippedRelease-7; name both readers in its Edges.
- Left untouched in this pass (rows SOFT, CHAIN-BUILT, OPEN-FORK or HELD): the remaining rows of specs 23, 24.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming a spec of this batch.
- `grep -nE "waits on|until (it|that ask|the ask) lands|build-run precondition" <spec>` prints no line that names a folded row's deliverable.
- Every row number listed above is named in your return as folded, re-cited or refused.
- Each revised spec carries its next rev and one new revision-log line naming this brief by its file stem. A spec that ends over 49152 bytes (PINNED, the spec size ceiling the checker's size join prints) is named in your return with its size, and is not trimmed.
- `git diff --stat -- memory/builds/dWellOiledMachine/spec/` names only spec files of this batch and of its sibling batch.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No file outside the batch's spec files. No commit, no stage, no index render, no record, and no row in any `BACKLOG.md`: the main loop writes those, so any ask row to close is named in your return. Scratch files go under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/askfold-dWellOiledMachine-b/` and nowhere else, and nothing outside that folder is deleted.
- No spec of another build or another batch, and no CLOSED or WONTDO spec. An ancestor's spec that looks wrong is a line in your return, not an edit.
- No acceptance criterion dropped, and no change to what a unit builds beyond what a row's fold states.
