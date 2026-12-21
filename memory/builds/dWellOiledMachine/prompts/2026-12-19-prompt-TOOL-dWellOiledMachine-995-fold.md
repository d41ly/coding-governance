**Serves:** research TOOL-dWellOiledMachine-995
**Caused-by:** TOOL-dWellOiledMachine-995

# Brief: unit 995's first pass handed back — the kickoff manifest re-stamp its leg rows owe, folded into spec 995 rev-2

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

FOLD: unit 995's first pass (run wf_39959a6e-9f6) built the unit, then the commit was refused. S1 moves
`tools/gate-legs.json`, which the kickoff manifest watches, and Files touched omits the manifest: `MANIFEST check 5
FAILED — staged changes touch watched files: tools/gate-legs.json but the staged manifest's audit block does not
update last-audit`. This revision lists the paths so the main loop can commit the finished pass, which is saved as a
patch.

### Items

1. Extend S1, and its row in Files touched, with `memory/guides/SESSION-KICKOFF.md`, a re-stamp of its `last-audit`
   line only, as spec 996 lists it for the same edit to the manifest of legs. List the map renders the new legs and
   functions move, `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`,
   `memory/map/generated/inventories.json` and `memory/map/generated/symbols.json`, re-rendered by
   `python tools/codebase-map/gen_map.py --write`.
2. Give S1's criterion an observation of the re-stamp, by a command that prints it.
3. Take a rev bump to rev-2, dated 2026-12-19, keeping the status word INPROGRESS, with a revision-log line citing this
   fold record and the hand-back.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 995.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 995.
- Files touched lists every path item 1 names, each with the scope item that needs it.

### Gates

The spec-token checker and hygiene check 12 over spec 995. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 995.
- No change to the mechanism or to an acceptance criterion the unit already states.

### Limitations

Write only spec 995. Do not run the build-index renderer; the main loop renders it.

### Reuse

Spec 996's Files touched, which lists the same manifest re-stamp.
