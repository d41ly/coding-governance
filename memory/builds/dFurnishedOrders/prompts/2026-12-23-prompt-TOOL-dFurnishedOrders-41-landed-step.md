# Landed step: what specs 41 and 45 owe over the upgrade step their parents built

**Serves:** research TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-45
**Caused-by:** TOOL-dFurnishedOrders-41

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 41 and 45 against `tools/govkit/steps/retired_dispatch_args.py` after units 25, 35, 36, 37, 40, 43 and 44 landed in it, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-41.md` and `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-45.md` against the code their parents landed, eleven rows:

- `root-runs` (41 S1, S3, AC1): the ledgers of units 35 and 36 already record their AC2 from the repository root and name 41 S1 and S3. The four runs exit 0 today. Say what those ledgers still owe and what AC1 observes that a landed unit does not.
- `kit-source` (41 S4, section 4 "The population on this repository after S4"): gov's tool root also holds `tools/lib/` and files at depth 1, none under a directory with a `kit.toml`, so S4 puts them in the scan. Derive again which of them name the harness or spell the per-pass command, and say whether gov's own walk still passes.
- `suites` (41 S4, S8, S9): the suite subtraction reads `kit_homes` alone, so a suite at the tool root itself falls to the kit-file rule today and to the scan after S4.
- `withheld` (41 S8, S9, section 10): `derive_withheld_names` of govkit already reads a kit's `project-owned` includes, and the step subtracts each of them under each home, whatever its name. 41 S8 derives the rows another way and S9 narrows them. Name the one reader that is left, what becomes of the call, and which of its answers S9 drops.
- `homes` (41 S7, S10, S11, the edges on units 40 and 43): `derive_receipt_homes` answers a kit with no gov descriptor with an empty list and raises nothing. Say what S10 has left.
- `tree-home` (41 S6, 45 S1, 45 AC1): the no-receipt branch matches a home to gov's kit by the directory's name, through the `kit_homes` comprehension of `derive_call_sites`.
- `reads` (41 S12, 45 S4, AC7 of 41, AC3 of 45): the population read already runs with every `GIT_` variable dropped, `scan_retired_args` holds the unreadable count, and the memory root is read before the population. 45 S4 asks for the inline leak block instead. Weigh whether that block still buys anything there.
- `search` (41 S5, 45 S7): 41 S5 builds a tracked search inside the step, and 45 S7 moves it into `derive_tool_root` one order later. Unit 45 lands after unit 41, so say whether 41 builds what 45 replaces, or calls the end state at once.
- `unpack` (45 S6, AC5): the step already unpacks the pair `read_shipped_descriptors` returns.
- `deploy` (45 S8, AC7): `load_toml` already refuses bad TOML, and the step turns govkit's `Refusal` into its own exit. Say what shape guard is left.
- `versions` (41 and 45, section 4 Rollout; 41 F5, 45 F4): a pass moves no kit version line, since the lander mints them all at the landing, and the units both forks call unbuilt are built.

### Items

1. Check each row against the code at commit `cd55381a13` before you edit, with `git show cd55381a13:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item of both specs as what is left to build over that commit, 45's over 41 as corrected. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 25, 35, 36, 37, 40, 43 or 44 yields to that fork.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. Unit TOOL-dFurnishedOrders-41 is built side by side with TOOL-dFurnishedOrders-42 in separate worktrees, and TOOL-dFurnishedOrders-45 with TOOL-dFurnishedOrders-46, so no pair shares a write path but the generated ones.
8. A probe runs over a scratch copy under `C:/Temp/claude/s/790062451389/scratchpad`, never over this worktree: check the directory a command writes in before it runs.
9. Edit the two spec files only, commit nothing and render no index: the main loop does both.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 7, 8 and 9.
