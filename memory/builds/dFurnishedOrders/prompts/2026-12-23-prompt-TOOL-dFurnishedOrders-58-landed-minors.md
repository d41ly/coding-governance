# Landed minors: what specs 58, 60 and 61 owe over units 47 to 52 as built

**Serves:** research TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61
**Caused-by:** TOOL-dFurnishedOrders-52

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 58, 60 and 61 against `tools/govkit/`, `tools/run-gates/`, `tools/roles/`, `tools/memory-tree/` and this build's ledgers after units 47 to 52 landed there, and found the rows below.

## The brief

### Goal

Correct the specs of TOOL-dFurnishedOrders-58, TOOL-dFurnishedOrders-60 and TOOL-dFurnishedOrders-61 under `memory/builds/dFurnishedOrders/spec/` against the code at commit `27ef06cc6e`, ten rows:

- `audited` (all three): most items correct a criterion of units 50 to 57 as those specs stood when they were audited. Specs 50 to 52 and 57 have been restated and built since, and spec 58 is restated here. Read each item against the text and ledger that stand now, and say whether the fault it names is still there. An AMENDED answer is owed only where a landed criterion reads false.
- `arm` (58 S16, 60 S1 to S3, 61 S7 to S10 and S18 to S20): no `check_selftest_guard_coverage` exists and no arm loads the spec-token checker, by fork F5 of spec 52. The arm is `check_selftest_guard_inputs`, over `derive_apply_inputs`, `derive_guard_misses` and `derive_glob_rows`, with the runner's own `check_guard_trips` in `tools/run-gates/precommit.py`.
- `row` (58 S17, S24, S25; 60 S9, S10, S23, S24; 61 S1 to S4 and S14): the guard row for `check-spec-tokens.py` was owed because the arm would load that file. It does not. Say whether the row is still owed, and settle each item that reads or prices it by that answer. The rows of unit 48 landed in unit 50's commit with their waiver rows.
- `reach` (58 S24; 60 S4 to S9; 61 S1 to S3): unit 57 is closed, its reach read by the checker's own lines, with the results of the main loop's runs in its ledger. A widened waiver row holds its record's name in the reason column and no prose, by its deviation 863.
- `probe` (58 S1 to S6; 60 S11, S17): the interrupt case is unit 51's with unit 52's record of the kill path. The case holds the runner's own `Popen`, reads liveness by `poll()` and ends the child through that handle, so no pid number is ever read for a creation time or killed.
- `deploy` (58 S18; 60 S14, S15; 61 S10, S11 and the items on deploy keys): `target_context` stands in `tools/govkit/upgrade_steps.py` and refuses the shapes units 45, 48 and 52 name. Say which keys and shapes are still read with no refusal, and whether one check at the load is what is left.
- `receipt` (58 S19 to S21; 60 S16): unit 52 built `read_receipt_lines` by its fork F10 and `read_emit_problems`. Say whether a problem that spans lines is still possible, and what the reader does with it.
- `budget` (58 S7, S8; 60 S17, S22, S23; 61 S5, S6): the budget rows of `tools/run-gates/selftest-budgets.txt` are priced by units 47, 49 and 52, and the roles row names its own reading command.
- `predicate` (58 S9 to S15; 60 S12, S13, S18 to S21): unit 52's ledger answers the reads of S19, S21, S24 and S26 of its spec. Lifting one shared predicate out of `read_first_passes` may still be left: check it, and its callers.
- `claims` (all three: goal, Edges, section 4, Files touched, section 7, section 10): the lander mints every kit version, so a pass moves none. The units these specs call unbuilt are built. Every line citation becomes a symbol.

### Items

1. Check each row against the code at commit `27ef06cc6e` before you edit, with `git show 27ef06cc6e:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item as what is left to build over that commit. An item the landed code already holds, or whose fault is gone, keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 41 to 52 yields to that fork. Where two of the three would build or observe the same thing, one spec owns it and the other says which.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. A second writer corrects the specs of units 53 to 56 and 59 beside you, over the same arm. Edit none of those five. State what an item needs of them over the landed functions, and never over text they may be changing.
8. No spec declares the `build/` directory whole; each names its own ledger, and every other ledger it amends by file name.
9. A probe runs over a scratch copy under `C:/Temp/claude/s/790062451389/scratchpad`, never over this worktree: check the directory a command writes in before it runs. The machine is loaded by other sessions, so a command takes many times its usual wall clock: give it a long bound, and run no whole-tree check twice.
10. Edit the three spec files only, commit nothing and render no index: the main loop does both. Keep each under the size warning ceiling.
11. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, every scope item of the three specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 7, 9 and 10.
