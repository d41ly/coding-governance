# Fold: unit 8's deviation records into its spec

**Serves:** research TOOL-dFurnishedOrders-8
**Caused-by:** TOOL-dFurnishedOrders-8

## The brief

### Goal

FOLD: bring `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-8.md` level with what was built, from each record listed here:

- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-613.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-614.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-615.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-616.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-617.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-618.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-619.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-620.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-621.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-8-deviation-622.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the code at commit `6ffdd71fa6`; where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status cell stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

- Edit the one spec file only. Do not commit and render no index: the main loop does both.
- Another pass, unit TOOL-dFurnishedOrders-5, is building in this tree. Its uncommitted files under `tools/` are not yours to read as the state of unit 8: read unit 8's code with `git show 6ffdd71fa6:<path>`.
