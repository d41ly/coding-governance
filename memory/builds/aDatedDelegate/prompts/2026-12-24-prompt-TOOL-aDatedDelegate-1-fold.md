# Brief — aDatedDelegate: the fold of deviations 1 and 2 into the spec

**Serves:** research TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

## The prompt

> Fix a disagreement between two pieces of gov's landing machinery, in the `coding-governance` repo.

Those are the words of the session that started this one. `tools/memory-tree/routed_commits.py` refuses a push whose deviation
records are not folded into their spec, so the fold comes before the build closes.

## The brief

### Goal

FOLD: fold `memory/builds/aDatedDelegate/build/2026-12-24-build-TOOL-aDatedDelegate-1-deviation-1.md` and
`memory/builds/aDatedDelegate/build/2026-12-24-build-TOOL-aDatedDelegate-1-deviation-2.md` into the spec
`memory/builds/aDatedDelegate/spec/2026-12-24-spec-TOOL-aDatedDelegate-1.md`, one rev bump to rev-2 and one revision-log entry
that names both records by their file stems.

### Items

1. Section 4, Files touched: `tools/gate-legs.json` and `memory/guides/SESSION-KICKOFF.md` join the list, and the sentence that no
   re-stamp is owed is replaced by what holds: the first is on the kickoff manifest's `watch:` line, so the commit carries the
   manifest's re-stamp.
2. Section 4, The texts: the kickoff guide's epoch line and the `kit epoch` leg's purpose join the list, and the four texts of
   other kits that keep the old wording are named as left.
3. Section 4, Reading the line: a `DELEGATES=` or `DELEGATES+=` counts wherever it stands on a line that is no comment, as the fix
   pass `a40611aaa1` built it.

### Acceptance

- The header reads rev-2, and the revision log holds one rev-2 entry with both stems.
- `git diff` over the spec shows the header, that entry and section 4 alone.

### Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)`.

### Non-goals

- Any edit of a deviation record, of the code, of the status, or of a criterion's label or number.

### Limitations

- The spec writer does not commit. The main loop closes the unit, renders the index and commits.

### Reuse

- The rev-2 entry of `memory/builds/aSharedAnswer/spec/2026-12-23-spec-TOOL-aSharedAnswer-1.md` is the shape to follow.

## Drawn from the session

> the no-re-stamp sentence no longer holds
— agent, deviation 2 of this unit, 2026-12-24

## Owner confirmation

Asked: nothing. The session that started this one gave the whole task.
Answer: the task's own words, "Follow `AGENTS.md`: start with `/session-kickoff`, spec before code".
