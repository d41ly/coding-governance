# Landed step, arms and budget: what specs 48 and 49 owe over units 41 to 47 as built

**Serves:** research TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49
**Caused-by:** TOOL-dFurnishedOrders-45

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 48 and 49 against `tools/govkit/`, `tools/run-gates/` and `tools/roles/` after units 41 to 47 landed there, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-48.md` and `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-49.md` against the code and specs their parents landed, fourteen rows:

- `stamp` (48 S1 to S3, AC1, AC2): unit 46's stamp item was restated and its pass bundled a re-stamp. Read that item, its ledger line and unit 42 S3, and say what 48's three items still owe at the pass and what is the close's alone.
- `none-answer` (48 S4, S5, AC3): `derive_tool_root(tracked=True)` already answers `None` on no copy and refuses on two, and the step already falls through or exits on them (unit 41 S5, S6).
- `strip` (48 S6 to S9, AC4, F3): the step's `main` already deletes every `GIT_` variable from its own environment before it reads the target (unit 45 S4), and `derive_tool_root` holds no cache now. Say which of S9's two fixtures the arm `check_retired_args_step` lacks.
- `dead-probe` (48 S10 to S13, AC5): unit 44's arm is `check_receipt_home_parity` over `scan_home_parity`, and unit 47 put the apply outcome in `scan_apply_outcome`. Read what each clause prints today and what a case of S11 still lacks.
- `guard` (48 S14 to S18, AC6, F2): `tools/run-gates/leg_factory.py` is built, so the hand-edit fallback goes. `check_selftest_guard_inputs` with `derive_guard_misses` already grades the guard, and unit 46 S8 added eleven rows to the `[[exempt_leg]]` row. Say what of S16's function is left over them, by extension and never beside them.
- `unpack` (48 S19, S20, AC7): the step reads `descs[eid]`, and unit 45 AC5 observes the shape with a grep. Say whether an `ast` walk still catches a misuse that grep cannot, and drop what it does not.
- `synthesized` (48 S21, AC8): live. The scan line names `no gov descriptor: (govkit)` over a real receipt.
- `receipt-homes` (48 S22, AC9): `derive_receipt_homes` takes gov's root, the target, the receipt and the deploy answers, and unit 41 added `derive_withheld_suites`. Restate S22 over those two as built.
- `red-first` (48 S23, S24, AC10, AC11): name the arms by the functions that landed.
- `boundary` (48 S25, S26, AC12): `target_context` lives in `tools/govkit/upgrade_steps.py`, not in `govkit.py`, and unit 45 S8 already refuses a `kit` or `kit.<eid>` that is no table. Say which shapes still raise, and whether the step's own exit already covers S26.
- `write-set` (49 S1, S2, AC1, AC2): unit 45 wrote the step, `tools/govkit/upgrade_steps.py` and `tools/govkit/selftest.py`. Unit 46's `dispatch` row is recorded. Check AC2's pattern against the form of that row.
- `budget` (49 S3 to S5, AC3, AC4, F2, the row sketch of section 4): the `roles adopter self-test` row has been re-priced since, and unit 46 S4 now states a proxy with no retained reading. Say what bound and what note are left for 49 to write, and never a figure nobody has measured.
- `interrupt` (49 S6, AC5): unit 46 AC17 and its arm as built. Say what readiness marker is there already.
- `claims` (both, section 4 Migration, Rollout, Files touched; 48 F6, 49 F4): the lander mints every kit version, so a pass moves none. The units both forks call unbuilt are built. 48's Files touched omits `tools/govkit/upgrade_steps.py`. A demand that a built unit's ledger answer a criterion AMENDED names an edit this pass makes: keep it only where that criterion no longer reads true. Every line citation becomes a symbol.

### Items

1. Check each row against the code at commit `a8c03114cd` before you edit, with `git show a8c03114cd:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item of both specs as what is left to build over that commit. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 41 to 47 yields to that fork.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. The two units are built side by side in separate worktrees, so they share no write path but the generated ones.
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
