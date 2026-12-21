**Serves:** journal TOOL-dWellOiledMachine-20
**Caused-by:** TOOL-dWellOiledMachine-20

# Brief: dWellOiledMachine's build run names unit 20's own new leg on its spec's section 7 leg line

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 20 is built at 92d7c14f0. Its pass legs at base 5cab7e34 reded the spec-tokens leg on its own spec:
`the files-touched list of §4 names tools/runtime/points.toml, which trips the guard of leg 'runtime points registry',
absent from the §7 leg line`. That leg is the one unit 20 added, so the close's bar runs it over this unit's
files, and spec 20's section 7 must name it. Spec 20 is CLOSED, and built work is never rewritten in place
(P19). The correction is therefore additive: the leg name on the §7 leg line, a rev bump, and one
revision-log line.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-20.md`.

1. Append `` · `runtime points registry` `` to the end of the section 7 leg line, the line that begins
   `` `govkit acceptance matrix` ``. Change nothing else on that line.
2. Bump `rev-6` to `rev-7` in the status header and change nothing else on that line: the status word
   stays `CLOSED`.
3. Add one line at the end of `## 9. Revision log`, in that log's existing form, naming §7, the leg added
   because its guard covers tools/runtime/points.toml, and this brief by its file stem.
4. Touch nothing else: no other section, no status word, no fork.
5. Run `python tools/check-spec-tokens.py --spec <path>` on it and leave it printing no hit.

### Acceptance

Spec 20's header reads `CLOSED · rev-7`. Its §7 leg line ends with `runtime points registry`, and its §9
ends with the rev-7 line. `git diff` shows exactly those three lines changed. `python tools/check-spec-tokens.py
--spec <path>` exits 0 with no hit.

### Gates

`python tools/check-spec-tokens.py --spec <path>`. No merge bar or suite: the bar runs once, at the close.

### Non-goals

No code. No other spec. No status word moved, no sentence rewritten, no fork re-opened.

### Limitations

Write only spec 20. Commit nothing: the main loop commits.

### Reuse

The rev-7 line at the end of spec 16's §9, written for the same kind of additive correction to a CLOSED spec.
