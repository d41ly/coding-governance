**Serves:** journal TOOL-dWellOiledMachine-34
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: revise spec TOOL-dWellOiledMachine-34 past its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 34's builder (run wf_9c9b7cbd-244) handed spec rev-7 back before writing anything, and the unit is DEFERRED
for this revision. Its `--rescope defer` row is in `RUN.md`. It found three defects the spec cannot be built past:

1. Every read in §2 S2, S5 and S6 goes through `gov_record.py find` and `show`, and both crash at HEAD. The crash
   is unit 21's loader defect, which TOOL-dWellOiledMachine-977 repairs at order 32 in `tools/playbook/tag_index.py`.
2. S6 routes `read_units` through `record find`, which stops at `FIND_CAP` rows
   (`tools/memory-tree/record_find.py`), while this build's spec folder holds more specs than that (DERIVED:
   `ls memory/builds/dWellOiledMachine/spec | wc -l`). That breaks S6's own "unchanged field for field". The uncapped
   `find --all` is the open TOOL-dWellOiledMachine-32 §8 F6/F8.
3. §5's read cost. With 977's fix applied in memory, one `gov_record.py show TOOL-dWellOiledMachine-34` ran past a
   900 s timeout inside `record_find.scan_records`, the served view's whole-record scan (PINNED 2026-12-13). One
   read per unit in `build_run_model` cannot be afforded at that cost.

### Items

1. Revise spec 34 to rev-8. Keep its order at 32, or move it, as its consumers allow: unit 7 at order 33 reads the
   `session_glob_py` block its S2 builds.
   - Add `consumes-from` TOOL-dWellOiledMachine-977 for item 1.
   - For items 2 and 3, pick a design that needs neither an uncapped find nor a per-record scan. One candidate:
     `read_units` keeps listing specs from the filesystem, and `gov trace` and `gov why` read one key each. State
     what `build_run_model` does when the memory-tree kit does not resolve, because S4 calls runlog copy-installed
     with no sibling kit.
   - Give §5 a measured bound in place of "one query per verb", and pin it.
   - Fold the stale line citations the builder listed by M3. The `unattended.sh` `last-stall` reader, `trace.rows`
     in `catalogue.toml`, `render_health_cell` in `manifest-check.sh`, and the `model.py` readers have all moved
     since rev-7.
2. Keep §7's `runtime points registry` leg. Each criterion keeps its own command.

### Acceptance

Spec 34 at rev-8, READY to build, with §8 holding no open fork that blocks a pass.
`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to `record_find.py` or the served view's scan. That cost belongs to the memory-tree kit's own build.
