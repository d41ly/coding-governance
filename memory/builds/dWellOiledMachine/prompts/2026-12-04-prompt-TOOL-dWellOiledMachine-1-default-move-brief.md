**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-1

# Brief: dWellOiledMachine's build run revises unit 1's spec for the carriers the default move drags

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The builder of TOOL-dWellOiledMachine-1 (run `wf_6aaf11d0-be1`) handed back a second divergence against rev-6: moving
`runtime.spawn-backend`'s catalogue default, as S6 does, reds two derived carriers the spec does not name. Revise the
spec so the pass that moves the default is buildable as written.

### Items

Revise `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md`, and no other spec.

1. **The presets.** `python tools/policy/presets.py check` refuses a preset whose value differs from the catalogue
   default: the builder's probe printed `presets: refused · preset.standard · runtime.spawn-backend · "in-session" is
   not the row's default "headless"`. All four preset tables hold `"runtime.spawn-backend" = "in-session"`
   (`tools/policy/presets.toml@cc6a7809:81`, `:332`, `:583`, `:834`), and the key is in neither `literal` (`:21`) nor `never`.
   Decide by M3 how the presets move with the default: through their one writer, `core.py new preset`, or by a
   `literal`/`never` change. Read the writer and the two lists before choosing.
2. **The mirror.** `.governance/policy.json` carries `catalogue_blob` and the key's value (`:1204-1207`), and
   `policy.py mirror --check` refuses an uncommitted catalogue (`uncommitted changes; the mirror renders a revision,
   commit first`), so `policy.py mirror --write` can only follow a commit holding the catalogue edit. State the commit
   order this forces, and how the pre-commit guard admits the mirror in its render shape.
3. Fold both into S6, §4 Files touched (adding `tools/policy/presets.toml`, `.governance/policy.json` and any other
   path the move writes) and §5's migration line, which now reads "none" wrongly. Add an acceptance observation that
   `presets.py check` and `policy.py mirror --check` are green after the move, or state where the close observes it.
4. **`stream.jsonl`.** S4 and §4 "A case directory" give each case both `stream.jsonl` and `result.json`, while S2's
   argv is `--output-format json`, and one `claude -p` run emits one format. Name where `stream.jsonl` comes from (for
   example the session transcript at the hook payload's `transcript_path`), and keep S2's argv as it stands unless the
   source needs it changed.
5. Leave every `**Carries:**` line and quoted clause token byte-identical, the status word INPROGRESS, and every owner
   resolution as it stands. Nothing parks: a fork resolves by M3 and the README's rungs; a rung 5 or 6 choice cites its
   ruling (ER:240, ER:388, ER:328) and carries `widens:` and `relaxes:`.
6. Bump to `rev-7` and add one revision-log line naming this brief,
   `2026-12-04-prompt-TOOL-dWellOiledMachine-1-default-move-brief`. The spec sits at the size ceiling: keep added
   prose tight, and shorten elsewhere rather than drop a fact.
7. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>`, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades unit 1 READY; the token checker and
hygiene check 12 print no hit; §4 Files touched names every path the pass writes, the derived carriers included.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12. No merge bar or suite: the bar runs once, at the
close.

### Non-goals

No code. No spec beyond unit 1. No owner resolution re-opened; no status word moves; no unit is added or retired.

### Limitations

Write only the one spec file. Commit nothing: the main loop commits the pass.

### Reuse

`tools/policy/presets.py`, the preset writer `core.py new preset`, and `policy.py mirror --write`.
