# Landed runner: what specs 38 and 39 owe over the arms and the reader their parents landed

**Serves:** research TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39
**Caused-by:** TOOL-dFurnishedOrders-38

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 38 and 39 against the tree after units 29, 30 and 34 landed in it and spec 37 was corrected, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-38.md` and `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-39.md` against the code their parents landed, nine rows:

- `arms` (38 goal, S2, S3, section 4 probe, AC1, F3): unit 30 landed the three arms of `tools/unattended/adopt-unattended.test.sh` as `same` calls over a `grep -c` of the rendered Skill, each expecting a zero. No presence `hit` arm is left, so AC1 passes before the unit is built and observes nothing of it.
- `parent-criterion` (38 goal, S3, the edge on unit 37): spec 37 rev-8 rewrote its AC3, which now asks that each printed line is an absence assertion. The clause 38's goal quotes is gone.
- `block` (39 S1, S2, S4, F1, section 4, Inventory, section 10): `run_tree_kill` is already a canonical block of its own, `tools/lib/run_tree_kill.py`, with its own marker stem and carriers in several kits. 39 moves that function inside the new block.
- `runners` (39 goal, section 10): `tools/run-gates/regen.py` is no longer the one file-backed runner; a `TemporaryFile` sink stands in the memory-tree kit, `pass_legs.py`, `handoff.py` and a govkit step too. Name which of them this unit converts, by the reuse rule and the unit's own goal, and which it leaves.
- `reader` (39 S1, S3, AC2): the landed `run_slot_reader` takes `refusal`, `program` and `stdin`, sends that text to its child, and unit 37 adds `env` and `answers`. The block of 39 closes stdin and takes no text. Its answer for an expired bound reads `<script> passed its <bound> s bound`, not the words S3 and AC2 quote.
- `class` (39 S3, AC1): AC1 owes that no call of the roles kit's Python reads its child through a pipe. Spec 37 section 4 "Which calls move" keeps a table of calls that stay outside `run_slot_reader`, and those keep their pipes. Say how each row of that table meets the bound, or why it is outside this unit, by a rule AC1 can observe.
- `posture` (39 goal): the posture read is `lifecycle.py attendance`, not `breakpoints.py list`.
- `regen` (39 S2, AC3): `run_command` starts the resolved bash alone and sets its own environment; its landed return and its callers are read again.
- `versions` (38 and 39, section 4 Rollout): a pass moves no kit version line, since the lander mints them all at the landing.

### Items

1. Check each row against the code at commit `507b3cf9a6` before you edit, with `git show 507b3cf9a6:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item as what is left to build over that commit. An item the landed code already holds keeps its label and says that the pass owes its observation alone.
3. Each criterion is red before its unit is built, or says which held item it observes. For 38 AC1, the arms' own spelling is what S2 changes.
4. Unit TOOL-dFurnishedOrders-37 is building in this same tree, so its uncommitted files are not the landed state: read the code at the commit of item 1, and spec 37 rev-8 for what that unit adds. Where 39 rests on what 37 adds, say so in the item.
5. Read every other claim of the two specs against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg lines, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes.
6. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in that spec's section 8. A pick that would undo a fork of units 29, 30, 34 or 37 yields to that fork.
7. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes.
8. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged; the floor on the converted arms stays unit 42's.
9. The two units are built side by side in separate worktrees, so their write sets share no path but the generated ones.
10. Edit the two spec files only, commit nothing and render no index: the main loop does both.
11. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected in each spec it names or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec but the two.

### Limitations

Items 4 and 10.
