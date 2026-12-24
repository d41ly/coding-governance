# Fold: the closed specs of units 6, 17, 72 and 73, each with its open deviation records

**Serves:** research TOOL-dFurnishedOrders-73
**Caused-by:** TOOL-dFurnishedOrders-73

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring the specs these records name under `memory/builds/dFurnishedOrders/spec/` level with what was built, each record's `Departs from` naming the unit whose spec it goes into:

- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-880.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-881.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-73-deviation-881.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-73-deviation-882.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-73-deviation-883.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-73-deviation-884.md`

Records 883 and 884 of unit 73 go into the specs of units 6 and 17. `2026-12-24-build-TOOL-dFurnishedOrders-73-deviation-880.md` departs from another build's unit and is not folded.

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: TOOL-dFurnishedOrders-<n>"` names it and `git show <commit>:<path>` reads its files, since later units change the same ones. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line per spec for its whole fold, naming the records folded. The status word, and every criterion's label and number, stay as they are.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the specs those records name only, commit nothing and render no index: the main loop does both.
5. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of a spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
