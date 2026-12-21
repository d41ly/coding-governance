**Serves:** journal TOOL-dWellOiledMachine-13
**Caused-by:** TOOL-dWellOiledMachine-13

# Brief: dWellOiledMachine's build run aligns unit 13's spec with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 13 was specced at base 0689e7fa. Since then unit 20 built the point registry and its
`runtime points registry` leg, unit 22 bounded every point row's purpose, unit 16 moved `scan_secrets` into
`tools/runtime/redaction.py`, and unit 17 built `tools/runtime/grants.py#check_adapter_grant`, which grades
every `[[adapter]]` row. `python tools/check-spec-tokens.py --spec` reds spec 13 today: its files-touched
list names `tools/runtime/hosts.py`, which the `runtime points registry` leg guards, and its section 7 leg
line does not name that leg. Revise spec 13 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-13.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Change nothing else on that line.
2. S3 and Edges: cite `scan_secrets` where it lives at this base, `tools/runtime/redaction.py#scan_secrets`,
   and state that the consumes-from edges on units 20 and 17 are built.
3. S1 and S2: state that S1's `[[point]]` row carries a string purpose within the byte bound
   `tools/runtime/points.py#check_points` enforces, and that S2's `[[adapter]]` rows pass
   `tools/runtime/grants.py#check_adapter_grant` as written. Keep S1's and S2's design as it is.
4. Re-cite every bare line citation the spec makes into code, the unattended kit's README or the policy
   catalogue, as `path#symbol`, a heading anchor, the catalogue key's own name, or a blob-pinned line.
5. Bump the spec's rev once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 13 reads one rev higher. Its section 7 leg line names `runtime points registry`. S3 cites
`redaction.py#scan_secrets`. S1 and S2 name the purpose bound and the grant check their rows pass. No bare
line citation into code remains. Section 9 ends with the new rev line, and both commands under Gates print
no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. Do not change the
design of S1 to S7, the acceptance criteria or the forks beyond what items 2 to 4 align with the code.

### Limitations

Write only spec 13. Commit nothing: the main loop commits, then dispatches unit 13.

### Reuse

Spec 17 rev-6 and spec 14 rev-6, the same kind of revision to a base its siblings built.
