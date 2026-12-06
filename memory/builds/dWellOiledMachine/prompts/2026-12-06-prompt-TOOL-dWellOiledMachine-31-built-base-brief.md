**Serves:** journal TOOL-dWellOiledMachine-31
**Caused-by:** TOOL-dWellOiledMachine-31

# Brief: dWellOiledMachine's build run aligns spec 31 with the base unit 10 built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 31 was specced at base 0689e7fa. Its one consumes-from edge, TOOL-dWellOiledMachine-10, is now built and
CLOSED (`abdeec3d3` and its red-fixes): the pack contract is `tools/settings-merge.py#_PACK_FIELDS`, checked by
`tools/settings-merge.py#check_pack_fields` through `tools/settings-merge.py#load_fragment`, and rendered into
`.claude/hook-packs.json`, which `tools/settings-merge.py#read_pack_table` reads; check-wiring's arm is
`tools/check-wiring.sh#check_packs`; and `tools/runtime/dispatch.js` writes its own `BLOCKED by dispatch:` lines.
`python tools/check-spec-tokens.py --spec` reds spec 31 today: its files-touched list names
`tools/runtime/dispatch.js`, which the `runtime points registry` leg guards, and its section 7 leg line does not
name that leg. Its citations into code are bare line numbers, which have drifted.

Unit 10's first builder also showed what a pack change costs past its own files: its commit was refused until the
spec named every render the change moves (`.claude/settings.json`, `.claude/hook-packs.json`, the generated map under
`memory/map/generated/`, and the build index renders), and its pass legs then redded on kit paths spelled literally
(`install-prefix (shipped surface)`), a help-page command with no `[[usage]]` row in `tools/govkit/usage.toml`
(`docs`), and names outside the lexicon's declared verbs (`lexicon naming predicates`). Revise spec 31 so it builds
and commits from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-31.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, and any other leg whose guard a path in
   Files touched trips. Change nothing else on that line.
2. Edges and S1 to S4: state that the edge on TOOL-dWellOiledMachine-10 is built, and seam each S-item into the
   symbol unit 10 built, named by `path#symbol` after reading it in the tree: the `refusal` list joins the pack
   contract `_PACK_FIELDS` and `check_pack_fields` checks it, `check_packs` gains S4's arm, and S3's declared line
   joins what `dispatch.js` writes for a refusing pack. Where the spec's design assumed a shape unit 10 did not
   build, correct the spec to the built shape and say so in the revision-log line; keep the design otherwise.
3. Files touched names every path the change writes, renders included: a fragment edit re-renders
   `.claude/settings.json` and `.claude/hook-packs.json` through `settings-merge.py`, a new or renamed symbol moves
   `memory/map/generated/symbols.json`, and closing the spec moves `memory/LIVE.md`, `memory/backlog/TOOL.md` and the
   build README. Name each, and a `tools/govkit/usage.toml` row with its `help/` anchor for any command S6's page shows.
4. Re-cite every bare line citation the spec makes into code, a record or a kit descriptor, as `path#symbol` (a shell
   function by its name), a section heading, or a blob-pinned line. Where a cited fact no longer holds at this base,
   such as S5's inventory of refusing sites, correct it in §4 Evidence.
5. Bump `rev-4` to `rev-5` once, leave the status word `DEFERRED` (the main loop moves it), and add one revision-log
   line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 31 reads rev-5. Its section 7 leg line names `runtime points registry`. The edge on unit 10 reads built, and S1
to S4 name the built symbols they extend by `path#symbol`. Files touched names every render the change moves. No
bare line citation remains. Section 9 ends with the rev-5 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to the design beyond
what items 2 to 4 align with the code.

### Limitations

Write only spec 31. Commit nothing: the main loop commits, then dispatches unit 31.

### Reuse

Spec 10 rev-10, the sibling whose built shape this spec now extends, and spec 36 rev-7's alignment over the same
kind of drift; spec 14 rev-7's F5, the form of a fork resolved inside the spec, should one arise.
