**Serves:** journal TOOL-dWellOiledMachine-964
**Caused-by:** TOOL-dWellOiledMachine-964

# Brief: dWellOiledMachine's build run amends spec 964 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 964's builder built the whole unit and handed it back uncommitted (run wf_53b27312-b80), its change saved as a
patch. Two defects in spec 964 rev-1 stood between the build and its commit. First, section 4 Files touched leaves
out `tools/hooks/actions-free.fixture.sh`: the fixture copies `scratch-guard.js` into a scratch repository, and once
the texts move that copy needs `render-message.js` and `messages.json` beside it, or every refusal it plants renders
the fallback text. Second, AC1's grep finds exactly one line, the fallback inside the byte copy of `loadMessages`
that S5 requires, so AC1 as written contradicts S5 and AC6. Amend spec 964 so a builder commits the saved build from
the spec's own text.

### Items

1. Add `tools/hooks/actions-free.fixture.sh` to section 4 Files touched, with what the unit changes in it, and
   re-derive section 7's leg line with `python tools/check-spec-tokens.py --legs-for <spec>`.
2. Restate AC1's command so it excludes the `loadMessages` byte copy S5 requires, by a predicate that still reds on
   any other literal message text left in the hooks kit's sources; say in the criterion what the exclusion does not
   check.
3. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
4. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number.
5. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 964 reads one revision higher, names the fixture in Files touched, and its AC1 grep excludes only the S5 byte
copy; both commands under Gates print no finding over it.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 964. No change to its design beyond the two defects.

### Limitations

Write only spec 964. Commit nothing: the main loop commits it.

### Reuse

Spec 964 rev-1 itself, and spec 21's S5, which the byte copy implements.
