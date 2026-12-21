**Serves:** journal TOOL-dWellOiledMachine-995
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 995 — every tracked fixture suite under tools/ runs in some gate leg

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The closing diff review's round 1 (`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md`) exited CONVERGED with blockers 0, highs 3 and minors 4, disposition promote, to units (run-state review row 2026-12-19). BUILD-METHOD M4's diff-exit rule promotes every confirmed finding: one unit per HIGH, and the MEDIUMs and LOWs batched into one. This unit carries item H2 (finding id 4).

### Items

1. Write spec 995: ordered after unit 994, Tier-2, base `710b9f0c0`, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. Its one mechanism, at the class the skeptic named: every tracked `tools/**/*_fixture.py` is run by some leg, and run-gates' leg-population check asserts it, so a fixture no leg names is red. That covers the six runtime fixtures (`graph_fixture.py`, `lifecycle_fixture.py`, `limits_fixture.py`, `owner_fixture.py`, `progress_fixture.py`, `waits_fixture.py`) and `tools/memory-tree/door_fixture.py`. Choose by M3 between a bare `--fixture` argv the `runtime selftest --modules` population picks up (`tools/runtime/selftest.py` `FIXTURE_FLAG_RE`) and a `[[gate_leg]]` row per fixture, and state why. Read `tools/gate-legs.json`, the kit.toml leg rows and run-gates' population check at HEAD.
3. Acceptance criteria with commands: each fixture named by a leg, and the population assertion observed RED on a staged break (one fixture's flag or leg removed), GREEN restored, declared on a `New arm:` line. Disposition `class:vacuous-selector-empty-population`.

### Acceptance

- Spec 995 is written with status SPECCED.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No finding outside the ones this brief names.

### Limitations

Write only spec 995 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop commits it with its records.

### Reuse

Specs 991, 992 and 993, each a unit added to this build during its run, show the header shape to follow. The review item's Fix and Left-shift paragraphs name the seam; read each cited file at HEAD before designing.
