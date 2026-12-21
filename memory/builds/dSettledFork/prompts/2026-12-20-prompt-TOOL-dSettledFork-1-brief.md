# Brief — dSettledFork: an unattended run settles its own forks and lands

**Serves:** research TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6
**Caused-by:** TOOL-dEarlyVerdict-12

## The prompt

> Background (from the session that started this one): dEarlyVerdict landed on main at 5de5f342f on 2026-12-20, after about a day stopped on three parked questions, two of them already settled on main or on disk. The owner then said: "This is an unattended build, you're to resolve all questions yourself. This seems to be an issue and must be fixed in the kit - you should NOT ask me to clear anything, you're to drive a build to its landing yourself, picking in the most beneficial resolutions to forks." This build makes the kit behave that way. The sibling builds dQuickFold, dFreeFlow, dBlankedReceipt, dReboundCard and dEarlyRed have all landed, so no other session is known to be editing these kits; check before starting.
>
> Run this as an unattended gov build from current `origin/main`: start with `/unattended --prompt` and this brief as the prompt. It answers ask `TOOL-dEarlyVerdict-12` in `memory/builds/dEarlyVerdict/BACKLOG.md`; read that ask first.
>
> Goal: an unattended run never stops to ask the owner to clear something. It picks the most beneficial resolution to each fork, records the pick and its reason, carries on to landing, and lists every pick in its wrap-up.
>
> What stopped dEarlyVerdict, each to be fixed:
> 1. Any parked `decision` row makes `tools/loop/position.py` answer `awaiting` for the whole build (see THE OWNER DECISION in its docstring and "An owner decision and its answer" in `help/loop.md`). It settles only on a disposition record quoting the owner, even when main already holds the answer. Under a live run mandate, a decision the mandate delegates should settle on the run's own recorded pick and stop nothing.
> 2. With that position the card reads `item — none`, so the `actions.free` arm in `tools/hooks/scratch-guard.js` refuses every write and commit, red fixes included. The same happens once a run is HELD by `--handoff`, so fixing a red landing bar needed a new keepalive, `--resume`, the fix, and another `--handoff`, twice.
> 3. `check_red_fixes_seen` in `tools/unattended/unattended.sh` accepts a held leg's green only from the flagged bar, which needs the owner's typed `slow suites:` line; without it the only route is `--handoff --code owner-decision`. The one-suite grant at VERIFYING (`help/slow-suites.md`) writes no gate-ledger row, so it cannot pay the debt. Let a held leg that a red fix names be paid by its own granted run, or be named OWED in the record and landed.
>
> Keep these limits: a typed owner refusal still binds (the owner said "no slow suites", and none may run then); never bypass the pre-push hook; safety refusals, permissions, spending and deleting other people's work are not forks a run may settle. Say plainly in the protocol which few things still wait for the owner.
>
> Update the contract where it lives (`tools/unattended/PROTOCOL.template.md`, `STOPS.template.md`, the verbs guide, the unattended Skill template, `help/loop.md`, `help/orientation-card.md`), never the rendered copies by hand.
>
> Constraints: follow `AGENTS.md`; run no slow suite and set no `GATE_SELFTESTS=1` without the owner's typed opt-in; do not ask the owner to clear anything. Use `GATE_JOBS=1` for the push bar on node d, since the leak-shapes check fails there in parallel.
>
> Done means: each of the three stops has an arm seen red on the base and then green; a fixture run that parks a delegated decision reaches landing with no owner turn; the push bar is green and the build has landed through `tools/push-main.sh`.

The prompt arrived as the first message of this session, from the session that landed dEarlyVerdict, and carries the owner's words of 2026-12-20 quoted above.

## Placement

request: 2c7b6c14d308
placed-utc: 2026-12-20T17:57:55Z
disposition: new
build: dSettledFork
playbook: none
reason: The request opens its own unattended build to change the unattended and loop kits. Ask TOOL-dEarlyVerdict-12 was kept for a build of its own, and no live build holds it. dEarlyVerdict has landed, so continue and amend do not fit.
evidence: .git/requests/2c7b6c14d308.md:3-3 — entry, a new build; .git/requests/2c7b6c14d308.md:14-18 — design-only=false, kit edits that land; memory/builds/dEarlyVerdict/BACKLOG.md:15-15 — kept for a build of its own; TOOL-dEarlyVerdict-12; m
observations: 6
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
An unattended run never stops to ask the owner to clear something: it picks the most beneficial resolution to each fork its mandate delegates, records the pick and its reason, carries on to landing, and lists every pick in its wrap-up.

### Items
1. A parked decision the mandate delegates carries the run's own pick and settles on it, and a decision only the owner may take names the closed class that withholds it; the position engine reads a picked row as settled, and an open one no longer stops the rest of the build [planned TOOL-dSettledFork-1]
2. The contract says plainly which few things wait for the owner and that every other fork is the run's: the protocol, the stop contract's hand-off codes and close-decision table, the build method's fork rule, the Skill and the help pages; a hand-off for a decision is refused where no withheld decision stands [planned TOOL-dSettledFork-2]
3. At `item — none` the `actions.free` arm admits a red fix the red-fix lane admits, and the run's own records, so a HELD or waiting run fixes a red landing bar in place [planned TOOL-dSettledFork-3]
4. The close lands a held leg a red fix names as OWED, recorded by name, instead of sending the run to a hand-off [planned TOOL-dSettledFork-4]
5. A held leg a red fix names is paid by its own granted suite run, and an owner's typed refusal of slow suites binds every grant a hook writes [planned TOOL-dSettledFork-5]
6. A fixture run that parks a delegated decision reaches landing with no owner turn [planned TOOL-dSettledFork-6]

### Acceptance
- Each of the three stops has an arm seen RED on the base and then GREEN, recorded as a seen-red line.
- A build whose record holds a decision row with the run's own pick reads `act`, not `awaiting`, and its card names an item.
- At `item — none`, with an open red in the gate ledger, a fix and its `Red-fix:` commit are admitted; with none, a product write is still refused.
- A close whose only unseen red fix names a held leg is met, its record and output naming that leg OWED; a RED leg, or an OWED leg the bar runs, still blocks.
- A granted run of a held leg's suite leaves a row the red-fix check reads SEEN; after a typed refusal no hook writes a grant.
- A fixture run that parks a delegated decision goes from preflight to LANDED with no hand-off, no hold and no disposition record.
- The wrap-up's source lists every pick with its reason.
- The push bar is green under `GATE_JOBS=1` and the build has landed through `tools/push-main.sh`.

### Gates
The merge bar `GATE_JOBS=1 bash tools/run-gates/run-gates.sh` green at the push boundary. No slow suite runs and `GATE_SELFTESTS=1` is never set, since the owner typed no opt-in: an arm in a slow suite is observed by a direct check, and the suite is named OWED.

### Non-goals
- No change to the pre-push hook, the lander or the bar runner `tools/run-gates/run-gates.sh`.
- No widening of what a run may do about a safety refusal, a permission, spending, or another party's work.
- No change to the owner's policy keys or their defaults: `run.on-owner-question` and `flow.on-exhausted` still mean what they say.
- No rewrite of a landed run's record: an old decision row with no pick keeps the reading its record was written under.

### Limitations
- A typed owner refusal still binds, and it outranks any pick.
- The pre-push hook is never bypassed.
- The rendered copies of the contract are generated from their templates and never edited by hand.
- Build dGradedGrowth is live on this node and edits `tools/roles/`, `tools/playbook/` and `tools/gate-lint/sh_hygiene.py`; this build edits none of them.

### Reuse
- The seams: `park()` and `verb_park` in `tools/unattended/unattended.sh`, the driver's one writer of a decision row; the typed tail a `refusal` row already carries and `REFUSAL_TAIL_RE` in `tools/loop/position.py` reads; `read_open_decisions`, `derive_interrupts` and `derive_answer` there; `checkFreeAction`, `readOpenReds` and `checkRedLane` in `tools/hooks/scratch-guard.js`; `check_red_fixes_seen` and the memory-tree kit's `build_records.py seen red-fix`; the grant arm of `tools/unattended/gate-guard.js` and the `SUITE_PHRASE` reader of scratch-guard.
- Records: TOOL-aAnsweredPark-1 and TOOL-aAnsweredPark-5 (a decision settles by its own answer), TOOL-dUnstuckLanding-18 and TOOL-dUnstuckLanding-23 (the close-decision table), KICK-dKeptSession-8 (the `actions.free` arm), TOOL-aNimbleMend-8 and TOOL-aNimbleMend-14 (the red-fix lane), TOOL-dLinkedLibrary-114 (a red fix's leg seen green), TOOL-dEarlyRed-4 (the one-suite grant), TOOL-dBlankedReceipt-3 (the same stop met through a stale tip).
- Recall terms used: `parked decision owner-decision awaiting position mandate delegated fork pick veto hand-off HELD best-effort-recorded on-owner-question`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
