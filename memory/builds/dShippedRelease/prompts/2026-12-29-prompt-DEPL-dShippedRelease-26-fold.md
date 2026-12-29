# Fold: the spec of unit 26, with its open deviation records

**Serves:** research DEPL-dShippedRelease-26
**Caused-by:** DEPL-dShippedRelease-26

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The fold is owed by the build method after the unit's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-26.md` level with what was built, from these records:

- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1222.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1223.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1224.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1225.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1226.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1227.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1228.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1229.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-26-deviation-1230.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: DEPL-dShippedRelease-26"` names it and `git show <commit>:<path>` reads its files. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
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
