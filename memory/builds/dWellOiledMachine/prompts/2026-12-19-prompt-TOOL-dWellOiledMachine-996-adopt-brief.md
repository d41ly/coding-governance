**Serves:** journal TOOL-dWellOiledMachine-996
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 996 — four new suite legs guard their whole import closure

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The closing diff review's round 1 (`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md`) exited CONVERGED with blockers 0, highs 3 and minors 4, disposition promote, to units (run-state review row 2026-12-19). BUILD-METHOD M4's diff-exit rule promotes every confirmed finding: one unit per HIGH, and the MEDIUMs and LOWs batched into one. This unit carries item H3 (finding id 5).

### Items

1. Write spec 996: ordered after unit 995, Tier-2, base `710b9f0c0`, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. Its one mechanism: the guards of the legs 'runtime bindings fixtures', 'runtime session-binding fixtures', 'runtime workspace fixtures' and 'commit-keys selftest' in `tools/gate-legs.json` each cover the suite's import closure, either the directory guard `{prefix}/runtime/` that 'runtime selftest' uses or the list `python tools/run-gates/py_reads.py --guards "<leg>"` prints; pick by M3 and state why. Read the four rows and `tools/run-gates/py_reads.py` at HEAD.
3. Acceptance criteria with commands: the 'python reads' leg's guard arm prints the four guard gaps RED before the change and none after. §8 answers why that leg's red did not stop these units landing (the passes run no bar, and the bar runs once at the close), so the close's bar is the observation. Disposition `gate:python reads (a name never bound, an import outside its guard)`.

### Acceptance

- Spec 996 is written with status SPECCED.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No finding outside the ones this brief names.

### Limitations

Write only spec 996 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop commits it with its records.

### Reuse

Specs 991, 992 and 993, each a unit added to this build during its run, show the header shape to follow. The review item's Fix and Left-shift paragraphs name the seam; read each cited file at HEAD before designing.
