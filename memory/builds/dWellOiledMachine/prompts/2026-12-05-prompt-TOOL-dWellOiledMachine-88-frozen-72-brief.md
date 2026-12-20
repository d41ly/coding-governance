**Serves:** journal TOOL-dWellOiledMachine-88
**Caused-by:** TOOL-dWellOiledMachine-88

# Brief: dWellOiledMachine's build run makes unit 88 the correction on top of the now CLOSED spec 72, not an edit of it

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 88's S3 rewrites spec 72's S1 sentence with a rev bump and a §9 line, and its AC3 greps spec 72 for
the result. Unit 88 was specced while unit 72 was unbuilt. Unit 72 is now built at b9e6c8441 and its spec is
CLOSED. BUILD-METHOD's spec-exit paragraph says that a repair unit corrects an unbuilt sibling's spec
itself, but that a CLOSED spec stays frozen and its correction is a new unit on top. Unit 88 is that unit,
as unit 86 became at 2026-12-05-prompt-TOOL-dWellOiledMachine-86-frozen-72-brief. Revise spec 88 so that it
carries the correction itself, writes nothing in spec 72, and builds from its own text alone at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-88.md`.

1. Rewrite S3 so that spec 72 stays frozen. S3 states that this unit's S1 and S2 supersede 72's S1
   phrase "every producer file the run's commitment draws on", and that the supersession is recorded here,
   in spec 88, not in spec 72. Read spec 72's S1 first and quote the superseded text at a pinned blob, as
   spec 86 rev-3's S3 does.
2. Rewrite AC3 so that it observes S3 without a gate and without reading spec 72 for a change: a grep over
   spec 88 that prints S3's supersession line, and a `git diff --name-only <pass-base>..HEAD` over the pass
   that names no spec-72 path. Spec 86 rev-3's AC3 is the form.
3. Drop the spec-72 row from `### Files touched`, and mend every other section that names an edit of spec
   72, Edges included.
4. Unit 86 is built at 5401e4936, and S2 leans on how unit 86 treats an empty file. Read
   `tools/runlog/record.py#check_pruned_head` at HEAD, and state S2's no-parseable-line case against what
   that function does now. Re-cite every bare line citation the spec makes into `tools/runlog/` code
   (for instance `record.py:1217-1221` and `model.py:147`) as `path#symbol` or a pinned line, since the code
   has moved.
5. Bump `rev-2` to `rev-3` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 88 reads rev-3. Its S3 and AC3 name no edit of spec 72, `### Files touched` names no spec-72 path, S2
matches `check_pruned_head` at HEAD, no bare `tools/runlog/` line citation remains, its §9 ends with the
rev-3 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec, spec 72 above all. No status word moved, no unit added, retired or superseded, no
change to S1's population or S2's head beyond what item 4 aligns with the code.

### Limitations

Write only spec 88. Commit nothing: the main loop commits, then dispatches unit 88.

### Reuse

Spec 86 rev-3's S3 and AC3, the form this correction takes.
