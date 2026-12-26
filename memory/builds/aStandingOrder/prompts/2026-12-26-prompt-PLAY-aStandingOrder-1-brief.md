# Brief — aStandingOrder: why gov builds still wait for the owner, and the designs that would stop it

**Serves:** research PLAY-aStandingOrder-1
**Caused-by:** PLAY-aStandingOrder-1

## The prompt

> \The 'unattended' skill is supposed to be retired from Gov under the dClosedLoop build - every build running under the method is supposed to be unattended by default. However, recently, more and more unattended builds launched under Gov have been facing interruptions being stalled waiting for user response - help me understand what's happening, whether the relevant part of the dClosedLoop build hasn't been built yet, and what steps should be taken to keep Gov builds fully unattended under the fully governed flow. Do not build any fixes yet - give me an extensive diagnosis and plan for the follow-up build, producing several implementation design and testing them against each other to find the most suitable one.

## Placement

request: 08b125b8d800
placed-utc: 2026-12-26T01:30:25Z
disposition: new
build: aStandingOrder
playbook: none
reason: No live build holds this. dClosedLoop writes no product code and its chain builds carry fixed clauses. dSettledFork, the last fix of owner stops, is CLOSED. The prompt asks a wider diagnosis, tested designs and a plan, with no fix built.
evidence: memory/builds/aStandingOrder/prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md:8-8; memory/builds/dClosedLoop/README.md:38-39; memory/builds/dSettledFork/README.md:17-17; tools/loop/scenarios.toml@b1d4f7a4:42-48
observations: 1
placer: agent
scenarios: scenario.feature+scenario.design-only
facts: design-only=true; entry=feature
check: pass

## The brief

### Goal
A diagnosis of why gov builds stop for the owner although the design makes them unattended by default, a statement of which part of dClosedLoop is unbuilt and whether that is the cause, and one plan for a follow-up build, chosen from several designs tested against each other. No fix is built.

### Items
1. Explain what is happening: which mechanism each recorded owner turn came from [planned PLAY-aStandingOrder-1]
2. Say whether the relevant part of dClosedLoop is unbuilt, unit by unit [planned PLAY-aStandingOrder-1]
3. State the steps that keep gov builds unattended under the governed flow [planned PLAY-aStandingOrder-1]
4. Produce several designs and test them against each other, naming the most suitable [planned PLAY-aStandingOrder-1]
5. Write the plan for the follow-up build [planned PLAY-aStandingOrder-1]

### Acceptance
- Every owner turn recorded on node a from 15 December 2026 in a gov build session is classed by the mechanism behind it, by an instrument kept in this folder.
- Each dClosedLoop unit that carries unattended-by-default is named with its status and whether it runs on this node.
- At least four designs that differ in mechanism are scored on the same recorded stops, each losing condition written before the score.
- The plan names units, files, order, tests, owner acts and what it does not fix.
- `git diff --stat` from the run's base names nothing outside this build's folder and the generated indexes.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary; memory hygiene over this build's records.

### Non-goals
- Any fix: no kit, hook, gate leg, Skill, charter line, policy key, scheduled task or login is changed.
- Changing the status, scope or spec of any dClosedLoop chain build.

### Limitations
- The transcripts are node a's. Node d's builds are read from their committed records alone.
- The follow-up build is planned here and opened by the owner's choice of design.

### Reuse
The open asks TOOL-dFurnishedOrders-74 and TOOL-aBriskPreflight-9, the closed build dSettledFork that answered TOOL-dEarlyVerdict-12 on 2026-12-20, the findings of aCountedHours, and the specs of dConvergedCharter units 12 and 17 are the prior records. The seams are the unattended driver's preflight, the runtime kit's stop-guard and `run.py`, the kickoff manifest and the build-index scaffold. Recall terms: owner wait park stall stop-guard blocks-exhausted keepalive resume-tick landing ask question idle attended unattended default mandate supervisor.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
