**Serves:** journal TOOL-dWellOiledMachine-107
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 4c of the amendment tree's spec passes — units 105, 106, 107 and 108 rewrite specs 97 before any of them builds

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Units 96 to 126 are five rounds of promotions-audit amendments. Each round rewrites specs of the round below it
"before that unit's pass", and the tree bottoms out in code units 94 and 96. The run applies the tree's spec passes
top-down first, specs ahead of builds as the owner directed, and builds bottom-up in roster order afterwards (the
records commit f219dc3bc decided both). This is wave 4c: units 105, 106, 107 and 108, whose targets are specs 97.
Waves 1 to 4a have landed, so read every amending spec at its current rev. Apply only the edits these units make to spec 97: unit 108's edits to spec 96 belong to wave 4b, which a sibling spec writer runs in parallel, so edit no spec but 97. Spec 97 is not built; unit 97's own edits of CLOSED specs 91 and 93 are wave 5's.

### Items

1. Read specs 105, 106, 107 and 108 whole, at their current revs (an earlier wave may have amended them), and apply each one's
   edits to specs 97 exactly as its Scope and Design state them. Where two units edit the same passage, apply
   them in roster order, and make the later one land on the earlier one's text.
2. Give each target spec one rev bump, with one §9 line naming every unit applied to it.
3. Where an item's text no longer matches the target at HEAD, because an earlier rev of the target already moved,
   fold it by M3 and record the fold on that §9 line. Hand back only an item that cannot be applied at all.
4. No target in this wave is CLOSED, so no amending spec is edited. The ordering predicate lives in spec 98 (wave 4a, records 8a4af00c1): every loader you write into the target reads it from spec 98's path, never spec 95's.
5. Leave every status word as it is. Do not edit an amending spec except as item 4 allows: its own later pass
   observes its ACs and closes it.

### Acceptance

- Each amending unit's §6 criteria that read a target answer as its pass expects at the new head. Record each
  reading in your return, and name the criteria left to the unit's own pass.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to any spec outside the targets and what item 4 allows.
- No CLOSED spec is touched: a CLOSED spec is frozen (P19).

### Limitations

Write only the specs this brief names. Do not commit: the main loop commits the wave with its records.

### Reuse

The amending specs give the replacement text. Copy it rather than paraphrase it.
