**Serves:** journal TOOL-dWellOiledMachine-17
**Caused-by:** TOOL-dWellOiledMachine-17

# Brief: dWellOiledMachine's build run aligns unit 17's spec with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 17 was specced at base 0689e7fa. Since then unit 20 built the point registry and its
`runtime points registry` leg, unit 16 moved `scan_secrets` into `tools/runtime/redaction.py`, and the code
spec 17 cites by bare line has moved. `python tools/check-spec-tokens.py --spec` reds spec 17 today: its
files-touched list names `tools/runtime/grants.py`, which the `runtime points registry` leg guards, and its
section 7 leg line does not name that leg. Revise spec 17 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-17.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Change nothing else on that line.
2. S1 and section 3: state that `tools/runtime/points.toml` carries no `[[adapter]]` row at this base, so
   `grants.py --check` over the tree grades none, and AC1 observes its refusals over fixture rows. Keep
   S1's design as it is.
3. S6: cite `scan_secrets` where it lives at this base, `tools/runtime/redaction.py#scan_secrets`, and drop
   the sentence that says unit 16 will move it.
4. S7: `write_claim` is no longer in `tools/unattended/unattended.sh`. Read how a `refs/gov/*` object is
   pushed at this base and cite that writer as `path#symbol`, or drop the parenthetical if no writer pushes
   one. Re-cite the hook's ref-update loop as a symbol or a blob-pinned line of `.githooks/pre-push`.
5. Re-cite every other bare line citation the spec makes into code or the policy catalogue, the catalogue
   rows of `runtime.secret-scan` and `runtime.secret-home` and `measure_legs.py#derive_redacted` among
   them, as `path#symbol`, the catalogue key's own name, or a blob-pinned line.
6. Bump `rev-5` to `rev-6` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 17 reads rev-6. Its section 7 leg line names `runtime points registry`. S1 says that no adapter row
exists at this base. S6 cites `redaction.py#scan_secrets`. S7 names no `write_claim` line. No bare line
citation into code remains. Section 9 ends with the rev-6 line, and both commands under Gates print no
finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. Do not change the
design of S1 to S11, the acceptance criteria or the forks beyond what items 2 to 5 align with the code.

### Limitations

Write only spec 17. Commit nothing: the main loop commits, then dispatches unit 17.

### Reuse

Spec 22 rev-5, the same kind of revision to a base its siblings built.
