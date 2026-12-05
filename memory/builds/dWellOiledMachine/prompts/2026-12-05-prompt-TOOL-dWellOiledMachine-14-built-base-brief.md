**Serves:** journal TOOL-dWellOiledMachine-14
**Caused-by:** TOOL-dWellOiledMachine-14

# Brief: dWellOiledMachine's build run aligns unit 14's spec with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 14 was specced at base 0689e7fa. Since then unit 20 built the point registry and its
`runtime points registry` leg, unit 22 bounded every point row's purpose, unit 17 built
`tools/runtime/grants.py#check_adapter_grant`, and govkit's `target_context` and `SEEDED_TOKENS` moved into
`tools/govkit/upgrade_steps.py`. `python tools/check-spec-tokens.py --spec` reds spec 14 today: its
files-touched list names `tools/runtime/harness.py`, which the `runtime points registry` leg guards, and its
section 7 leg line does not name that leg. Revise spec 14 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-14.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Add any other leg whose guard a path that item 2 adds to Files touched trips, and change
   nothing else on that line.
2. S7 and Files touched: `target_context` and `SEEDED_TOKENS` are defined in
   `tools/govkit/upgrade_steps.py` at this base, and `tools/govkit/govkit.py` only re-binds them. Name the
   file S7 edits where each symbol is defined, and list it under Files touched. Keep S7's design as it is.
3. S4 and Edges: the consumes-from edges on units 20 and 17 are built. State that S4's `[[point]]` row
   carries a string purpose within the byte bound `tools/runtime/points.py#check_points` enforces, and that
   its `[[adapter]]` rows pass `tools/runtime/grants.py#check_adapter_grant` as written. Keep S4's design
   as it is.
4. Re-cite every bare line citation the spec makes into code, a kit descriptor, an adopter or the policy
   catalogue, as `path#symbol`, the catalogue key's own name, or a blob-pinned line.
5. Bump `rev-5` to `rev-6` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 14 reads rev-6. Its section 7 leg line names `runtime points registry`. S7 and Files touched name
`tools/govkit/upgrade_steps.py` where the two symbols are defined. S4 names the purpose bound and the
grant check it passes. No bare line citation into code remains. Section 9 ends with the rev-6 line, and
both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. Do not change the
design of S1 to S9, the acceptance criteria or the forks beyond what items 2 to 4 align with the code.

### Limitations

Write only spec 14. Commit nothing: the main loop commits, then dispatches unit 14.

### Reuse

Spec 17 rev-6, the same kind of revision to a base its siblings built.
