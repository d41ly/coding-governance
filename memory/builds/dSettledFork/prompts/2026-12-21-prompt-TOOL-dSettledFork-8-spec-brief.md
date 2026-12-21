# Spec brief — TOOL-dSettledFork-8: the open-decision rule has one copy, every reader branch has an arm, and every remedy and exit list says what the verb does

**Serves:** research TOOL-dSettledFork-8
**Caused-by:** TOOL-dSettledFork-2

The unit's `order` verb is 6. It is promoted from the closing review of this build, `reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md`, which converged at round 1 with no blocker and no high; under `review.findings` `blocker-high-own` its mediums and lows are promoted into one batch, split in two by write set. This unit and TOOL-dSettledFork-7 write disjoint files and build at once. These units are built and land; no review round reads them. The build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`, whose Non-goals are the cut-line.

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


## The brief

### Goal
The driver answers the open-decision question one way on every path, every branch a reader still accepts has an arm, and every remedy and exit list the driver and its pages print says what the verb will do.

### Items
- **M2** (review `## Medium`, M2). `check_open_decision`'s fallback awk in `tools/unattended/unattended.sh` counts every non-pick row open, while `position.py#read_open_decisions` and `measure_owed_parked` let a later pick settle earlier legacy rows of the same whole item. Give the rule one copy both driver readers share, and name in the header the divergence left (records not read).
- **M3** (review `## Medium`, M3). No arm drives that fallback or tells it from the primary reader: assert the loop-kit NOTE absent on the primary readings, and add a fallback arm from a kit copy with no loop directory or a shadowed resolver.
- **M4** (review `## Medium`, M4). No arm drives `check_hold_decision`'s legacy veto branch: plant untailed veto rows by printf, as the AC7 status arm does, and assert the hold, then its settle by a later pick.
- **L2** (review `## Low`, L2). Fail 104's remedy and the one beside `--handoff`'s owner-decision refusal still say bare `--park`: build the clause from `read_owner_question` at print time, the skeptic's corrected fix.
- **L3** (review `## Low`, L3). `help/red-fix-lane.md`'s switch section omits the three new parts that ignore `bar.inline-red-fixes`.
- **L4** (review `## Low`, L4). The `--pay-leg` exit list omits exit 2, in `tools/unattended/VERBS.template.md`, `help/red-fix-lane.md` and `run_leg_payment`'s signature comment.
- Each item's left-shift gate as the review states it; arms in `unattended.test.sh` are observed by direct checks, the suite named OWED.

### Acceptance
- RED on the base, GREEN after: a direct driver run over legacy-then-pick rows with the loop kit hidden admits `--handoff --code owner-decision` at `720fb892` and refuses it after.
- A direct read of fail 104's remedy under the default policy names `--pick` after, and bare `--park` at `720fb892`.
- `python tools/govkit/docs_leg.py` and the verbs render are clean after.

### Gates
The merge bar `GATE_JOBS=1 bash tools/run-gates/run-gates.sh` green at the push boundary. No slow suite runs and `GATE_SELFTESTS=1` is never set, since the owner typed no opt-in: an arm in a slow suite is observed by a direct check, and the suite is named OWED.

### Non-goals
- No change to the pre-push hook, the lander or the bar runner `tools/run-gates/run-gates.sh`.
- No widening of what a run may do about a safety refusal, a permission, spending, or another party's work.
- No change to the owner's policy keys or their defaults: `run.on-owner-question` and `flow.on-exhausted` still mean what they say.
- No rewrite of a landed run's record: an old decision row with no pick keeps the reading its record was written under.


### Notes
- Writes estimate: `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`, `tools/unattended/VERBS.template.md` and its rendered guide, `help/red-fix-lane.md`, the unattended kit version, the shell-role rows. Never `tools/hooks/` (TOOL-dSettledFork-7's set).

## Shared design, one answer for the whole build

Every unit of this build reads these the same way. A sibling spec that needs one cites the unit that owns it.

- **The decision row's tail**, owned by TOOL-dSettledFork-1. A `decision` row of the run-state file's parked region ends in one of two tails, appended to the line-final reason: ` · pick <text>`, the run's own resolution, or ` · withheld <class>`, the reason the run may not resolve it. A row with neither is a legacy row, written before this build.
- **The withheld classes**, a closed set, owned by TOOL-dSettledFork-1 and stated in prose by TOOL-dSettledFork-2: `owner-refusal` (the owner typed a refusal that binds), `safety` (the act would weaken a check, hook or gate that grades this run, bypass one, or widen a security surface), `permission` (an access, credential or approval only the owner can give), `spending` (money or a paid resource), `others-work` (deleting or overwriting work this run did not make). A sixth, `policy`, is written by the driver alone, where the owner's own key `run.on-owner-question` or `flow.on-exhausted` says the owner decides.
- **Everything else is the run's.** Under a mandate the run picks the most beneficial resolution, records it with its reason, and goes on. It never asks.
- **A picked row settles itself.** It stops nothing. A disposition record of its tag holding a word other than `answered` re-opens it, which is how an owner overrules a pick.
- **An open row**, withheld or legacy and not yet answered, waits for the owner and stops only the unit it names; it never stops the rest of the build.

## Rules for the spec

- Follow `memory/TEMPLATE-SPEC.md`. The H1 is `# <unit id> — <title>` with an em dash. The status line reads `**Status:** OPEN · rev-1 · 2026-12-21 · node d · Tier-2 · base 720fb892 · streams tooling · order 6`.
- Read the code at BASE before designing; name each seam by `path#symbol`. The design facts in this brief are leads: verify each, and where the code says otherwise, the code wins and the spec says so in its section on forks.
- Settle every fork in the spec yourself, by the most feature-rich option the core admits, with the fork record the template asks for. Leave none open.
- Every figure in the spec carries a `PINNED`, `DERIVED` or record id on its own line, red-when clauses included. Cite by tag or symbol, never by ordinal position.
- Each acceptance criterion names a direct command a builder can run in under about a minute, never the merge bar, a `GATE_*=` prefix, a `*.test.sh` suite or a `--selftest` run. At least one criterion is an arm RED on the base and GREEN after, and it names how both readings are made. Where the arm's home is a slow suite, the arm is added there on a `New arm:` line and observed by a direct check of its own, and the suite is named OWED.
- Files touched lists every file the pass writes: the code, the arms, the docs, the kit version file where a shipped kit changes, the rendered copies their renderer writes, and the render command.
- A rendered copy (`memory/guides/UNATTENDED-*.md`, `memory/guides/BUILD-METHOD.md`, `.claude/skills/unattended/SKILL.md`) is never edited by hand: the template is edited and the kit's adopter renders it.
- Never edited by any unit: `tools/roles/`, `tools/playbook/`, `tools/gate-lint/sh_hygiene.py`, `tools/run-gates/run-gates.sh`, `tools/push-main.sh`, `.githooks/pre-push`, the `check_suite_grant` block.
- Shipped files name no adopter and hard-code no kit path under the tool root; the install-prefix check reds both.
- `memory/HYGIENE.md` governs records; a retired name owes a `**Readers:**` clause.
- Before returning run `python tools/playbook/writing_practice.py check pinned-facts`, `python tools/playbook/positional.py check` and `python tools/check-spec-tokens.py` over the spec, and fix every line of yours they name.
