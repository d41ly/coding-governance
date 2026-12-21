**Serves:** journal TOOL-dWellOiledMachine-86
**Caused-by:** TOOL-dWellOiledMachine-86

# Brief: dWellOiledMachine's build run makes unit 86 the correction on top of the now CLOSED spec 72, not an edit of it

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 86's S3 replaces a line of spec 72's §5 and adds a §9 line, and its AC3 greps spec 72 for the result.
Unit 86 was specced while unit 72 was unbuilt. Unit 72 is now built at b9e6c8441 and its spec is CLOSED.
BUILD-METHOD's spec-exit paragraph says that a repair unit corrects an unbuilt sibling's spec itself, but
that a CLOSED spec stays frozen and its correction is a new unit on top. Unit 86 is that unit. Revise spec 86 so
that it carries the correction itself and writes nothing in spec 72, and so that it builds from its own
text alone.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-86.md`.

1. Rewrite S3 so that spec 72 stays frozen. S3 states that this unit's S1 supersedes 72's §5 error-state
   line on an empty producer file, and that the supersession is recorded here, in spec 86, not in spec 72.
   Read spec 72's §5 line first and quote it in S3 as the superseded text.
2. Rewrite AC3 so that it observes S3 without a gate and without reading spec 72 for a change. For
   instance, a grep over spec 86 itself that prints S3's supersession line naming spec 72 and its §5, and
   a `git diff --stat <base>..HEAD` over the pass that names no spec-72 path.
3. Drop the spec-72 row from `### Files touched`, and mend every other section that names an edit of
   spec 72, Edges included.
4. Bump `rev-2` to `rev-3` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
5. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 86 reads rev-3. Its S3 and AC3 name no edit of spec 72, `### Files touched` names no spec-72 path, its
§9 ends with the rev-3 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec, spec 72 above all. No status word moved, no unit added, retired or superseded, no
change to S1, S2, AC1 or AC2.

### Limitations

Write only spec 86. Commit nothing: the main loop commits, then dispatches unit 86.

### Reuse

Spec 86's own §2 and §6, whose form the rewritten S3 and AC3 keep.
