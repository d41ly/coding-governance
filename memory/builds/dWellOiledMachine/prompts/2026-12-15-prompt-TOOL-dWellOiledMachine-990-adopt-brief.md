**Serves:** journal TOOL-dWellOiledMachine-990
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 990 — `--exhausted --by spend-cap`, adopted ahead of unit 51

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec TOOL-dWellOiledMachine-51's S5 ends a build that reaches a set `build.spend-cap` through
`unattended.sh --exhausted <slug> --by spend-cap`, and its §8 F1 names the ask that would add the `--by` form. The
ask was never filed, and the form does not exist: `tools/unattended/unattended.sh#run_exhausted` takes only a slug
and refuses with fail 37 unless `budget.py ending` reads `spent`. Unit 51's builder handed the unit back unbuilt on
2026-12-15 for this reason. The ask is now filed as TOOL-dDeclaredLoop-124. The verb's owner, TOOL-dDeclaredLoop-31,
is CLOSED, so its correction is a new unit on top (M4). This unit, TOOL-dWellOiledMachine-990, adopted as a
discovery (M10), builds the `--by spend-cap` form ahead of unit 51, as unit 984 built a loop-kit verb ahead of unit 4.

### Items

1. Write the spec for unit 990, ordered before unit 51, at the tier the kickoff engine assigns to a new argument on
   a shared kit's verb. Its status header carries `closes TOOL-dDeclaredLoop-124`.
2. `--exhausted <slug> --by spend-cap` is admitted while rework budget remains, and writes the same exhaustion
   record the bare form writes, naming `flow.on-exhausted`, its ending, and the cause `spend-cap`. Read
   `run_exhausted`, the record it writes and `budget.py ending` at HEAD, and state where the cause is carried. The
   bare form keeps its fail 37 refusal unchanged. Decide from the code what an unknown `--by` value does; if the
   code does not decide it, write a fork (M3).
3. Make the acceptance criteria direct probes on a fixture build: the `--by spend-cap` form ending a build with
   rework budget open, the bare form still refusing with fail 37, and an unknown `--by` value refused.
4. Files touched: `tools/unattended/unattended.sh`, its help page, and `memory/map/generated/symbols.json` if a
   symbol moves. Run `check-spec-tokens.py --spec` and name in §7 every leg §4 trips.

### Acceptance

Spec 990 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its sibling 984 carries.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec, and no edit to spec 51: a sibling spec pass revises it.
- No write in dDeclaredLoop's folder. TOOL-dDeclaredLoop-124 is closed by this spec's `closes` verb.
- No other verb of `unattended.sh` changes, and the bare `--exhausted` form's behaviour does not change.

### Limitations

Write only spec 990 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 984, the same adoption of a shared kit's verb ahead of the unit that reads it, as the shape to follow.
