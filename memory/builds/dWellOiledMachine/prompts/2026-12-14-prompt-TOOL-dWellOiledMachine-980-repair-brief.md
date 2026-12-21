**Serves:** journal TOOL-dWellOiledMachine-980
**Caused-by:** TOOL-dWellOiledMachine-19

# Brief: unit 19's pass-leg repair — two nested fixture helpers lead with declared verbs

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 19 was CLOSED at `7234e2ec6`. Its pass legs then went red on the lexicon, both the naming-predicates leg and
the wiring leg. Two nested functions in `tools/runtime/shape.py` lead with a token the declared VERBS table does
not hold, and together they lift the verb offenders to 1467 over the pin of 1465 in `.lexicon.conf`:

- `tools/runtime/shape.py@5afa06c5:340`: the nested function `plant`, which plants one fixture act with its named
  call and session agents.
- `tools/runtime/shape.py@5afa06c5:350`: the nested function `calls`, which reads the stub door's call log.

Unit 19 is a CLOSED Tier-2 unit, so the repair is this new Tier-1 unit, TOOL-dWellOiledMachine-980. It was adopted
with `--rescope --act add` after a `--fix-pass` row on unit 19 with reds 2.

### Items

1. Write a Tier-1 micro-spec for unit 980, with order 33. Rename the two nested functions to names that
   `python tools/lexicon/lexicon.py --suggest <name> --as py.function` answers OK for; `write_plant` and
   `read_door_calls` each answered OK at `820c3a824`. Update every call site in the same file.
2. Make the acceptance criteria direct probes:
   - `python tools/lexicon/lexicon.py --offenders` lists no row for `tools/runtime/shape.py`.
   - The verb offender total equals the pin of 1465.
   - The kit's own `python tools/runtime/shape.py --fixture` still passes every plant.
3. Files touched lists only `tools/runtime/shape.py`, plus the map render `memory/map/generated/symbols.json` if a
   symbol moves.

### Acceptance

Spec 980 is written at Tier-1 with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its sibling 979 carries.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to unit 19's CLOSED spec.
- No re-pin of `.lexicon.conf`.
- No behaviour change in the file.

### Limitations

Write only spec 980 under `memory/builds/dWellOiledMachine/spec/`. Its status reads SPECCED until the driver
dispatches it.

### Reuse

Spec 979, the same repair for unit 7, as the shape to follow.
