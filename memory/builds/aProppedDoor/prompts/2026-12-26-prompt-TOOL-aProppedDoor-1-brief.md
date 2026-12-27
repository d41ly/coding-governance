# Brief — aProppedDoor: every build opens as a run, and attending one adds pause points to it

**Serves:** research TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-1

## The prompt

> Start the build

## Placement

request: b82735e21a43
placed-utc: 2026-12-26T10:14:00Z
disposition: new
build: aProppedDoor
playbook: none
reason: The accepted brief opens a follow-up build of eight code units under a new slug; aStandingOrder, whose report planned it, is closed and landed, and a search of tracked files found no live build holding it.
evidence: memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md:6-23; tools/loop/placement.py@010b22f2:205; memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:163-188
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Every gov build opens as an unattended run, whoever asked for it and however. Asking to attend a build adds pause points to its run instead of leaving it with no run record.

### Items
1. One definition of what the opening of a build may write [planned TOOL-aProppedDoor-1]
2. One command that opens a build, and reopens one that has landed [planned TOOL-aProppedDoor-2]
3. A build the owner asks in chat to attend is held until the owner releases it from a terminal [planned TOOL-aProppedDoor-3]
4. The kickoff Skill and `/build` call that command, with no stop for a "go" [planned TOOL-aProppedDoor-4]
5. A commit or push of work for a build with no live run is refused, from a cutoff date [planned TOOL-aProppedDoor-5]
6. An app notice no longer counts as an owner turn [planned TOOL-aProppedDoor-6]
7. `run.py` says who drives [planned TOOL-aProppedDoor-7]
8. The stop guard's refusals renew after a commit by the run [planned TOOL-aProppedDoor-8]

### Acceptance
- In a scratch copy of gov, with neither replay stub in place, a build started by a plain request and one started by another session both reach that copy's main with no owner turn.
- A build attended under `confirm-steps` or `confirm-acts` never lands unasked; one attended under `announce` does, as that value means today.
- Each unit's red case, listed in section 5 of `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md`, is seen red without the unit and green with it.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary, and the legs that guard each unit's files.

### Non-goals
- The repair of the supervisor, which is the second build of the same plan.
- The retirement of `/unattended` and `/build`, which stays with its chain build.
- A landing gate, a new value of `attendance`, or a bypass of any hook.

### Limitations
- Builds open before the cutoff date keep their posture.
- A slow self-test suite runs only on the owner's typed opt-in; an arm of one is observed by a direct check.
- Four deferred specs of other builds plan to edit the same Skill text, so unit 4 re-reads each before it writes.

### Reuse
The plan names every seam: `check_branch_carried`, `read_audit_ask_record`, `run_hold`, `check_hold_condition_met`, `verb_resume` and `check_commit_message` in `tools/unattended/unattended.sh`, `tools/loop/breakpoints.py`, `checkAsk` in `tools/runtime/gate-guard.js`, `measureBlocks` in `tools/runtime/stop-guard.js`, `run_build` in `tools/runtime/run.py`, and `tools/runlog/extract.py`. Each was found on main at bafb40d45d. Recall terms: attended unattended attendance opening scaffold preflight run-record carried-branch confirm-steps hold resume commit-msg stop-guard kickoff.

## Drawn from the session

> Start the first follow-up build, where every build opens as a run?
— agent, 2026-12-26, the question the prompt answers

> **Every build opens as a run.** If you want to attend one, it gets pause points instead. This answers 40% of the stops.
— agent, 2026-12-26, the closing message of the run aStandingOrder

> The first build is planned as eight units. By default, every build would then merge and push itself with no last look from you.
— agent, 2026-12-26, the same message

## Owner confirmation

Asked: Do you accept this brief for the build aProppedDoor? GOAL: every gov build opens as an unattended run, and asking to attend one adds pause points instead of leaving it with no run record. ITEMS: the eight planned units: (1) one definition of what opening a build may write; (2) one command that opens or reopens a build; (3) a build you ask in chat to attend is held until you release it from a terminal; (4) session-kickoff and /build call that command, with no stop for a "go"; (5) commits and pushes are refused for a build with no live run, from a cutoff date so builds already open are unaffected; (6) app notices no longer count as your turn; (7) run.py says who drives; (8) the stop guard's refusals renew after each commit. ACCEPTANCE: in scratch copies, a build started by a plain request and one started by another session both reach main with no turn from you, and a build you attend never lands unasked. NOT INCLUDED: the supervisor repair and retiring /unattended. EFFECT: later builds merge and push themselves with no last look from you, and so does this one once its full checks pass.
Answer: Accept (Recommended)
