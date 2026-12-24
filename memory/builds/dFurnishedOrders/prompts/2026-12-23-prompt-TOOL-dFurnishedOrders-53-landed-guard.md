# Landed guard arm: what specs 53 to 56 and 59 owe over unit 52 as built

**Serves:** research TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-59
**Caused-by:** TOOL-dFurnishedOrders-52

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 53 to 56 and 59 against the guard arm of `tools/govkit/selftest.py` after unit 52 landed there, and found the rows below.

## The brief

### Goal

Correct the specs of TOOL-dFurnishedOrders-53, TOOL-dFurnishedOrders-54, TOOL-dFurnishedOrders-55, TOOL-dFurnishedOrders-56 and TOOL-dFurnishedOrders-59 under `memory/builds/dFurnishedOrders/spec/` against the code at commit `27ef06cc6e`, eight rows:

- `arm` (all five): no `check_selftest_guard_coverage` exists. The arm is `check_selftest_guard_inputs`, and `derive_guard_misses(inputs, guard)` decides coverage with `derive_trigger` and `check_guard_trips` of `tools/run-gates/precommit.py`. It loads no spec-token checker and runs no `--legs-for`, by fork F5 of spec 52. State every claim over those functions.
- `one-way` (53 S1 to S3, AC1, AC2): the runner's `check_guard_trips` answers for a path equal to the guard or under it, and never for a guard below the path. The symmetric branch the finding names is in the function of the same name in `tools/memory-tree/design_lib.py`, which this arm does not read. Say whether anything is left to build, and what proves the rule stays one-way.
- `handed` (54 S1, S2, AC1, AC2): `derive_guard_misses` grades the list it is handed. It skips an input that names nothing under gov's root, so an untracked path that exists is graded and one that does not exist is not. Say what is held, and whether AC2's case still has a subject.
- `checker` (54 S3, AC3, F1): no checker is loaded, so nothing can fail to load. Settle the item without adding a load for it to guard.
- `glob` (55 S1 to S3, AC1, AC2): unit 52 built `derive_glob_rows` over the standard library's `glob.has_magic` by its fork F6, and the arm prints each such row as unevaluated. Say what is left, the count on the coverage line among it, and whether that count is worth a changed line.
- `source` (56 S1 to S3, AC1, AC2): the finding is that a verdict alone cannot show which manifest was read. The function now takes the guard as an argument, and the landed `[dFO-48 AC6]` cases cut one row each and name the one path lost. Say whether a returned map from path to covering row still proves anything those cases do not, and settle S1 by that answer.
- `fixture` (59 S1 to S5, AC1 to AC3): the staged break of S4 takes out an `rstrip` the arm does not have, and S2's second fact asserts the symmetric rule of the other function. Restate the planted row, the filter and the break over the runner's match, so that the case reds when the arm is given a rule that lets a row below a home cover it.
- `claims` (all five: goal, Edges, section 4, Files touched, section 7, section 10): the lander mints every kit version, so a pass moves none. The units these specs call unbuilt are built. Every line citation becomes a symbol.

### Items

1. Check each row against the code at commit `27ef06cc6e` before you edit, with `git show 27ef06cc6e:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item as what is left to build over that commit. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 41 to 52 yields to that fork. Where two of the five would build the same case, one spec owns it and the other says which.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. A second writer corrects the specs of units 58, 60 and 61 beside you, and you edit none of those three. A pass with nothing to build writes its own ledger and spec alone, so its Files touched names no product path and it can run beside its siblings. No spec declares the `build/` directory whole; each names its own ledger.
8. A probe runs over a scratch copy under `C:/Temp/claude/s/790062451389/scratchpad`, never over this worktree: check the directory a command writes in before it runs. The machine is loaded by other sessions, so give a command a long bound, and run no whole-tree check twice.
9. Edit the five spec files only, commit nothing and render no index: the main loop does both.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, every scope item of the five specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 7, 8 and 9.
