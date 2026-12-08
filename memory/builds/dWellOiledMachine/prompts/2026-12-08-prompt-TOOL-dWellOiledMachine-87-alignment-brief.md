**Serves:** journal TOOL-dWellOiledMachine-87
**Caused-by:** TOOL-dWellOiledMachine-87

# Brief: dWellOiledMachine's build run aligns spec 87 to the CLOSED spec 63 before its build

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec 87 was written while unit 63 was unbuilt. Its S5, AC4 and Files touched ask its builder to rev-bump spec 63 and
rewrite that spec's section 8 F1 and section 9 line. Unit 63 is now built and its spec is CLOSED, so it is frozen,
and built work is never rewritten in place (principle P19). The main loop decided this fork by BUILD-METHOD's fork
rule (M3): spec 87 carries the correction itself. Amend spec 87 so its builder can build it at HEAD without touching
spec 63.

### Items

1. S5, AC4 and Files touched: drop the edit to spec 63. In its place, spec 87's own section 8 records, as a new fork
   with its fork record, that unit 63's F1 statement ("the host compare plus the run-state file's `session:`") is
   superseded by this unit, which admits the `session:`, `prior-session` and `keepalive:` facts the `mine` row
   admits. Remove spec 63 from Files touched. AC4 either goes, or becomes an observation of spec 87's own text.
2. Units 58, 63 and 57 landed the record door this unit extends. Read `tools/memory-tree/gov_record.py#run_door`,
   `check_writer_binding`, `read_node_writer` and `tools/memory-tree/door_fixture.py` at HEAD, and re-point S1 to S4
   at the built code: the function names, the node writer's session set as 63 built it, and the fixture's existing
   `node-*` cases beside which the new cases sit. Unit 57 added a token-shape refusal in the same door; say that this
   unit's cases keep it holding.
3. Re-cite every bare line number (such as the `unattended.sh` `mine`-row citation in section 1) by `path#symbol` or a
   section heading.
4. Keep everything else rev-2 settled. Add a file to Files touched, and its leg to section 7, only where an item
   above needs it.
5. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
6. Pin every figure with (PINNED 2026-12-08) or DERIVED. Cite a guide's section by its alias tag.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 87 reads one revision higher, and:
- No item, criterion or Files touched line writes spec 63, and a section 8 fork records the supersession.
- S1 to S4 name the door's built functions and fixture cases as they stand at HEAD.
- No bare line number is cited, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 87. No edit to spec 63, which is CLOSED and frozen. No change to the node writer's admission
design beyond the items named here.
