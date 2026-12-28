# Fold 3: the spec of unit 10, with the deviation record of the merge that renamed its key

**Serves:** research DEPL-dShippedRelease-10
**Caused-by:** DEPL-dShippedRelease-10

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The fold is owed by the build method after the unit's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-10.md` level with what was built, from these records:

- `memory/builds/dShippedRelease/build/2026-12-28-build-DEPL-dShippedRelease-10-deviation-1083.md`

What the record describes was made at the merge of main `31f432ffd3`, not in a pass of this unit, so read the code there: `tools/govkit/upgrade_steps.py#test_step_owed`, its caller `derive_pending_steps`, and `tools/runtime/kit.toml`.

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the merge commit named above; `git show 31f432ffd3:<path>` reads its files. The Inventory rows and the Migration paragraph both name the old key and the old function. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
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
