# Fold: the closing review's fix pass and seven late departures, into the specs of units 3, 8, 10, 11, 15, 16, 38, 46 and 53

**Serves:** research TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring the specs these records name under `memory/builds/dIndexedDesign/spec/` level with what was built, each record naming its own unit:

- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-650.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-651.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-652.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-3-deviation-653.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-654.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-10-deviation-655.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-11-deviation-656.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-15-deviation-657.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-658.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-53-deviation-660.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-16-deviation-670.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-16-deviation-680.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the tree as it stands. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line per spec for its whole fold, naming the records folded. The status word, and every criterion's label and number, stay as they are.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the specs of units 3, 8, 10, 11, 15, 16, 38, 46 and 53 only, commit nothing and render no index: the main loop does both.
5. State no bare figure: leave a count or a size out, or pin it on its line.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of a spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
