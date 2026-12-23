# Landed minors: what specs 29 and 30 still owe over the code their sixteen parents left

**Serves:** research TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30
**Caused-by:** TOOL-dFurnishedOrders-29

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 29 and 30 against the tree after their parent units landed in it, and found the rows below.

## The brief

### Goal

Correct the specs of the two units that close the audit's minor findings, `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md` and `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-30.md`, against the code their parents landed, nine rows:

- `item-states` (29 S1 to S32, 30 S1 to S10): each scope item states the built tree's end state, and the parents were unbuilt when it was written. For each item, say whether the landed code already holds it, holds part of it or holds none, and state the part left to build. An item already held keeps its label and says the pass owes its observation alone, as 29 S30 does.
- `reader` (29 S10, S24, F1, Inventory, AC8, AC17): `tools/roles/roles_lib.py#run_slot_reader` and `tools/roles/handoff.py#read_item_seed` landed with unit 11 and are not minted here. The reader takes `refusal`, `program` and `stdin` too, and each caller passes a bound of its own. The house-index, map, problems and bundle reads run past the default S24 gives, so that default would expire them. Some slot subprocesses still run outside the reader, under `CHECKER_BOUND_S` or `ITEM_MATRIX_BOUND_S`: name each, and say which S24 moves.
- `symbol-anchor` (29 S21, AC11): the refusal worded `dTotalRecall's code record has not landed` is false, since `code_record.py` is in the tree and unit 17 reads it.
- `signature` (29 S29, AC20): the landed `derive_attended` takes `session`, `build` and `since`. Unit 28 gives its turn half an `except` and a bound of its own before unit 29 builds.
- `retired-keys` (30 S1, S2, AC1): `tools/workflows/unattended-unit.js` already refuses both retired keys before any spawn, naming their steps, and its machinery for the second key is gone.
- `cold-carriers` (30 S3, section 4 "S3's carriers", AC2): the harness's prompts now live in its table of texts, unit 5 landed part of the withholding, and none of the five cited lines is where the table says. Find every text and every composed line that still tells a cold run to read the author's commit messages, or says the lenses had them.
- `skill-room` (30 S5, AC4, F3): unit 16 already paid for its line by its own trim, and the row of `tools/template-size-limits.txt` for the rendered Skill was raised since. The ceiling AC4 states is not the row's.
- `card-cell` (30 S6 to S8, AC5, AC6): the card's own words for the absent renderer are in `CARD_MAP_ABSENT` of `skills/session-kickoff/manifest-check.sh`, and `check_card_map` lifts the cell there. State S6 to S8 over that function as landed.
- `versions` (29 and 30, section 4 Rollout): a pass moves no kit version line, since the lander mints them all at the landing.

### Items

1. Check each row against the code at commit `02ecf7d9f0` before you edit, with `git show 02ecf7d9f0:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. For `item-states`, read the landed code each item names, one item at a time, and write what is left in that item. Where an acceptance criterion observes a state that already holds, keep the criterion and say in it that it holds at that commit.
3. For `reader`, extend `run_slot_reader` and mint no second reader. State the bound of each read that moves under it, and leave the landed bounds as they are.
4. For `symbol-anchor`, decide by the build method's M3 rung order whether a symbol anchor resolves through unit 17's reader or stays refused, and reword the refusal to a true cause where it stays.
5. For `skill-room`, state what is left of S5 when the render already fits its row. Read the ceiling from the row and quote no number for it.
6. Read every other claim of the two specs against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the `New arm:` lines and section 10. Cite by symbol, not by line.
7. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in that spec's section 8.
8. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes.
9. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay.
10. Edit the two spec files only, commit nothing and render no index: the main loop does both. Keep spec 29 under the size ceiling the spec-token check warns at.
11. Units TOOL-dFurnishedOrders-27 and TOOL-dFurnishedOrders-28 build in this same tree, so their uncommitted files are not the landed state: read the code at the commit of item 1, and their specs for what they add.
12. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected in each spec it names or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec but the two.

### Limitations

Items 10 and 11.
