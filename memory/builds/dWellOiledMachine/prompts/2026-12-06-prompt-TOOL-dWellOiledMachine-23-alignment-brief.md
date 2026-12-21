**Serves:** journal TOOL-dWellOiledMachine-23
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: dWellOiledMachine's build run aligns the following eight specs with the base the closed units built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Eight units follow in build order: TOOL-dWellOiledMachine-23, -73, -11, -33, -35, -40, -55 and -60. Each was specced
at base 0689e7fa. Since then nineteen units are CLOSED, among them -1, -10, -13, -14, -15, -16, -17, -20, -22, -31,
-36, -61, -68, -69, -71, -72, -86 and -88, and unit 21 is in progress. Each closed unit built a shape that can
differ from what a later spec assumed, and each bare line citation into code has drifted. Three builder passes this
run handed back divergences a spec read at its build's base would have shown. Revise each spec in your population so
a builder builds and commits it from its own text at this base, with no hand-back.

### Items

The specs to revise are `memory/builds/dWellOiledMachine/spec/*-spec-<id>.md`, one per id your population names.

1. Edges: for each consumes-from edge on a CLOSED unit, read the symbols that unit built in the tree and point the
   spec at them by `path#symbol`. Where the spec assumed a shape the unit did not build, a symbol it renamed, or a
   file that is gone, correct the spec to the built shape and say so in its revision-log line. Keep the design
   otherwise. An edge on an unbuilt unit stays as its spec states it.
2. Population and counts: re-derive every inventory, site list and PINNED count the spec makes at this base, and
   drop every path that no longer exists, wherever the spec names it.
3. Files touched names every path the change writes, renders included, and only paths that exist or that the unit
   creates. Add `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README if absent. Section 7's leg line is
   re-derived with `python tools/check-spec-tokens.py --legs-for <spec>`.
4. Re-cite every bare line citation into code, a record or a kit descriptor as `path#symbol`, a section heading or a
   blob-pinned line.
5. Where a spec's open question or fork is decided by the built base, settle it in section 8 under
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, the way spec 14 rev-7's F5 did.
6. Bump each spec's revision once, leave its status word `DEFERRED`, and add one revision-log line in the log's form
   naming the sections moved and this brief by its file stem. A spec that needed no change stays at its revision
   and is reported as already aligned, with the evidence.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over each spec, and leave both printing
   no finding.

### Acceptance

Each spec in the population names no file that is gone and no symbol the tree does not define, points each edge on a
closed unit at the symbols that unit built, carries no bare line citation, and either reads one revision higher with
its log line or is reported already aligned. Both commands under Gates print no finding over each.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.

### Non-goals

No code. No spec outside the population. No status word moved, no unit added, retired or superseded. No change to a
closed unit's spec.

### Limitations

Write only the specs of the ids your population names. Commit nothing: the main loop commits, then dispatches.

### Reuse

Specs 82, 2, 32, 39, 67, 12, 38 and 77 as aligned in d576303df, the batch before this one; spec 14 rev-7's F5, the form of a fork
resolved inside a spec.
