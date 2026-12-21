**Serves:** journal TOOL-dWellOiledMachine-22
**Caused-by:** TOOL-dWellOiledMachine-22

# Brief: dWellOiledMachine's build run aligns unit 22's spec with the base its siblings built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 22 was specced at base 0689e7fa, before unit 20 built the point registry and before
TOOL-dTotalRecall-16 and PLAY-dOrderedCharter-22's member-field arm were built. Three facts of the spec no
longer hold at HEAD. The point namespace's row in `tools/playbook/namespaces.toml` grades
`{prefix}/runtime/points.toml#purpose`, and `tools/playbook/tag_index.py#read_toml_field` admits only a
non-empty string, so S2's pending inline table `{ pending = "<ask id>" }` would red that arm on any row
that carried it. Every `[[point]]` row of `tools/runtime/points.toml` already carries a string `purpose`,
written by unit 20. The tracked fragments are no longer the twelve §4 and Files touched name. Revise spec 22
so it builds from its own text at this base, resolving the point-pending fork by BUILD-METHOD M3: a point's
`purpose` is a string only, since nothing at this base needs the pending form and the built arm refuses it.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-22.md`.

1. S2: a `[[point]]` row's `purpose` is a string of one line and at most 120 bytes, and `check_points`
   (`tools/runtime/points.py#check_points`) refuses any other shape naming the row, the pending inline
   table included. State why in one sentence: the point namespace's purpose arm reads the field as a
   non-empty string (`tools/playbook/tag_index.py#read_toml_field`).
2. S3 and S4: the review and its write cover hook members only. State that every point row carries a
   purpose at this base, and that a new point's purpose is written by its own unit, as §3 already says.
   Drop the point line from S3's list.
3. AC2, AC5 and §7's first New arm line: AC2 keeps the 121-byte header case and drops the point row case.
   AC5 reds both `purpose = 7` and `purpose = { pending = "x" }`, and passes a 120-byte string. Keep each
   criterion's `Red when:` line true to the new text.
4. §4: replace the PINNED review paragraph with the fragments at HEAD (`git ls-files '*.fragment.json'`),
   naming which scripts two fragments share. Drop or rewrite the TOML example so it shows a string
   purpose. Re-derive `### Files touched`'s fragment list from the same command.
5. Edges: the external consumes-from row says TOOL-dTotalRecall-16 and PLAY-dOrderedCharter-22's arm are
   built at this base, citing `tools/memory-tree/record_kinds.py#run_purpose_review` and
   `tools/playbook/tag_index.py#check_namespace_purpose`.
6. Re-cite the bare `tools/settings-merge.py:252` as `tools/settings-merge.py#load_fragment`, and any
   other bare line citation into code the spec makes as `path#symbol` or a blob-pinned line.
7. Bump `rev-4` to `rev-5` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
8. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 22 reads rev-5. S2 admits only a string point purpose and names `read_toml_field` as the reason. S3,
S4, AC2 and AC5 name no point pending form. §4 and Files touched name the fragments at HEAD. No bare line
citation into code remains. §9 ends with the rev-5 line. Both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. S1, the hook
fragment's two shapes, stays as it is.

### Limitations

Write only spec 22. Commit nothing: the main loop commits, then dispatches unit 22.

### Reuse

Spec 88 rev-3 and spec 86 rev-3, two revisions of a spec to a base its siblings built.
