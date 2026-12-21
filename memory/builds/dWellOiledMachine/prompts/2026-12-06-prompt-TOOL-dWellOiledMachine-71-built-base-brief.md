**Serves:** journal TOOL-dWellOiledMachine-71
**Caused-by:** TOOL-dWellOiledMachine-71

# Brief: dWellOiledMachine's build run aligns spec 71 with the base unit 10 built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 71 was specced at base 0689e7fa against unit 10's rev-1 design. TOOL-dWellOiledMachine-10 is now built and
CLOSED (`abdeec3d3` and its red-fixes), and TOOL-dWellOiledMachine-31 has since extended the same pack contract
(`bc2c0da11`). Part of what spec 71 asks for is already built: `tools/settings-merge.py#run` reads the pack table
beside the settings file through `tools/settings-merge.py#read_pack_table`, and
`tools/settings-merge.py#set_pack_rows` replaces a row of the same pack name in place and keeps every other
fragment's rows, so a one-fragment call is already an upsert. What is not built is the stable order: a new row is
appended in call order, so two nodes that wired kits in different orders render different tables. Whether
govkit's stale probe copies the pack table into its scratch directory, and whether the runbook's one-fragment steps
say a call keeps every other kit's packs, has to be read in the tree. The spec's citations into
`tools/govkit/govkit.py`, `WIRE-INTO-PROJECT.md` and spec 10 are bare line numbers, which have drifted. Revise
spec 71 so it states what is built, builds only what is missing, and builds and commits from its own text at this
base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-71.md`.

1. Edges and S1 to S4: state that the edge on TOOL-dWellOiledMachine-10 is built, and seam each S-item into the
   symbol unit 10 or unit 31 built, named by `path#symbol` after reading it in the tree (`run`,
   `read_pack_table`, `set_pack_rows`, `write_pack_table`, `render_dispatch_entries`, and govkit's
   `run_fragment_merges` and `remove_wired_fragments`). Where an S-item is already built, say so and keep its
   acceptance criterion as the observation that proves it; where the spec's design assumed a shape the base does
   not have, correct the spec to the built shape and say so in the revision-log line. Keep the design otherwise.
2. Files touched names every path the change writes, renders included: `.claude/settings.json` and
   `.claude/hook-packs.json` if the stable order re-renders them, `memory/map/generated/symbols.json` for any new
   or renamed symbol, a `tools/govkit/usage.toml` row and its `help/` anchor for any command a help page shows,
   and `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README, which closing the spec moves. Section 7's
   leg line gains any leg whose guard a path in Files touched trips. Change nothing else on that line.
3. Re-cite every bare line citation the spec makes into code, the runbook or another spec as `path#symbol` (a
   shell or Python function by its name), a section heading, or a blob-pinned line. Re-probe the §4 Evidence
   values at this base and correct any that no longer hold.
4. Bump `rev-2` to `rev-3` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
5. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 71 reads rev-3. The edge on unit 10 reads built, and S1 to S4 name the built symbols they extend by
`path#symbol`, each one either marked built or scoped to what is missing. Files touched names every render the
change moves. No bare line citation remains. Section 9 ends with the rev-3 line, and both commands under Gates
print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to the pack
contract, the dispatcher or the event entries' shape, and no change to which fragments govkit selects.

### Limitations

Write only spec 71. Commit nothing: the main loop commits, then dispatches unit 71.

### Reuse

Spec 10 rev-10 and spec 31 rev-5, the siblings whose built shape this spec now extends; spec 69 rev-2's alignment
over the same kind of drift; spec 14 rev-7's F5, the form of a fork resolved inside the spec, should one arise.
