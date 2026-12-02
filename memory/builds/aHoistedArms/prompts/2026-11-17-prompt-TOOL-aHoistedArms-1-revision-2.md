# Revision — aHoistedArms: TOOL-aHoistedArms-1 rev-3, five figures pinned

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> pinned-facts: RED · 6 red

The `writing practice (records and units)` pass leg, run by the main loop after TOOL-aHoistedArms-2's pass commit `24389a38e`. Five of its six reds are in TOOL-aHoistedArms-1's spec; the sixth was in the brief and the main loop pinned it.

## The brief

### Goal
TOOL-aHoistedArms-1 rev-3 reads green on the pinned-facts arm of the `writing practice (records and units)` leg: it reds rev-2 on five unpinned figures, `10 s`, `20 lines`, `40 rows`, `41 rows` and `42 rows`, each needing an id, a path:line, PINNED or DERIVED on its own line.

### Items
1. Pin each of the five figures on the line that carries it, by the form that is true of it: the parity table row counts were measured at named revisions, so PINNED with the date or the revision; `20 lines` is a fixture size the builder confirms, so DERIVED or PINNED as the spec's own text says; `10 s` is already called PINNED on a later line, so the figure's own line carries the word too. Rewrap a line where needed so the figure and its pin share one line.
2. Bump the status line to rev-3 and add a §9 line naming this record. Change no figure, criterion or design, and touch no other spec.
3. Before returning, stage the spec and clear `python tools/check-spec-tokens.py --spec` over it and `python tools/memory-tree/writing_practice.py --only pinned-facts` where that entry point exists; otherwise name the command the leg's argv in `tools/gate-legs.json` runs and run that one over the tree. Do not commit.

### Acceptance
The pinned-facts arm prints no red line for `memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md`, and the spec-token check exits 0 over it.

### Gates
The `writing practice (records and units)` leg's pinned-facts arm and the spec-token check, run directly.

### Non-goals
- Any design change to TOOL-aHoistedArms-1.
- Any edit to TOOL-aHoistedArms-2 or -3.
