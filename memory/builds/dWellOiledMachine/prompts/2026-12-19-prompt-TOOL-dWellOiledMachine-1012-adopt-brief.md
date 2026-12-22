**Serves:** journal TOOL-dWellOiledMachine-1012
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1012 — the two readers of the lease fields: `beat.py members`, and the live `offer` in discovery

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 1007 builds `unattended.sh --lease fields <key>...`, which prints a lease's node keys and its `offer` by name. Two
approved readers wait on it and no unit holds them: `python beat.py members`, spec 52's S5 and AC5, and the `offer` of a
live row in `tools/runtime/discover.py`, spec 54's S1. Both modules say at HEAD that the read is missing.
The run adopts them as one discovery (`doc.build-method#m10-if-the-run-is-unattended`), so the act lands with its callers.

### Items

1. Write spec 1012: the order the roster names, Tier-2, base `0fa8c8abffedf9fbe8ac6a5a88c5bcc81630cbc6`, status SPECCED,
   `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. Extend the two modules in place: no second lease reader, and no new file where one of them can hold the code.
3. What is known, to check and not to trust:
- Read both items whole in the CLOSED specs 52 and 54 at HEAD, and unit 1007's section 4 for what the act prints, since
   this unit builds after it and reads its output alone, never a lease commit.
- `NO_OFFER` in `tools/runtime/discover.py` and its comment stop standing in for a live row. Say what a row with no lease
   prints, and which reader of a discovery row then moves.
- A node whose beat went stale is no member, and a refused or unanswered act prints that and never an empty fleet.
4. List in Files touched every file the repair writes, the rendered leg table, the kickoff manifest's re-stamp, kit
   READMEs and any map render included. Units 1000 to 1008 build first and write some of the same files.

### Acceptance

- Spec 1012 is written with status SPECCED, and names for each reader above what it reads and the fix.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no slow suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No change to what a leg counts as a finding, unless the spec shows the leg itself is wrong.

### Limitations

Write only spec 1012 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Other spec writers work beside you on
the sibling units, so touch no file of theirs, and where a finding belongs to a sibling, say so. Do not commit: the
main loop commits it with its records.

### Reuse

`run_git`, the bounded reads and the fixture cases both modules already hold, and unit 1007's `lease-fields` case.
