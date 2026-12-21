**Serves:** journal TOOL-dWellOiledMachine-993
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 993 — check-wiring.sh reads the pack table where settings-merge writes it, and specs 121 and 126 read the pin pass's forms

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 94's pass (`25001f26b`) moved the pack table's home: its S16 and S17 re-point `tools/settings-merge.py` (`resolve_pack_table`) and `tools/govkit/govkit.py` (`run_fragment_merges`) at one table per target root, `.claude/hook-packs.json`. Its deviation record `memory/builds/dWellOiledMachine/build/2026-12-17-build-TOOL-dWellOiledMachine-94-deviation-942.md` found a reader the spec did not name. `tools/check-wiring.sh#matchers_of` builds its settings view from `$(dirname -- "$_sj")/hook-packs.json`, beside the settings file, in three places. Spec 94 is CLOSED and frozen (P19), so this unit, adopted as a discovery (M10, run-state rescope row 2026-12-18), carries the re-point. Deviation 943 (AC18's case name) is spec-only and needs no unit.

Separately, the pin pass (`6bac069c7`) restated cites in specs 98 and 115 that specs 121 and 126 grep for by their old text. Their criteria would now count 0.

### Items

1. Write spec 993: ordered directly after unit 94, Tier-2, base `7155164ce`, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings 991 and 992 carry.
2. Its one mechanism: every reader of the pack table in `tools/check-wiring.sh` resolves the table where `tools/settings-merge.py#resolve_pack_table` puts it, never beside the settings file. Read the three sites and the writer at `7155164ce`, and design one resolution the three share (a shell reader cannot import the Python one, so state how the two stay in agreement, or why one derives from the other). Files touched, acceptance criteria with commands, and §7 gate lines with any `New arm:`.
3. §10 names spec 94 rev-6, deviation 942 and the acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-94-acceptance-ledger.md` as the source.
4. Specs 121 and 126: move each criterion and sentence that greps specs 98 or 115 for the cites the pin pass restated (`lib-unattended.sh` at line 1149, `govkit.py` at line 1200) to the forms those specs now carry, read at HEAD. Give each one rev bump with one §9 line naming the pin pass `6bac069c7`, and leave its status word as it is.

### Acceptance

- Spec 993 is written with status SPECCED.
- Every grep criterion in specs 121 and 126 that reads spec 98 or 115 prints its expected count over HEAD.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on specs 993, 121 and 126.

### Gates

The spec-token checker and hygiene check 12 over every spec written. No code is written, and no suite runs.

### Non-goals

- No edit to spec 94 or any CLOSED spec (P19).
- No edit to `tools/`.

### Limitations

Write only specs 993, 121 and 126 under `memory/builds/dWellOiledMachine/spec/`. Do not commit: the main loop commits them with their records.

### Reuse

Specs 991 and 992, each a discovery adopted as its own unit, show the shape to follow. `tools/settings-merge.py#resolve_pack_table` is the writer's resolution.
