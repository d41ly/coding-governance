# Landed minors: what specs 52 and 57 owe over units 47 to 50 as built

**Serves:** research TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-57
**Caused-by:** TOOL-dFurnishedOrders-50

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 52 and 57 against `tools/govkit/`, `tools/run-gates/`, `tools/roles/` and this build's ledgers after units 47 to 50 landed there, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-52.md` and `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-57.md` against the code units 47 to 50 landed, thirteen rows:

- `price` (52 S1, S3, S4, AC1, F2, section 4 "The two budget rows"): the `govkit selftest` row holds unit 47's price and no price for the runs units 48 and 50 added. Read those runs from the suite, not from unit 48's criteria: `check_retired_args_step` and `check_receipt_home_parity` hold them. Say what `u` is made of by that reading, that the two readings of `apply --all` a pass of this build took on a loaded machine lie well over the figure S3 pins, and that a second `apply --all` is priced only where the suite runs one.
- `ledgers` (52 S5, S6, S7, S11, S19, S21, S24, S26, AC2, AC9, AC13, AC15): the ledgers of units 43, 47, 48 and 49 are written, and so is the run's `dispatch` row of unit 48. Read each one these items grade. Say which item it already answers as written, which the pass still observes, and for which a landed criterion no longer reads true, the one case where an AMENDED answer is owed.
- `parse` (52 S8 to S11, AC3): `scan_apply_outcome` still holds the parse inline. State what moves, and what `read_emit_problems` answers for a problem that quotes no entry.
- `receipt` (52 S22, S23, AC12): that function asks for a line that opens `govkit apply — [` and holds `/RECEIPT]`, while the two other arms look for the needle in whole stdout or by line. S22 as authored would loosen the first. Decide by the M3 rung order one helper that keeps the stricter reading, and state its callers.
- `roles-row` (52 S12, S13, S14, S25, AC4, AC14, section 4): unit 49 wrote the reading command and its pricing rule, `max(60, ceil(1.5 * R))` with no `S` added at the first reading of a suite that holds the arms. No reading exists, so the opening S25 asks for would name readings of an older suite. Say what is held, and settle S25 against the `CONDS` shapes of `tools/run-gates/run-selftests.sh` without a row that claims a reading nobody took.
- `interrupt` (52 S15, S20, AC5, AC10): the case of arm 75 prints `DEAD PROBE: stub never started` already, after the full wait of its patched first call. Unit 51, built before this one, adds the names of two more failures and changes nothing else. State S15 and S20 over that case: what records that the kill path returned and reached the landed wait, and where the first call stops early for a child that has ended.
- `covered` (52 S16, AC6, New arm, the Edges to units 50, 53, 54, 55 and 56): no `check_selftest_guard_coverage` exists. The required set is `derive_apply_inputs`, and `derive_guard_misses` decides coverage inside `check_selftest_guard_inputs`, over the literal joins and the loaded modules too. That function already tests each path with `check_guard_trips` of `tools/run-gates/precommit.py`, the runner's own match, so no hand-rolled rule is left and the slashless row may be held. Say what S16 still has to build, the glob row among it, and whether a route through `--legs-for` buys anything over the runner's match.
- `fixtures` (52 S17, AC7): read the receipt fixtures of unit 43's cases in `check_retired_args_step` against `derive_receipt_homes` as landed, and say whether a `source` field is still missing from any.
- `boundary` (52 S18, AC8, section 4 Rollout, Files touched): `target_context` lives in `tools/govkit/upgrade_steps.py`, and unit 48 added the refusal of a non-string `prefix`. What is left is the other key of `PER_KIT_PATH_TOKENS`, an empty value, and a non-string value under `[answers]` or a kit's table, which are skipped today. Read whether gov's own `.governance` descriptor or a landed fixture holds a list, a number or a boolean there before you refuse one, and narrow the refusal to values that reach a token.
- `prefix-name` (52 S18): `load_toml` or `target_context` refuses a non-string `prefix` taken from the receipt by naming `deploy.toml`. Say whether S18 names the file the value came from, or leave it out with its reason.
- `reach` (57 S1 to S5, AC1 to AC3, F2, the table of section 4): unit 50 read its reach from the whole-tree checker, widened its rows in `2026-12-23-build-TOOL-dFurnishedOrders-50-widen-63.md` and filed asks TOOL-dFurnishedOrders-68 and TOOL-dFurnishedOrders-69. S5's first branch is the one that ran, so the pass owes its observations alone. Say so per item, drop the dated table as the authority, and drop the deviation record and its number from S4 and Files touched where no count rises.
- `role` (57 S1, AC1, AC2; 52 where it runs the checker whole): `gov-builder` is refused a whole-tree run of `tools/check-spec-tokens.py`, so the main loop takes it over the pass's commit and hands the lines over, as unit 50 S3 states.
- `claims` (both, Edges, section 4, Files touched, section 7, section 10; 52 F4): the lander mints every kit version, so a pass moves none. The units these specs call unbuilt are built, unit 51 excepted. Every line citation becomes a symbol.

### Items

1. Check each row against the code at commit `ec8714d53a` before you edit, with `git show ec8714d53a:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item of both specs as what is left to build over that commit. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 41 to 51 yields to that fork.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. The two units are built side by side in separate worktrees, so they share no write path but the generated ones, and neither declares the `build/` directory whole.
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
