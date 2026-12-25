# Fold: unit 18's deviation records into its spec

**Serves:** research TOOL-dFurnishedOrders-18
**Caused-by:** TOOL-dFurnishedOrders-18

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The fold is owed by the build method after unit TOOL-dFurnishedOrders-18's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-18.md` level with what was built, from each record listed here:

- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-831.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-832.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-833.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-834.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-835.md`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-836.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the code at commit `f64c917c92`; where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status cell stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the one spec file only, commit nothing and render no index: the main loop does both.
5. Unit TOOL-dFurnishedOrders-2 is building in this same tree, so its uncommitted files are not unit 18's state: read unit 18's code with `git show f64c917c92:<path>`.
6. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
