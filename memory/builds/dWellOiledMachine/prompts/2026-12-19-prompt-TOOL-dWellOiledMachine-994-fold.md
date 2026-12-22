**Serves:** research TOOL-dWellOiledMachine-994
**Caused-by:** TOOL-dWellOiledMachine-994

# Brief: unit 994's first pass handed back — the dossier claim its new gotcha class owes, folded into spec 994 rev-2

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

FOLD: unit 994's first pass (run wf_98679654-529) built the unit and observed AC1 to AC7, then the commit was refused.
The codebase-map coverage check reds a `memory/gotchas/` class no map dossier claims, and Files touched lists no
dossier: `UNCLAIMED (new key? claim it in a feature dossier ...): {'gotcha-classes':
['prefix-allowance-guard-speaks-one-shell.md']}`. This revision adds the claim so the main loop can commit the
finished pass, which is saved as a patch.

### Items

1. Extend S6, and its row in Files touched, with the claim: `gotcha-classes` in `memory/map/features/runtime.md` names
   `prefix-allowance-guard-speaks-one-shell.md`, and the map renders that follow from it,
   `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`, `memory/map/generated/inventories.json` and
   `memory/map/generated/symbols.json`, are re-rendered by `python tools/codebase-map/gen_map.py --write`.
2. Give S6's criterion an observation of the claim, by a command that prints it.
3. Take a rev bump to rev-2, dated 2026-12-19, keeping the status word INPROGRESS, with a revision-log line citing this
   fold record and the hand-back.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 994.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 994.
- Files touched lists every path item 1 names, each with the scope item that needs it.

### Gates

The spec-token checker and hygiene check 12 over spec 994. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 994.
- No change to the mechanism or to an acceptance criterion the unit already states.

### Limitations

Write only spec 994. Do not run the build-index renderer; the main loop renders it.

### Reuse

Spec 995's S5 row, which lists the two map dossiers its new keys are claimed in.
