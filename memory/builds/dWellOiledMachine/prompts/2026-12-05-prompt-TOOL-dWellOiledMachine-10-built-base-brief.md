**Serves:** journal TOOL-dWellOiledMachine-10
**Caused-by:** TOOL-dWellOiledMachine-10

# Brief: dWellOiledMachine's build run aligns spec 10 with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 10 was specced at base 0689e7fa. Since then every unit it consumes from is built and CLOSED: unit 20 built the
point registry and its `runtime points registry` leg, unit 14 the `[[capability]]` table and
`tools/runtime/harness.py#read_capability`, unit 1 `tools/runtime/launch.py#launch_act`, unit 22 the fragment
`purpose` field, and unit 16 `write_journal_line`. `python tools/check-spec-tokens.py --spec` reds spec 10 today:
its files-touched list names `tools/runtime/dispatch.js`, which the `runtime points registry` leg guards, and its
section 7 leg line does not name that leg. Its citations into code are also bare line numbers, which have drifted.
Revise spec 10 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join reads clean.
   Change nothing else on that line.
2. Edges: state that the consumes-from edges on units 20, 14, 1, 22 and 16 are built, naming the symbol or row each
   built that this unit reads by `path#symbol`, after reading it in the tree. Where a symbol the spec names is spelled
   differently in the tree, cite the tree's spelling and keep the design.
3. Re-cite every bare line citation the spec makes into code, a kit descriptor, the policy catalogue, settings or a
   record, as `path#symbol` (a shell function by its name), the catalogue key's own name, a section heading, or a
   blob-pinned line. Where a cited fact no longer holds at this base, correct it in §4 Evidence and say so in the
   revision-log line.
4. Bump `rev-8` to `rev-9` once, leave the status word `DEFERRED` (the main loop moves it), and add one revision-log
   line in the log's form naming the sections moved and this brief by its file stem.
5. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 10 reads rev-9. Its section 7 leg line names `runtime points registry`. The edges on units 20, 14, 1, 22 and 16
read built, each naming what it built by `path#symbol`. No bare line citation remains. Section 9 ends with the rev-9
line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to the design of S1
onward, the acceptance criteria or the forks beyond what items 2 and 3 align with the code.

### Limitations

Write only spec 10. Commit nothing: the main loop commits, then dispatches unit 10.

### Reuse

Spec 36 rev-7's revision, the same alignment over a sibling, and spec 14 rev-7's F5, the form of a fork resolved inside
the spec, should one arise.
