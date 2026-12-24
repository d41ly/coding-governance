# Brief — aSharedAnswer: the fold of deviation 1 into the spec

**Serves:** research TOOL-aSharedAnswer-1
**Caused-by:** TOOL-aSharedAnswer-1

## The prompt

> Please fold it through a gov-spec-writer, as the harness's fold order says, on your own branch
> branch/gallant-panini-883ffb, commit, and send me the sha.

Those are the words of the session that is preparing the push of local `main`. Its run of
`tools/memory-tree/routed_commits.py` exits 1, because the spec still reads rev-1 and deviation 1 departs from rev-1.

## The brief

### Goal

FOLD: fold `memory/builds/aSharedAnswer/build/2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1.md` into the spec
`memory/builds/aSharedAnswer/spec/2026-12-23-spec-TOOL-aSharedAnswer-1.md`. The status header moves from rev-1 to rev-2,
and the revision log gains one entry that names the record by its file stem. The status stays CLOSED.

### Items

1. The record names no section, since it departs from how the unit was built and not from what it specifies. The entry
   says that the fix pass `74490a2a3a` wrote `tools/policy/check_policy.py` and `tools/policy/README.md` with a script,
   that the write gate judged neither write, and that the owner accepted this with the merge on 2026-12-24.
2. No clause of the spec changes its meaning. If the spec writer finds a clause that the record's `After` makes false,
   that clause alone is corrected and the entry names its section.

### Acceptance

- The header reads rev-2 and the revision log holds one rev-2 entry with the stem
  `2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1`.
- `git diff` over the spec shows the header line, that entry and nothing else, or also the one clause item 2 allows.
- `python tools/memory-tree/routed_commits.py` no longer names this record. The main loop runs it after the commit.

### Gates

`routed commits name a specced unit` · `memory hygiene`.

### Non-goals

- Any text that permits a builder to write product files with a script. The acceptance covers this one commit.
- Any edit of the deviation record, of the code, or of a criterion's label or number.

### Limitations

- The spec writer edits the spec with the edit tools and does not commit. The main loop renders the index and commits.
- Nothing is merged or pushed from this branch. The session that asked takes the commit.

### Reuse

- The revision log entry follows `memory/builds/dMendedMail/spec/`, whose rev-2 entries fold their records by file stem.
- Recall terms used: fold, deviation record, revision log, rev bump, routed commits, write gate, scratch-guard, spec writer.

## Drawn from the session

> Merge this into local main, accepting that commit 74490a2a3a skipped the write gate?
— agent, the question put to the owner, 2026-12-24

## Owner confirmation

Asked: whether to merge while accepting that `74490a2a3a` skipped the write gate.
Answer: "Merge it", 2026-12-24. The owner was not asked about the fold itself.
