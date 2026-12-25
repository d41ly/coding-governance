# Fold: the closed specs of units 60 and 61, each with its open deviation records

**Serves:** research TOOL-dFurnishedOrders-61
**Caused-by:** TOOL-dFurnishedOrders-61

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring the specs these records name under `memory/builds/dFurnishedOrders/spec/` level with what was built, each record naming its own unit:

- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-876.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-877.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-878.md`
- `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-879.md`

Record 876 replaces `2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-874.md`, which the last fold refused and nothing folds.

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
