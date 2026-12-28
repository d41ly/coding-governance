# Fold: the closed specs of units 8 and 32, with their open deviation records

**Serves:** research TOOL-dIndexedDesign-32
**Caused-by:** TOOL-dIndexedDesign-32

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring the specs these records name under `memory/builds/dIndexedDesign/spec/` level with what was built, each record naming its own unit:

- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-32-deviation-609.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-600.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-601.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-602.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-603.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-604.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-605.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-606.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-607.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-608.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: TOOL-dIndexedDesign-<n>"` names it and `git show <commit>:<path>` reads its files, since later units change the same ones. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line per spec for its whole fold, naming the records folded. The status word, and every criterion's label and number, stay as they are.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the specs of units 8 and 32 only, commit nothing and render no index: the main loop does both.
5. State no bare figure: leave a count or a size out, or pin it on its line.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of a spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
