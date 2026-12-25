# Brief — aDatedDelegate: the fold of deviation 3 into the spec

**Serves:** research TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

## The prompt

> land this

Those are the owner's words of 2026-12-25. `tools/memory-tree/routed_commits.py` refuses a push whose deviation records are not
folded into their spec.

## The brief

### Goal

FOLD: fold `memory/builds/aDatedDelegate/build/2026-12-25-build-TOOL-aDatedDelegate-1-deviation-3.md` into the spec
`memory/builds/aDatedDelegate/spec/2026-12-24-spec-TOOL-aDatedDelegate-1.md`, one rev bump to rev-3 dated 2026-12-25 and one
revision-log entry that names the record by its file stem.

### Items

1. Section 4, the paragraph after Files touched: the guard of the `govkit selftest` leg gains the gate alone, and not the checker.
   The entry says that the owner approved the loosening on 2026-12-25.

### Acceptance

- The header reads rev-3, and the revision log holds one rev-3 entry with the record's stem.
- `git diff` over the spec shows the header, that entry and that paragraph alone.

### Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)`.

### Non-goals

- Any edit of a deviation record, of the code, of the status, or of a criterion's label or number.

### Limitations

- The spec writer does not commit. The main loop closes the unit, renders the index and commits.

### Reuse

- The rev-2 entry of the same spec is the shape to follow.

## Drawn from the session

> The effect: a change to that file alone won't select this one self-test suite, which is held anyway; the push gate still catches
> such a change. Do you approve it?
— agent, the question put to the owner, 2026-12-25

## Owner confirmation

Asked: whether to approve dropping `tools/check-spec-tokens.py` from the guard of the `govkit selftest` leg, recorded as a loosening.
Answer: "Approve", 2026-12-25.
