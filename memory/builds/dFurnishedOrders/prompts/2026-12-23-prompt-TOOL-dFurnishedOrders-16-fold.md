# Fold: unit 16's deviation records into its spec

**Serves:** research TOOL-dFurnishedOrders-16
**Caused-by:** TOOL-dFurnishedOrders-16

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The fold is owed by the build method after unit TOOL-dFurnishedOrders-16's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-16.md` level with what was built, from each record listed here:

- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-842.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-843.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-844.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-845.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-846.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-16-deviation-847.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the code at commit `7472e071f8`; where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status cell stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the one spec file only, commit nothing and render no index: the main loop does both.
5. Unit TOOL-dFurnishedOrders-26 is building in this same tree, so its uncommitted files are not unit 16's state: read unit 16's code with `git show 7472e071f8:<path>`.
6. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
