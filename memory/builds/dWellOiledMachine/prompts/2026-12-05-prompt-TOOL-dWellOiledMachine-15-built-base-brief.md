**Serves:** journal TOOL-dWellOiledMachine-15
**Caused-by:** TOOL-dWellOiledMachine-15

# Brief: dWellOiledMachine's build run aligns spec 15 with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 15 was specced at base 0689e7fa. Since then unit 20 built the point registry and its
`runtime points registry` leg, unit 16 moved `scan_secrets` into `tools/runtime/redaction.py`, unit 61 built
`resolve_node_home`, and unit 13 built `tools/runtime/hosts.py`, whose `REMOTE_TIME_READERS` names the
`http-date` reader this unit implements. `python tools/check-spec-tokens.py --spec` reds spec 15 today: its
files-touched list names `tools/runtime/facts.py`, which the `runtime points registry` leg guards, and its
section 7 leg line does not name that leg. Revise spec 15 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-15.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Change nothing else on that line.
2. S2 and S3: cite `scan_secrets` where it lives at this base, `tools/runtime/redaction.py#scan_secrets`.
   Cite the `http-date` reader's name where unit 13 declared it, `tools/runtime/hosts.py#REMOTE_TIME_READERS`.
   Keep S2's and S3's design as it is.
3. Edges: state that the consumes-from edges on units 61 and 13 are built, naming the symbol each built
   that this unit reads.
4. Re-cite every bare line citation the spec makes into code, as `path#symbol` (a shell function by its
   name, such as `tools/unattended/unattended.sh#write_claim_beat`), a heading anchor, or a blob-pinned line.
5. Bump the spec's rev once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 15 reads one rev higher. Its section 7 leg line names `runtime points registry`. S2 cites
`redaction.py#scan_secrets`, and S3 cites `hosts.py#REMOTE_TIME_READERS`. The edges on units 61 and 13
read built. No bare line citation into code remains. Section 9 ends with the new rev line, and both
commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. Do not change the
design of S1 to S7, the acceptance criteria or the forks beyond what items 2 to 4 align with the code.

### Limitations

Write only spec 15. Commit nothing: the main loop commits, then dispatches unit 15.

### Reuse

The spec 13 rev-4 revision, the same alignment made to a sibling at this base.
