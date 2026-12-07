**Serves:** journal TOOL-dWellOiledMachine-12
**Caused-by:** TOOL-dWellOiledMachine-12

# Brief: dWellOiledMachine's build run amends spec 12 after its hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 12's builder built and probed every part of its unit but S9, then handed it back uncommitted (run
wf_2299625b-fb0). S9 lands the keep-list row in a new `tools/runtime/instructions.toml` through
`python tools/playbook/instructions_edit.py add --manifest runtime`, but this repository's policy reads
`instructions.edit = owner-command-agents-propose` with `instructions.proof = tty-cli`, so that command refuses
every caller that is not the owner at a terminal (`tools/playbook/instructions_edit.py#run_write`) and prints a
proposal instead. A hand-written row routes around that refusal. Amend spec 12 so its next pass can build every
part of it with no owner turn, the instruction row reaching the owner as a proposal.

### Items

1. §8: record the fork by the fork rule, `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
   with its options and the pick. The options: (a) the pass files the row as a proposal with
   `bash tools/unattended/unattended.sh --propose dWellOiledMachine`, quoting the text
   `instructions_edit.py propose add` prints, and the owner applies it from a terminal; (b) the pass writes the row
   by hand, as units 2 and 964 to 967 did; (c) S9 is split into a unit of its own, deferred. Pick (a): (b) routes
   around a tool's refusal and changes a governance carrier, which M3's veto 2 bars; (c) defers a unit, which the
   run's mandate refuses. Carry the pick into S9, the inventory, Files touched and AC7.
2. S9: the pass builds the `tools/playbook/render_playbook.py#write_pointer_or_copy` extension, so a claude pointer
   carries after its imports the lines `render_unit_slots` expands for a selector, together with
   `write_entry_file`'s "pointer, current" read of it. The base `check_import_line` already reads a pointer with
   trailing lines as current, so name `write_pointer_or_copy` and `write_entry_file` as the functions that change.
   The row itself is the proposal of item 1, and with no row the live pointer renders unchanged.
3. The tag is valid: `runtime` is not a namespace in `tools/playbook/namespaces.toml`. Use
   `unit.runtime.compact-keep-list`, selected by a scope such as `unit.compact-instructions`, everywhere the old
   tag appears (S9, the §5 inventory, AC7).
4. §4 Files touched drops `tools/runtime/instructions.toml`; the proposal is a run-state record the driver writes.
5. AC7: observe the extension on a fixture, a scratch copy of the manifests holding the proposed row, where the
   rendered pointer carries the `# Compact instructions` section naming the four classes and
   `--check-render --scope entry-files` exits 0 over it; and on the live tree, the proposal filed in
   `memory/builds/dWellOiledMachine/RUN.md` and `--check-render --scope entry-files` exiting 0 with no row.
6. §7: the `render_playbook` New arm's red is the base `write_pointer_or_copy`, which writes no section.
7. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
8. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every figure
   with (PINNED 2026-12-07) or DERIVED.
9. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 12 reads one revision higher with the fork recorded and resolved to (a), S9 building the renderer extension
and filing the row as a proposal under a valid tag, `tools/runtime/instructions.toml` out of Files touched, AC7
observing the fixture and the filed proposal, the §7 arm's red restated, and both commands under Gates printing no
finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 12. No change to its design beyond S9's write path, the tag and the functions named here.
