# Brief — aLeanOrder: the least a role agent must be told to go straight to its job

**Serves:** research TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

## The prompt

> What other designs and instruction sets can we try to improve agents behavior - making sure they go straight to their assigned task? Run extensive tests to find out what is needed to orient an agent to the point it goes straight to doing what its told and then build an improved agent method.

The value of `/unattended --prompt` on 2026-12-26, handed over by the session `local_a03057fa-6f9b-4fd5-bf92-3138cd100783` as the
owner's words joined from two sentences of one message, recorded with `--request` as d4721b0b906c.

## Placement

request: d4721b0b906c
placed-utc: 2026-12-26T16:30:51Z
disposition: new
build: aLeanOrder
playbook: none
reason: No live build owns this: aStraightErrand is finished and absent from this tree, aOrientedCast is held by another session and dClosedLoop writes no product code. Testing designs and building an improved method is a feature.
evidence: memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md:8-8; memory/builds/aOrientedCast/RUN.md:24-34; memory/builds/dClosedLoop/README.md:38-39; TOOL-aStraightErrand-4
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Find out by experiment what a role agent must be told to go straight to its job, test designs against each other, and make the winner the default.

### Items
1. Find what other designs and instruction sets could make agents go straight to their assigned task [planned TOOL-aLeanOrder-1]
2. Run extensive tests of what an agent needs to be oriented to the point it does what it is told [planned TOOL-aLeanOrder-1]
3. Build an improved agent method from what wins [planned TOOL-aLeanOrder-1]

### Acceptance
- A1 A committed record says, for each role tested, which instructions an agent needs, which do nothing and which hurt, with every run listed.
- A2 Each design had its losing condition committed before its first run, and was run by real role agents on past tasks beside two baselines: the method on `main` and the form of aStraightErrand at `3925cfe265`.
- A3 The builder and the spec writer are both covered, and another role is claimed only where it was replayed.
- A4 The winner is confirmed on tasks no design was tuned on, its shipped form is replayed too, and no result is graded worse than the baseline; or the record says plainly that nothing beat the current method.
- A5 The route the charter and the skills give a session produces the winner with nothing extra to remember.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.

### Non-goals
- Landing, answering or editing aStraightErrand.
- Building a clause that another build of the dClosedLoop chain carries.
- Making the merge bar, the commit hooks or the landing faster.
- Lowering what a reviewer or a skeptic must verify for itself.

### Limitations
- Nobody answers during the run, so forks are decided by the build method and listed at the end.
- Agent runs vary and the machine is shared, so a difference counts only where repeats agree on its sign.
- Local `main` holds two finished builds the owner has not approved for publishing, so this branch is not pushed while its history carries them.
- Role files and the roles kit ship to adopters: a change is additive, with a default and an upgrade step where one is needed.
- Transcripts hold private text; records cite counts and paths, not conversations.

### Reuse
- The replay method, graders and transcript readers of aStraightErrand, at `3925cfe265` under its `build/` folder.
- The seams: `tools/roles/agents/*.agent.md` and `tools/roles/render_agents.py`, which render the role files; `tools/roles/handoff.py`, which renders a work order; `tools/runtime/launch.py`, which starts a role headless.
- Recall terms used: `role agent work order static instructions charter slice omitClaudeMd furnished slots prompt-writer framing replay ablation effort`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
