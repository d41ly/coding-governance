# Brief — aKindredCheckout: the fold of unit 1's deviation 1 into its spec

**Serves:** research TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

## The prompt

> Please fold it through a gov-spec-writer, as the harness's fold order says, on your own branch, and check that unit 2's
> records don't leave the same thing behind. Commit, then send me the sha.

Those are the words of the session that is preparing the push of local `main`. Its run of
`tools/memory-tree/routed_commits.py` exits 1, because the spec still reads rev-1 and deviation 1 departs from rev-1. The
kit's `build_records.py fold` left the record to the spec writer, since its fold rewrites a section.

## The brief

### Goal

FOLD: fold `memory/builds/aKindredCheckout/build/2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1.md` into the spec
`memory/builds/aKindredCheckout/spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md`. The status header moves from rev-1 to
rev-2, and the revision log gains one entry that names the record by its file stem. The status stays CLOSED.

### Items

1. §4 "The rule" says what the record's `After` says: `common` is the real path of git's second line resolved against the
   real path of `dir`.
2. The case `mirror-linked-worktree` is stated with its fifth read, of a link outside the scratch repository to its kit
   directory, which must be fresh, wherever the spec states the case's reads.
3. Any other clause the record's `After` makes false is corrected, and the entry names each section moved.

### Acceptance

- The header reads rev-2 and the revision log holds one rev-2 entry with the stem
  `2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1`.
- The changed clauses match `tools/policy/policy-mirror.js` and `tools/policy/check_policy.py` as they stand.
- `python tools/memory-tree/routed_commits.py` no longer names this record. The main loop runs it after the commit.

### Gates

`routed commits name a specced unit` · `memory hygiene`.

### Non-goals

- Any edit of the deviation record, of the code, or of a criterion's label or number.
- Any clause the record does not touch, and the spec of unit 2.

### Limitations

- The spec writer edits the spec with the edit tools and does not commit. The main loop renders the index and commits.
- Nothing is merged or pushed from this branch. The session that asked takes the commit.

### Reuse

- The entry follows the rev-2 entry of `memory/builds/aSharedAnswer/spec/` and those of `memory/builds/dMendedMail/spec/`,
  which fold their records by file stem.
- Recall terms used: fold, deviation record, revision log, rev bump, routed commits, readCheckout, git-common-dir, spec writer.

## Owner confirmation

Asked: nothing was asked of the owner about this fold.
Answer: none from the owner. The record states a change the owner's merge of 2026-12-23 already holds.
