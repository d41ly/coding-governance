# Reuse scout — dSettledFork

**Serves:** research TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6
**Caused-by:** TOOL-dSettledFork-1

The scout's return over the specs' reuse audits, extracted from its transcript by script; one phrase naming a spec by its id, not its number.

outcome: seam

## Matches

Root for every path: `C:/projects/coding-governance/.claude/worktrees/sad-bardeen-c36b89/`. There is one line per behaviour, in the population's order.

- `tools/unattended/unattended.sh#park` — the parked-row writer and its readers (unit 1) — Extend `#verb_park`, which composes the tail and appends through `#park`. The driver's readers are `#measure_owed_parked` (count) and `#print_pick_lines` (picks), both over the one awk parser `AWK_DECISION_TAIL`. A later caller, such as unit 4's OWED row, calls `#park` and never appends a row itself.
- `tools/loop/position.py#read_open_decisions` — the position engine's decision reader (units 1 and 2) — Extend in place. It feeds `#derive_interrupts`, `#derive_held_units` and `#derive_answer`. Unit 2 exposes it as `--open-decisions` and reaches it through `tools/unattended/unattended.sh#run_loop_verb`, so `#run_handoff` check 91 does not need its own definition of "open".
- `tools/hooks/scratch-guard.js#readRedLane` — the red-fix lane reader (unit 3) — One reading over `#readOpenReds` and `#checkRedLane`, called by both `#checkRouted` and `#checkFreeRoutes`. Another arm adds a call, not a second ledger read.
- `tools/unattended/unattended.sh#check_red_fixes_seen` — the close's red-fix check (unit 4) — Change its verdict in place over `tools/memory-tree/build_records.py#check_red_fix_seen`. Carry the reading to `#verb_close`'s two write sites the way `GG_RUN_FACT` and `GG_INH_FACT` are carried, and write the row through `#park`.
- `tools/unattended/gate-guard.js#writeTouchedSuiteGrants` — gate-guard's suite grant (unit 5) — Hand it one more suite word, resolved from `--pay-leg --leg` through `#readSuiteLegs`. Its ownership, touched-kit and authority checks stay as they are.
- `tools/run-gates/run-gates.sh` (the block headed "THE LEDGER") — the gate ledger writer (unit 5) — none-fits as a call: the only production writer is inline code that merges a whole run's rows. Reuse its nine-field grammar, its carry-forward merge and its staged rename through `derive_temp_path`, held by the parity arm the spec declares.

**Index:** 3906a2af

seam: tools/unattended/unattended.sh

evidence:

### Rows (`<member id> · <evidence of search> · <verdict> · <one-line reason>`)

1. parked-row writer and its readers · listed every `park` call and every `decision · item` read in `tools/unattended`, `tools/loop`, `tools/runlog`, and the park-kind sets in `tools/drift-audit`; read `#park`, `#verb_park`, `#measure_owed_parked`, `#print_pick_lines` · seam · one append function, and the tail extends the existing line-final reason field.
2. position engine's decision reader · read `position.py#read_open_decisions`, `#derive_held_units`, `#derive_interrupts`, `#derive_answer`, and `unattended.sh#run_loop_verb` and `#run_handoff` · seam · one function answers "open"; the driver has the launcher to ask it.
3. red-fix lane reader · searched `tools/` for the lane and ledger readers; read `#readOpenReds`, `#checkRedLane`, `#readRedLane`, `#checkFreeRoutes` · seam · the reading was lifted out of `checkRouted` and both arms call it, so it is not a copy.
4. close's red-fix check · read `#check_red_fixes_seen`, `#print_red_fixes_seen`, `#verb_close`'s write sites and `build_records.py#check_red_fix_seen` · seam · the per-record state and its `held` or `bar` column already exist, so only the verdict and the row are new.
5. gate-guard's suite grant · searched every `suite-grants` reader and writer; read `#readSuiteLegs`, `#writeTouchedSuiteGrants`, `#readGrantAuthority`, `#writeSuiteGrant` · seam · the grant path already takes a list of suite words.
6. gate ledger writer · searched every `gate-ledger` mention in `tools/` and `.githooks/`; read the runner's merge block, `build_records.py#read_ledger_row`, and the README section and docstring of the pass-leg files · none-fits · no callable writes one leg's row, though the grammar and the merge are reusable.

### State of the tree
- I read HEAD `3906a2af`; the specs cite base `21816741`.
- Units 1 and 3 are CLOSED and their code is present. Unit 2 is INPROGRESS; units 4, 5 and 6 are OPEN.
- These planned names do not exist yet: `check_open_decision`, `check_hold_decision`, `--open-decisions`, `write_red_fix_rows`, `read_red_fixes_seen`, `run_leg_payment`, `write_ledger_row`, `landing_run.py`. For units 2, 4, 5 and 6 the lines above say what should be extended, not what was.

### Section 10 audits against the code
- **Unit 1: agrees.** It reads the row's tail in two languages: `AWK_DECISION_TAIL` in the driver and `#parse_decision_tail` in `position.py`. The spec of TOOL-dSettledFork-1 records the driver reading the run-state file alone, so a pick the owner overruled still counts as settled there. Two other row readers were left alone on purpose (spec 1, section 3): `tools/drift-audit/drift_report.py#_derive_run_subclass` and `tools/runlog/model.py#derive_merged_subclass` still label a last `decision` row `surfaced-park`, picked or not.
- **Unit 2: agrees.** Check 91 in `#run_handoff` is still a bare grep for any `decision` row, so today it also admits a picked one. A fix that parses the tail in shell instead of calling the engine would be a copy.
- **Unit 3: agrees.** `#readGeneratedIndexes` is new. It re-reads in JavaScript the `[[generated]]` rows that `tools/unattended/lib-unattended.sh#resolve_generated_indexes` reads in shell. Its comment names that twin. This is a parallel reader, not a call.
- **Unit 4: agrees.** It rejects `#check_row_recorded` for a stated reason: that function matches any standing row, and the unit needs the last one.
- **Unit 5: agrees that no writer fits.** Two points for the closing review:
  - Section 10 does not name the closest alternative, the bar runner over a one-row manifest. Fork F1 does weigh and reject it, because the runner holds such a leg back and leaves a verdict file. That route already exists as the `GATE_LEGS` seam in `memory/map/features/run-gates.md` and is used by `tools/run-gates/pass-legs.sh`.
  - `write_ledger_row` will be a second writer of one row, where the charter asks for a factory at the second instance. Spec 5 says so, puts `run-gates.sh` out of scope, and relies on a field-count parity arm. As described, that arm compares the number of fields, not their order or meaning.
  - Already in the tree, not this build's doing: `gate-guard.js#writeSuiteGrant` and `scratch-guard.js#writeSuiteGrant` both append the same grant line. Unit 5 should call these two and add no third.
- **Unit 6: not in the six behaviours, so it has no row.** Its audit names `fix_keeps.py` only for `resolve_bash_py`. The same file holds closer fixture code it does not mention: `#write_fixture_repo` (throwaway repository, bare remote, kit copy, `unit` branch), `#run_plant_driver` (one bounded driver call in a cleaned environment) and `#run_fixture_git`. The closing review should check `landing_run.py` against these for copying.

### House index
- `house_index.py` ran and I read its printed output, with long lines cut. It has no entry naming any of the six behaviours. Its printed lists are truncated, and it reports no reuse entries and no conf listings. The seams above come from direct search and reading the code.

### Not checked
- I did not rerun the specs' recall queries, so the owning records they cite are unverified.
- I ran no gate, suite or fixture. Every claim about behaviour comes from reading the code.
