# Fold order — TOOL-aNarrowedTick-2's deviation records into its spec

**Serves:** research TOOL-aNarrowedTick-2
**Caused-by:** TOOL-aNarrowedTick-2

## The prompt

The full bar reds on the records the Goal names: each departs from the spec's present revision, and `build_records.py fold`
refused them as section rewrites. Fold them into the unit's spec and return.

## The brief

### Goal
FOLD: fold every deviation record of the built unit `TOOL-aNarrowedTick-2` into its spec, `memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-2.md`. The records:
- `memory/builds/aNarrowedTick/build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-1.md`
- `memory/builds/aNarrowedTick/build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-2.md`
- `memory/builds/aNarrowedTick/build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-3.md`
- `memory/builds/aNarrowedTick/build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-4.md`
- `memory/builds/aNarrowedTick/build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-5.md`

The rule that reds without it is `tools/memory-tree/deviation_join.py#read_unfolded_records`: the spec's revision has not
moved past the one each record departs from.

### Items
1. `memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-2.md`, rev-1 to rev-2, folds the records of the Goal [planned TOOL-aNarrowedTick-2]

### Acceptance
The spec carries one rev bump, one section 9 line naming each record above by its file stem, and each section a record
departs from reads as that record's After. Its status stays CLOSED and no criterion's label or number moves.

### Gates
The four the role names, on this spec alone. Never the bar.

### Non-goals
Any change to code, a deviation record, a ledger, the other unit's spec or another build. Any change of design: the code is
built and reviewed, and the spec catches up with it. No commit: the main loop commits.

### Limitations
The machine is at full load, so a slow command is not a hang. Pin every figure on its own line with an id or
`(PINNED 2026-12-23)`, table rows included.

### Reuse
The records' Before and After fields are the text to fold; their Evidence fields name the built symbols to check it against.
