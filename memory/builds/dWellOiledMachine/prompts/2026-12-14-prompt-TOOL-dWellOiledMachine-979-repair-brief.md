**Serves:** journal TOOL-dWellOiledMachine-979
**Caused-by:** TOOL-dWellOiledMachine-7

# Brief: unit 7's pass-leg repair — three local names lead with declared verbs

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 7 was CLOSED at `d239e4229`. Its pass legs then went red on the lexicon, both the naming-predicates leg and
the wiring leg. Three local names lead with a token the declared VERBS table does not hold, and together they
lift the verb offenders to 1468 over the pin of 1465 in `.lexicon.conf`:

- `tools/runtime/act-binding.js@22611356:64`: the arrow function `real`, which wraps `fs.realpathSync`.
- `tools/runtime/act-binding.js@22611356:73`: the arrow function `deny`, which builds a deny verdict.
- `tools/runtime/act_binding.py@e731e89a:241`: the nested function `said`, inside `run_reconcile`, which builds
  the reconcile verdict and its line.

Unit 7 is a CLOSED Tier-2 unit, so the repair is this new Tier-1 unit, TOOL-dWellOiledMachine-979. It was adopted
with `--rescope --act add` after a `--fix-pass` row on unit 7 with reds 1.

### Items

1. Write a Tier-1 micro-spec for unit 979, with order 33. Rename the three local functions to names that
   `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` answers OK for, in the cell the offender row
   names (a JavaScript function or a Python function). Update every call site in the same file.
2. Make the acceptance criteria direct probes:
   - `python tools/lexicon/lexicon.py --offenders` lists no row for either file.
   - The verb offender total equals the pin of 1465.
   - `python tools/runtime/act_binding.py --fixture` still passes every plant.
   - `node --check tools/runtime/act-binding.js` exits 0.
3. Files touched lists only the two files, plus the map render `memory/map/generated/symbols.json` if a symbol
   moves.

### Acceptance

Spec 979 is written READY at Tier-1. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its siblings 977 and 978 carry.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to unit 7's CLOSED spec.
- No re-pin of `.lexicon.conf`.
- No behaviour change in either file.

### Limitations

Write only spec 979 under `memory/builds/dWellOiledMachine/spec/`. Its status reads SPECCED until the driver
dispatches it.

### Reuse

Spec 978, the same repair for unit 34, as the shape to follow.
