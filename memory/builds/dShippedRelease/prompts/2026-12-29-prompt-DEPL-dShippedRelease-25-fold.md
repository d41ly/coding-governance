# Fold: the spec of unit 25, with its open deviation records

**Serves:** research DEPL-dShippedRelease-25
**Caused-by:** DEPL-dShippedRelease-25

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The fold is owed by the build method after the unit's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-25.md` level with what was built, from these records:

- `memory/builds/dShippedRelease/build/2026-10-30-build-DEPL-dShippedRelease-25-deviation-251.md`
- `memory/builds/dShippedRelease/build/2026-10-30-build-DEPL-dShippedRelease-25-deviation-252.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1094.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1095.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1096.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1097.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1098.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1099.md`
- `memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1100.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: DEPL-dShippedRelease-25"` names it and `git show <commit>:<path>` reads its files. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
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
