**Serves:** journal TOOL-dWellOiledMachine-126
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 1 of the amendment tree's spec passes — units 122 to 126 rewrite specs 120 and 121 before either builds

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Units 96 to 126 are five rounds of promotions-audit amendments. Each round rewrites specs of the round below it
"before that unit's pass", and the tree bottoms out in code units 94 and 96. The roster's order numbers put every
amender after its target, and the dispatch admits a unit only once the units it consumes from are CLOSED. So an
amendment applied at its own build pass would always meet a frozen target (P19). The run applies the tree's spec
passes top-down first, specs ahead of builds as the owner directed, and builds bottom-up in roster order afterwards.
This is wave 1, the top of the tree: units 122, 123, 124, 125 and 126, whose targets are specs 120 and 121.
Neither target is built.

### Items

1. Read specs 122, 123, 124, 125 and 126 whole, and apply each one's edits to spec 120 and spec 121 exactly as its
   Scope and Design state them. Where two units edit the same passage, apply them in roster order (122 to 126), and
   make the later one land on the earlier one's text.
2. Give spec 120 and spec 121 one rev bump each, with one §9 line naming every unit applied to it.
3. Where an item's text no longer matches the target at HEAD, because an earlier rev of the target already moved,
   fold it by M3 and record the fold on that §9 line. Hand back only an item that cannot be applied at all.
4. Leave every status word as it is (DEFERRED). Do not edit specs 122 to 126: their own later passes observe their
   ACs and close them.

### Acceptance

- Each of units 122 to 126 has its §6 criteria that read spec 120 or 121 answer as their pass expects, when run at
  the new head. Record each reading in your return.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on specs 120 and 121.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on specs 120 and 121.

### Gates

The spec-token checker and hygiene check 12 over specs 120 and 121. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than 120 and 121.
- No CLOSED spec is touched: a CLOSED spec is frozen (P19).

### Limitations

Write only specs 120 and 121. Do not commit: the main loop commits the wave with its records.

### Reuse

The amending specs give the replacement text. Copy it rather than paraphrase it.
