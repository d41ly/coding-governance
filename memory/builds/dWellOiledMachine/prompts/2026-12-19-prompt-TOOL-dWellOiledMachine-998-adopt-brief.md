**Serves:** journal TOOL-dWellOiledMachine-998
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 998 — the `python reads` leg green over this build's own files

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

After unit 996 the `python reads` leg still exits 1 over this branch, and it exits 0 over main at `1cea4b4bf`, so every
red is this build's own. Two arms are red: the guard arm on the legs 'runtime selftest' and 'process-monitor census
selftest', and the parameter arm on parameters no body reads, with one kept ledger row nothing measures. The run adopts
the repair as a discovery (`doc.build-method#m10-if-the-run-is-unattended`), so the close's bar does not meet it as a red.

### Items

1. Write spec 998: order 90, beside unit 997, Tier-2, base `f65af94e3`, status SPECCED,
   `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. The parameter arm: each undeclared site `python tools/run-gates/py_reads.py` prints is cleared in the code. Read each
   site and pick by M3 between dropping the parameter and opening its name with `_`, the spelling the checker's own
   docstring exempts, where a shared call signature needs it. A site whose parameter should have been read is a defect:
   name it as one. The one kept row nothing measures is drained by its ledger's own verb. The ledger is shrink-only, so
   no row is added to it.
3. The guard arm: the two legs' guards cover their import closure, by the seam unit 996 used in the kit descriptors.
4. `derive_closure` in `tools/run-gates/py_reads.py` walks a set of names, so its closure moved with the hash seed: unit
   996's ledger records 118 modules under some seeds and 119 under others. The walk reads its names in one fixed order,
   and its selftest gains an arm that reds when two seeds disagree.
5. List in Files touched every file the repair writes, the map renders and the ledger included, and read spec 997's
   Files touched first: the two units build side by side, so name any file both would write and say which unit owns it.

### Acceptance

- Spec 998 is written with status SPECCED.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No change to what the three arms of the checker count as a finding.

### Limitations

Write only spec 998 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop
commits it with its records.

### Reuse

Spec 996 and its acceptance ledger, for the guard seam and the hash-seed reading. The `legacy_ledger` verbs of the
memory-tree kit, for the kept row.
