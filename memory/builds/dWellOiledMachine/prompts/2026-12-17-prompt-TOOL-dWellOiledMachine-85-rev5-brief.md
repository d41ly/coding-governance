**Serves:** journal TOOL-dWellOiledMachine-85
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 85 rev-5 — S4 dropped because spec 33 is frozen, and the spec closed over S1 to S3

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 85's pass (`839929f91`) built S1 to S3 and handed S4 back: S4 asks for an edit to spec 33, which reads CLOSED rev-10,
and a CLOSED spec is frozen (P19). AC4, `grep -c "migrates these names"` over spec 33, cannot pass for that reason.
The read-time fallback S1 builds and unit 992's upgrade step `tools/govkit/steps/node_salt.py` already carry the
migration that S4 wanted spec 33 to name. This revision drops S4 and AC4 and closes spec 85 over what was built.

### Items

1. Mark S4 and AC4 dropped (P19: spec 33 is CLOSED rev-10), leaving their text in place, and name in S4's Mark line where
   the migration now lives: S1's fallback in `tools/runtime/commit_keys.py` and unit 992's upgrade step.
2. Mark S1, S2 and S3 built in `839929f91`.
3. Set the header to CLOSED at rev-5, dated 2026-12-17, base `839929f91`, keeping `advances TOOL-dWellOiledMachine-62`.
4. Record rev-5 in §9 citing this brief and the pass's hand-back.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on spec 85.

### Gates

The spec-token checker and hygiene check 12 over spec 85. No code is written, and no suite runs.

### Non-goals

- No edit to spec 33 or any other spec.
- No change to S1 to S3 beyond their Mark lines.

### Limitations

Write only spec 85.

### Reuse

Spec 79 rev-9's moved-item Mark lines as the grammar for a dropped item.
