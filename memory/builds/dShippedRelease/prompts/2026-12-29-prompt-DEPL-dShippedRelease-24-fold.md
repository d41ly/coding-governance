# Fold: the spec of unit 24, with its open deviation records

**Serves:** research DEPL-dShippedRelease-24
**Caused-by:** DEPL-dShippedRelease-24

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The fold is owed by the build method after the unit's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-24.md` level with what was built, from these records:

- `memory/builds/dShippedRelease/build/2026-10-30-build-DEPL-dShippedRelease-24-deviation-241.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1200.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1201.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1202.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1203.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1204.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1205.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1206.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1207.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: DEPL-dShippedRelease-24"` names it and `git show <commit>:<path>` reads its files. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status word, and every criterion's label and number, stay as they are.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit that one spec only, commit nothing and render no index: the main loop does both.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Item 4. A spec states no bare figure without a pin.
