# Brief — aStraightErrand: a role agent starts on its job, not on finding out what its job is

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

## The prompt

> A significant issue exists in Gov that undermines it's entire architecture: agent roles that were created to perform specific tasks spend significant time reorienting in them and/or doing performing irrelevant commands. Your objective is to thoroughly diagnose the problem, aligning with the dClosedLoop rebuild - it's a thorough rearchitecture of the entire Gov that's not yet complete. Once the problem is diagnosed, plan for potential improvements to make agents execute work they're designed to perform and thoroughly test them for speed and viability. When a winner is found, implement it.

Typed by the owner as the value of `/unattended --prompt` on 2026-12-26, recorded with `--request` as 1389dacfcf0e.

## Placement

request: 1389dacfcf0e
placed-utc: 2026-12-26T00:41:41Z
disposition: new
build: aStraightErrand
playbook: none
reason: No live build owns this: dClosedLoop writes no product code and its open chain builds carry set clauses. dFurnishedOrders, whose work orders it extends, is CLOSED. Measuring, testing and shipping a winner is a feature, no patch.
evidence: memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md:8-8; memory/builds/dClosedLoop/README.md:38-39; memory/builds/dFurnishedOrders/README.md:84-84; TOOL-aCountedHours-27
observations: 1
placer: agent
scenarios: scenario.feature
facts: entry=feature; design-only=false
check: pass

## The brief

### Goal
Find out, by measurement, why role agents spend their time on reorienting and on commands that are not their job; test fixes on real agents; ship the one that wins as the default route.

### Items
1. Thoroughly diagnose why role agents reorient and run irrelevant commands, aligned with the dClosedLoop architecture [planned TOOL-aStraightErrand-1]
2. Plan potential improvements that make agents do the work they are designed for [planned TOOL-aStraightErrand-1]
3. Thoroughly test the improvements for speed and viability [planned TOOL-aStraightErrand-1]
4. Implement the winner [planned TOOL-aStraightErrand-1]

### Acceptance
- A1 A diagnosis record states, per role, the calls, characters and wall time that are not the role's job, its causes in order of cost, the population counted and what the count cannot see.
- A2 A test record holds at least three candidates that differ in mechanism, each with a losing condition written before its run, each run by real role agents on the same past tasks as an unchanged baseline, more than once, with wall time, calls, tokens and a graded result.
- A3 On those tasks the shipped winner spends fewer calls and less wall time than the baseline before its first write and in total, and its graded results are no worse.
- A4 The commands the charter, the build Skill and the unattended guides give a session produce the winner's work order with nothing extra to remember, and a check reds when they stop doing so.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.

### Non-goals
- Building a clause that another build of the dClosedLoop chain carries.
- Making the merge bar, the commit hooks or the landing faster, which aDietedBar and its followers own.
- Lowering what a reviewer or a skeptic must verify for itself: a verifier's read of its subject is its job.

### Limitations
- Agent runs vary, so a difference counts only where repeats agree on its sign.
- Role files, the roles kit and the workflows kit ship to adopters: a change is additive, with a default and an upgrade step where one is needed.
- Transcripts are local to node a and hold private text; records cite counts and paths, not conversations.

### Reuse
- The seams: `tools/roles/handoff.py` with its `--item` work order and material slots, `tools/roles/roles_lib.py` `render_slot`, the drive lines of `tools/roles/kit.toml`, `tools/roles/answered-calls.js`, and `tools/runlog/` for reading transcripts.
- Records: `TOOL-dFurnishedOrders-4`, `-5`, `-6`, `-8`, `-11`, `-12`, `-14`, `-17` and `-19`; `TOOL-dBoundRoles-3` and `-13`; `TOOL-dFreeFlow-4`; `TOOL-aCountedHours-25`, `-26` and `-27`; dClosedLoop's `research-orientation-cost` and `layer-roles` records.
- Recall terms used: `work order role agent re-read reorient handed fact answered-calls furnished slots code slot trust keyed context packet prompt-writer`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
