**Serves:** journal TOOL-dWellOiledMachine-72
**Caused-by:** TOOL-dWellOiledMachine-72

# Brief: dWellOiledMachine's build run records, in spec 16's revision log, the runlog readers unit 72 found reading the pruned journal

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-72 S4 corrects spec 16's record: its §4 "A runtime line" says no runlog reader changes, yet
runlog's `check_commitment` and `measure_commitment` read the files 16's prune cuts, by value. Unit 72 is built at
b9e6c8441, and its builder's edit of spec 16 was refused by the role gate, since only the spec writer writes a spec.
Spec 16 is CLOSED, and built work is never rewritten in place (P19), so the correction is additive: a rev bump and
one revision-log line, which is what 72 S4 and the spec-16 half of 72 AC3 ask for.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-16.md`.

1. Bump `rev-6` to `rev-7` in its status header, and nothing else on that line: the status word stays `CLOSED`.
2. Add one line at the end of its `## 9. Revision log`, in that log's existing form:
   `- rev-7 · 2026-12-05 · §4 · runlog's check_commitment and measure_commitment read the pruned producer files by
   value, so a committed run's record older than the window verifies through TOOL-dWellOiledMachine-72's pruned
   state; finding 49 of the spec audit round 1, item H9, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-72-s4-brief.`
3. Touch nothing else: no §4 sentence, no other section, no status word, no carried clause.
4. Run `python tools/check-spec-tokens.py --spec <path>` on it and leave it printing no hit.

### Acceptance

Spec 16's header reads `CLOSED · rev-7`, its §9 ends with the rev-7 line naming TOOL-dWellOiledMachine-72 and finding
49, `git diff` shows exactly those two lines changed, and `python tools/check-spec-tokens.py --spec <path>` prints no
hit.

### Gates

`python tools/check-spec-tokens.py --spec <path>`. No merge bar, suite or gate beyond the role's allowlist: the bar
runs once, at the close.

### Non-goals

No code. No other spec. No status word moved, no sentence rewritten, no fork re-opened.

### Limitations

Write only spec 16. Commit nothing: the main loop commits.

### Reuse

The rev-6 line already at the end of spec 16's §9, whose form this line follows.
