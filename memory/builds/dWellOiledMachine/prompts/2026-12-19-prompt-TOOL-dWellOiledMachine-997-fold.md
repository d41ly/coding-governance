**Serves:** research TOOL-dWellOiledMachine-997
**Caused-by:** TOOL-dWellOiledMachine-997

# Brief: spec 997 lists no map dossier for its new gotcha class, folded into rev-2 ahead of its pass

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

FOLD: spec 997 files the class `retired-name-reintroduced-by-a-fix-pass` under `memory/gotchas/`, and the codebase-map
coverage check refuses a commit whose gotcha class no map dossier claims. Unit 994's first pass was refused for this
gap on 2026-12-19, and spec 997's Files touched has the same one. This revision closes it before unit 997 is
dispatched.

### Items

1. Extend S10, and its row in Files touched, with the claim: `gotcha-classes` in the map dossier that owns
   `tools/unattended/adopt-unattended.test.sh` names `retired-name-reintroduced-by-a-fix-pass.md`. Read the dossiers
   under `memory/map/features/` and name the one that claims that surface. List the map renders that follow from the
   claim and from the unit's new functions, `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`,
   `memory/map/generated/inventories.json` and `memory/map/generated/symbols.json`, re-rendered by
   `python tools/codebase-map/gen_map.py --write`.
2. Give S10's criterion an observation of the claim, by a command that prints it.
3. Check each other new file or name spec 997 adds against the same coverage check's key kinds, and list any other
   dossier it owes.
4. Take a rev bump to rev-2, dated 2026-12-19, keeping the status word SPECCED, with a revision-log line citing this
   fold record.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 997.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 997.
- Files touched lists every path item 1 names, each with the scope item that needs it.

### Gates

The spec-token checker and hygiene check 12 over spec 997. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 997.
- No change to the mechanism or to an acceptance criterion the unit already states.

### Limitations

Write only spec 997. Do not run the build-index renderer; the main loop renders it.

### Reuse

Spec 995's S5 row, which lists the two map dossiers its new keys are claimed in.
