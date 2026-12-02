# Revision — aHoistedArms: TOOL-aHoistedArms-1 rev-7, the new leg named on §7's leg line

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> spec-tokens: memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md [guards] `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted) <- tools/unattended/check-driver-populations.sh`

The `spec tokens (the pass's own spec)` pass leg, run by the main loop after TOOL-aHoistedArms-1's pass commit `c230dde7f`. Rev-1's §7 named the leg; a later revision dropped it.

## The brief

### Goal
TOOL-aHoistedArms-1 rev-7 clears the spec-token guards join: its §7 leg line names `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, the leg this unit declares in `tools/gate-legs.json`, whose guard the Files touched list in section four trips.

### Items
1. Add the leg name, in backticks, to §7's leg line beside the others, as rev-1 had it. Change nothing else in the design, criteria or figures.
2. The status line keeps CLOSED and its date; bump only its rev to rev-7, and add a §9 line naming this record and saying the line was restored, no design change.
3. Before returning, stage the spec and clear `python tools/check-spec-tokens.py --spec` over it and `python tools/playbook/writing_practice.py check pinned-facts`. Do not commit.

### Acceptance
`python tools/check-spec-tokens.py --spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md` exits 0 with no guards hit, and pinned-facts prints no red line for the spec.

### Gates
The spec-token check and the pinned-facts arm, run directly.

### Non-goals
- Any design change to TOOL-aHoistedArms-1.
- Any edit to another spec.
