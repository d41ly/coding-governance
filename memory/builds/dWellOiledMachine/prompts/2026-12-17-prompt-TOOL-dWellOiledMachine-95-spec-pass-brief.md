**Serves:** journal TOOL-dWellOiledMachine-95
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 95's spec pass — spec 90's S1 rewritten as not built here, and spec 93's remaining S5 sentence deleted, before unit 90 builds

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 95's S3 has its S1 and S2 rev bumps land as one spec pass before unit 90's code pass, and unit 90 is the next
unit in roster order. At `ba8c0ccda`, spec 90's S1 still has unit 90 widen `design_lib.read_spec_writes`
(`grep -c "NOT BUILT HERE"` over spec 90 prints 0). Spec 93's S3 revert clause is already gone, but its S5 sentence
opening "Spec 90 takes a rev bump at this unit's pass" and its Files touched entry for spec 90's file remain. This
pass makes exactly the edits unit 95's S1 and S2 state, so unit 90 builds no part of S1.

### Items

1. Spec 90: apply unit 95's S1 as written in `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-95.md`.
   That means S1's text, AC1's text, the Files touched list without `tools/memory-tree/design_lib.py` and
   `tools/memory-tree/gen_build_index.py`, and the §3, §5, §10 and hands-off sentences that name S1 as built here.
   Take a rev bump, with a §9 line naming TOOL-dWellOiledMachine-95, finding 1 of the round-3 promotions audit and
   finding 25 of the round-2 promotions audit.
2. Spec 93: apply what is left of unit 95's S2. Delete S5's sentence opening "Spec 90 takes a rev bump at this
   unit's pass", drop spec 90's file from Files touched, and make the consumes-from line to TOOL-dWellOiledMachine-90
   name S1 as handed to 93 whole. Take a rev bump, with a §9 line naming TOOL-dWellOiledMachine-95 and finding 1.
3. Leave both specs' status words as they are (DEFERRED). Leave spec 95 untouched: its own pass at order 66 runs its
   ACs and writes nothing.

### Acceptance

- `grep -c "NOT BUILT HERE" <spec 90>` prints at least 1.
- `grep -c "Spec 90 takes a rev bump at this unit's pass" <spec 93>` prints 0.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on both specs.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on both specs.

### Gates

The spec-token checker and hygiene check 12 over specs 90 and 93. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than 90 and 93.
- No change to spec 90's S2 onward beyond the sentences unit 95's S1 names.
- No change to spec 93 beyond what unit 95's S2 names.

### Limitations

Write only specs 90 and 93.

### Reuse

Unit 95's S1 and S2 give the replacement text verbatim; copy it rather than paraphrase it.
