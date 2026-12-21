**Serves:** journal TOOL-dWellOiledMachine-79
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 79 rev-9 — closed over what its passes built, its five open items moved to unit 992

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 79's first pass (`894f2c84d`, `35022dc27`) and its fix pass (`33b221189`) built every item of spec 79 but five, and its
fix-pass loop ended CONVERGED at reds 0, so the driver's check 37 refuses a second pass. The five items rev-8 left for a
second pass, S10, S40, S47, S50 and S51, move to unit TOOL-dWellOiledMachine-992, added to the roster by the run-state
rescope row of 2026-12-16 and specced by a sibling pass. Spec 79 closes over what was built.

### Items

1. Mark S10, S40, S47, S50 and S51, and each one's acceptance criterion, `Moved to TOOL-dWellOiledMachine-992` on its Mark
   line, leaving its text in place (P19: the record of what was asked stays).
2. Set the header to CLOSED at rev-9, dated 2026-12-16, base `33b221189`, keeping `advances TOOL-dWellOiledMachine-62`.
3. Record rev-9 in §9 citing this brief, the fix pass `33b221189` and the check 37 refusal that moved the five items.
4. Every other item keeps its rev-8 Mark line unchanged.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on spec 79, and
`grep -c "Moved to TOOL-dWellOiledMachine-992"` over it counts at least five.

### Gates

The spec-token checker and hygiene check 12 over spec 79. No code is written, and no suite runs.

### Non-goals

- No edit to any other spec: a sibling pass writes spec 992.
- No change to an item's text beyond its Mark line and the header and §9.

### Limitations

Write only spec 79.

### Reuse

Spec 79 rev-8's own Mark lines as the grammar for the moved marks.
