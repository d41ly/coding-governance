**Serves:** journal TOOL-dTendedCadence-1
**Caused-by:** PLAY-dClosedLoop-1

# Brief: dTendedCadence's waits on other builds folded into its own units

## The prompt

> Can we amend the build specs that will stall to build all the asks in their own units?

— the owner, 2026-12-04, who chose the scope "All 11 builds".

## The brief

### Goal

Revise each spec listed under Items in place, one rev bump and one revision-log line each, on this branch at HEAD `418a4dfed`. When you are done, no unit of the batch waits on another build delivering something. Each listed row of the ask table is either re-cited to what serves it, or folded so that a unit of dTendedCadence builds the deliverable itself. The table is `memory/builds/dTendedCadence/build/2026-12-04-build-TOOL-dTendedCadence-1-askfold.md`; the rules its Fold column applies are in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`.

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
9. Each status header keeps its status and every other cell: bump only `rev-<n>`, once per spec. Add one line at the end of the revision log, in the log's existing form: `- rev-<n> · 2026-12-04 · <headings touched> · <what moved>, by the brief 2026-12-04-prompt-TOOL-dTendedCadence-1-askfold-brief and the record 2026-12-04-build-TOOL-dTendedCadence-1-askfold, rows <numbers>.`
10. The batch: 13 specs (DERIVED from the table), each `memory/builds/dTendedCadence/spec/*-spec-TOOL-dTendedCadence-<n>.md`, with the table's row numbers:

- spec 1: builds as home: rows 1, 2, 3
- spec 2: builds as home: rows 5; re-cites: rows 4
- spec 4: re-cites: rows 7
- spec 5: re-cites: rows 8
- spec 6: re-cites: rows 9
- spec 8: builds as home: rows 10
- spec 9: builds as home: rows 11
- spec 10: re-cites: rows 12, 13
- spec 11: re-cites: rows 14
- spec 14: builds as home: rows 15
- spec 15: builds as home: rows 17; re-cites: rows 18
- spec 16: builds as home: rows 19, 20
- spec 43: re-cites: rows 22
- **TOOL-dTendedCadence-1** builds `GOV_CADENCE` and `GOV_CADENCE_KEY` (ask TOOL-dTendedCadence-27). **TOOL-dTendedCadence-2** builds the host row's `fragment` readiness and `cadence.py tick --host` (ask TOOL-dTendedCadence-30). dCalibratedLens, a descendant, re-cites to both, so name it in each unit's Edges.
- **Spec 2's period-key row** re-cites to TOOL-dWellOiledMachine-13 and -59, which build the kind `every-session` and the `period-key` field once for this build and dShippedRelease.
- **Spec 18** (row HELD-E5) waits for the owner's ruling on E5. Leave it untouched.
- Left untouched in this pass (rows SOFT, CHAIN-BUILT, OPEN-FORK or HELD): the remaining rows of specs 3, 15, 18, 74.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming a spec of this batch.
- `grep -nE "waits on|until (it|that ask|the ask) lands|build-run precondition" <spec>` prints no line that names a folded row's deliverable.
- Every row number listed above is named in your return as folded, re-cited or refused.
- Each revised spec carries its next rev and one new revision-log line naming this brief by its file stem. A spec that ends over 49152 bytes (PINNED, the spec size ceiling the checker's size join prints) is named in your return with its size, and is not trimmed.
- `git diff --stat -- memory/builds/dTendedCadence/spec/` names only spec files of this batch and of its sibling batch.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No file outside the batch's spec files. No commit, no stage, no index render, no record, and no row in any `BACKLOG.md`: the main loop writes those, so any ask row to close is named in your return. Scratch files go under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/askfold-dTendedCadence/` and nowhere else, and nothing outside that folder is deleted.
- No spec of another build or another batch, and no CLOSED or WONTDO spec. An ancestor's spec that looks wrong is a line in your return, not an edit.
- No acceptance criterion dropped, and no change to what a unit builds beyond what a row's fold states.
