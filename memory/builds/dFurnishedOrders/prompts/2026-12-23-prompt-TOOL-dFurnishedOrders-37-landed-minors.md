# Landed minors: what spec 37 still owes over the parents built before it

**Serves:** research TOOL-dFurnishedOrders-37
**Caused-by:** TOOL-dFurnishedOrders-37

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 37 against the tree after units 16, 19 and 22 to 33 landed in it, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-37.md` against the code its parents landed, eleven rows:

- `door` (S20, S22, AC12, the edge on unit 27, section 10): the helper is named `read_owner_door`; the landed name is `read_owner_question`, in `tools/unattended/unattended.sh`. S20 says both callers, and the driver has four call sites. The helper already answers a refusal of its own, so S20 states what is left of the failed-door outcome over it.
- `turns` (S1, S10, S19, section 4 "The `turns` read", AC1): `runlog.py turns` and `derive_attended` are landed, with a stderr line for an absent transcript, a grammar check, an unparsed count and `transcripts` last in the signature. Say which part of each item the landed code holds, and settle the exit code and the `untimed` line against it.
- `runner` (S12, S26, AC8): unit 29 landed `run_slot_reader` with `bound` a required argument, and its F1 picked that each caller keeps its own bound constant. S12 assumes one default bound and one constant, and gives the posture read ten seconds, which unit 34 F1 replaces by keeping `ATTENDANCE_BOUND`.
- `class` (S26, AC8): AC8 owes that `run_slot_reader` holds the only subprocess call of the roles kit's Python. At the commit of item 1 `handoff.py`, `check_roles.py` and `render_agents.py` hold many more, among them ones that send input, draw on a budget or parse an exit code the slot reader folds into a cause. Say which of them S26 moves and which stay, by a rule the criterion can observe.
- `map-bound` (S13, S14, S15, S16, AC9, AC10): unit 30 landed the renderer's first run under `CARD_LOAD_BOUND` through `run_verb_bounded`, and its own state for a failed run. `CARD_MAP_BOUND` is taken: it bounds the instruction map. S15's one-process rule stands against that landed first run, so state what changes.
- `spelling` (S21, AC10): unit 30 respelled the state in the kickoff script, its suite and `help/orientation-card.md`; `help/roles.md` keeps the old spelling, which is left to this unit.
- `stamp` (S17, section 4 "Why one unit" Clause 1, the edge on unit 30, AC11): unit 30 re-stamped the kickoff manifest in its own commit, because the pre-commit ratchet refuses a watched edit with no re-stamp (`2026-12-23-build-TOOL-dFurnishedOrders-30-deviation-852`). S17 says this unit re-stamps once for both, and that units 29 and 30 answer it in their ledgers.
- `legs` (S17, S24, AC13): S17 expects a `tools/gate-legs.json` render from unit 29, which its spec no longer makes.
- `agent-cap` (S24, AC13): `tools/hooks/agent-cap.js` is not in the tree. Name the file that holds what `answered-calls.js` reads now, and derive the guard from that.
- `loads` (S2, S3, AC2): unit 29 F7 keeps seven in-process imports of sibling kits' modules. S2's grep would print at least the loop kit's import, and AC2 owes that it prints nothing. The insert counts pinned at an older commit are read again.
- `versions` (section 4 Rollout): a pass moves no kit version line, since the lander mints them all at the landing.

### Items

1. Check each row against the code at commit `94198e3ffe` before you edit, with `git show 94198e3ffe:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item S1 to S37 as what is left to build over that commit, the ones no row names included: `tools/govkit/steps/retired_dispatch_args.py`, `loadRoleIndex`, both `FACT_RE` copies, the shared `allOf` member and the cold carriers among them. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 29, 30, 33 or 34 yields to that fork.
5. A held item is shorter than an unbuilt one, so the corrected spec ends under 49152 bytes, its size warning. Cut the text of held items and closed forks before anything a builder reads.
6. One rev bump and one revision-log line. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes.
7. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
8. Edit the one spec file only, commit nothing and render no index: the main loop does both.
9. Unit TOOL-dFurnishedOrders-34 is building in this same tree, so its uncommitted files are not the landed state: read the code at the commit of item 1, and its spec for what it adds.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, every scope item says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 8 and 9.
