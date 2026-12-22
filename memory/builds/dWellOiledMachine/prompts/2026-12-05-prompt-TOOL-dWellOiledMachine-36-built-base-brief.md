**Serves:** journal TOOL-dWellOiledMachine-36
**Caused-by:** TOOL-dWellOiledMachine-36

# Brief: dWellOiledMachine's build run aligns spec 36 with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 36 was specced at base 0689e7fa. Since then unit 1 built `tools/runtime/launch.py#launch_act` and the
spike, unit 14 built `tools/runtime/harness.py#read_capability` and `CAPABILITY_NAMES`, unit 15 built
`tools/runtime/facts.py#write_node_fact`, and unit 20 built the point registry and its
`runtime points registry` leg. `python tools/check-spec-tokens.py --spec` reds spec 36 today: its
files-touched list names `tools/runtime/conformance.py`, which that leg guards, and its section 7 leg line
does not name that leg. A second writer also now holds S4's table. `tools/runtime/spike.py#write_rows`
rewrites the whole claude-code table, keeping only `[install]` and the `unmeasured` rows it did not
measure, so a spike run would drop every row S4 writes. Revise spec 36 so it builds from its own text at
this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-36.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Add any other leg whose guard a path item 2 adds to Files touched trips, and change
   nothing else on that line.
2. S4, the one writer: the capability table gets one writer, by the build method's fork rule,
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, and the reuse practice
   that a kind's second instance extracts its factory. S4 extracts the row writer from
   `tools/runtime/spike.py#write_rows` into `tools/runtime/harness.py`. It replaces each named row for
   one binary version, keeps `[install]` and every other row, and writes the table's header. Both
   `spike.py` and S4 write through it. Name the function from the lexicon (`/lexicon`), add both paths to
   Files touched, and add an acceptance observation that a spike write after a conformance write keeps
   the conformance rows. Record the fork in section 8 as a RESOLVED open question, in the form spec 14's
   F5 uses, naming this brief by its file stem.
3. S2 and Edges: state which `CAPABILITY_NAMES` entries exist at this base, so "where absent" reads
   against the built tuple. State that the consumes-from edges on units 1, 14 and 15 are built, naming
   `launch_act`, `read_capability` and `write_node_fact` by their `path#symbol`. Keep S2's design as it
   is.
4. Re-cite every bare line citation the spec makes into code, the policy catalogue, a deploy answer or
   another spec, as `path#symbol` (a shell function by its name), the catalogue key's own name, a
   section heading, or a blob-pinned line.
5. Bump `rev-6` to `rev-7` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 36 reads rev-7. Its section 7 leg line names `runtime points registry`. S4 writes through one
extracted writer that `spike.py` also calls, Files touched names both paths, an acceptance criterion
observes a spike write keeping the conformance rows, and section 8 holds the RESOLVED fork. The edges on
units 1, 14 and 15 read built. No bare line citation into code remains. Section 9 ends with the rev-7
line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to S1 to S3,
S5 onward or the acceptance criteria beyond what items 2 to 4 state.

### Limitations

Write only spec 36. Commit nothing: the main loop commits, then dispatches unit 36.

### Reuse

Spec 14 rev-7's F5, the form of a fork resolved inside the spec, and `spike.py#write_rows`, the writer
S4 extracts.
