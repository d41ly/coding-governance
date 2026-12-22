# Fold: unit 11's deviation records into its spec

**Serves:** research TOOL-dFurnishedOrders-11
**Caused-by:** TOOL-dFurnishedOrders-11

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The fold is owed by the build method after unit TOOL-dFurnishedOrders-11's pass.

## The brief

### Goal

FOLD: bring `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-11.md` level with what was built, from each record listed here:

- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-794.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-795.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-796.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-797.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-798.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-799.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-800.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-801.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-802.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-803.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-804.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-805.md`
- `memory/builds/dFurnishedOrders/build/2026-12-22-build-TOOL-dFurnishedOrders-11-deviation-806.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the code at commit `e5bc85ee41`; where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line for the whole fold, naming the records folded. The status cell stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the one spec file only, commit nothing and render no index: the main loop does both.
5. Unit TOOL-dFurnishedOrders-12 is building in this same tree, so its uncommitted files are not unit 11's state: read unit 11's code with `git show e5bc85ee41:<path>`.
6. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.
7. Records 795 and 805 name one change, the pinned heading order: 805 corrects 795, whose `After` no longer holds. Fold the two together to the `After` of 805, and count 795 as folded, not refused.

### Acceptance

Every listed record is folded or returned under `refused`, and no section of the spec still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record names.

### Limitations

Items 4 and 5.
