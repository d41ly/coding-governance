# Fold: eight closed specs, each with its open deviation records

**Serves:** research TOOL-dFurnishedOrders-57
**Caused-by:** TOOL-dFurnishedOrders-57

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring eight specs under `memory/builds/dFurnishedOrders/spec/` level with what was built, from each record listed here, each naming its own unit:

- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-814.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-17-deviation-870.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-22-deviation-866.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-30-deviation-867.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-31-deviation-868.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-33-deviation-869.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-4-deviation-865.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-863.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-864.md`

One open spec moves beside them. In `memory/builds/dFurnishedOrders/spec/2026-12-22-spec-TOOL-dFurnishedOrders-63.md` the status line's `order 34` becomes `order 31`: the unit shares no file with units 58 and 59 of that step and names no producer, so it runs beside them. It takes its own rev bump and revision-log line, and nothing else in it moves.

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: TOOL-dFurnishedOrders-<n>"` names it and `git show <commit>:<path>` reads its files, since later units change the same ones. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line per spec for its whole fold, naming the records folded. The status word stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Two other writers correct the specs of units 53 to 56 and 58 to 61 beside you. Edit the eight closed specs and the one open spec only, commit nothing and render no index: the main loop does both.
5. The spec of unit 11 stands just under its size warning ceiling: tighten the sentences you touch.
6. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of a spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
