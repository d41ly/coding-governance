# Fold: unit 36's deviation records into its spec

**Serves:** research TOOL-dFurnishedOrders-36
**Caused-by:** TOOL-dFurnishedOrders-36

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The fold is owed by the build method after unit TOOL-dFurnishedOrders-36's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-36.md` level with what was built, from each record listed here:

- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-36-deviation-681.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-36-deviation-682.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-36-deviation-683.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-36-deviation-684.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-36-deviation-685.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the code at commit `b8e3bec62a`; where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status cell stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the one spec file only, commit nothing and render no index: the main loop does both.
5. Units TOOL-dFurnishedOrders-3 and TOOL-dFurnishedOrders-40 are building in worktrees of their own and merge into this tree when they return, so a later file here is not unit 36's state: read unit 36's code with `git show b8e3bec62a:<path>`.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
