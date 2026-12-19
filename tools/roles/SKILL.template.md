---
name: build
description: Drive an ATTENDED code build through the harness pipeline an unattended run uses - spec writers, the spec audit where the owner declared one, one builder per unit, the closing review and one bar - with every agent spawned as its rendered role. Use after /session-kickoff's READY card and the owner's go, for a build that writes product code. Do NOT use for a run that merges and pushes with no owner turn, which is /unattended, or for a change that writes no product code.
---
<!-- gov:kit roles@1.31 -->
[.claude/skills/build/SKILL.md · Level 4 · A Skill, followed when its trigger holds; yields to levels 0 to 3]

# Attended builds

This Skill is a ROUTER. The procedure is `{{MEMORY_ROOT}}/guides/BUILD-METHOD.md`: read it WHOLE
before stage 3, and it wins any difference. The stages below are the workflows of
`{{KIT_DIR}}/workflows.toml`, in the order the loop kit's definition, `loop.toml`, gives them. Every `handoff.py` here is
`python {{KIT_DIR}}/handoff.py`, and every `unattended.sh` is `bash {{TOOL_ROOT}}unattended/unattended.sh`.

## Before stage 3

- The orientation card carries a READY line and a `## task` whose eight fields are filled, the brief
  sits under `{{MEMORY_ROOT}}/builds/<slug>/prompts/`, and the owner's go is quoted under its
  `## Owner confirmation`. Any of the three missing: stop, and run `/session-kickoff`.
- No run-state file exists, so this run is ATTENDED: the driver verbs used are
  `unattended.sh --plan <slug> --paths`, plus `--record-round` and `--chain-verdict` where a
  hand-out's `nextAction` orders them. Merge and push each wait for the owner's explicit ask.
- A fork goes to the owner through `AskUserQuestion`, never to a park: no mandate delegates it (M3).
- You write no freeform agent prompt. A direct spawn is an `Agent` call whose `subagent_type` is the
  role rendered, whose `prompt` is the render's output, unchanged, and whose `description` is the name
  the render prints on stderr after `handoff: description — `; the spawn guard refuses any other.
  While `prompts.author` is `prompt-writer`, its default, a direct spawn is the prompt writer's three
  calls: render the prompt writer with `--for`, spawn it, render the role with `--framed-by` and spawn that:
  `python {{KIT_DIR}}/handoff.py render --role gov-prompt-writer --for <role> --build <slug> --unit <id> --input question=<your details> --input <key>=<value> --part task`
  `python {{KIT_DIR}}/handoff.py render --role <role> --build <slug> --unit <id> --input <key>=<value> --framed-by <the prompt writer's agent id> --part task`
  The second render reads the prompt writer's return from its transcript, so you retype none of it.
  Under `requesting-worker-rendered` the second line alone, with no `--framed-by`, is the spawn.
  Each `Agent` call also carries `effort`: its role's value in the JSON
  `handoff.py role-efforts --model <id>` prints, on every direct spawn and for any model.
  Every harness call carries `roles`, the JSON `handoff.py harness-args <harness>` prints, and
  `efforts`, the JSON `handoff.py stage-efforts <workflow> --model <id>` prints for the workflow that
  call runs. The build and review harness calls also carry `retries`, the integer
  `policy.py get roles.retries` prints, beside `efforts`.
  `<id>` is the model in use: the session's own model id, exactly as the session's
  environment states it, read again at each call. The roles kit's README states the limits.
- Every agent the session dispatches or receives is reported by pasting, unchanged, what
  `handoff.py agents --handoff <path>` prints for a direct spawn, or `handoff.py agents --run <run-id>`
  for a harness call. Run it once the call returns and again when its notification arrives, without
  `--write`, which writes nothing mid-pass. Add the complete lines to the build's agent ledger with
  `--write` only at a bookkeeping step, when no pass is running.

## Stage 1 — orient

`/session-kickoff` ran it. When you spawned the orientation scout, `gov-orienter`, from a rendered work order to
place a request and it returned `outcome: placed`, write its return unchanged to the request's return file, `<file>`, then record it,
bound to the scout's agent id its call returned, so a file that is not the scout's own last text is refused:
`python {{TOOL_ROOT}}loop/placement.py place --request <content key> --return <file> --agent <agent id>`, then check it:
`python {{TOOL_ROOT}}loop/placement.py check --request <content key>`.
Act only on a check that passes. A return reading `outcome: refused` goes through
`handoff.py route-refusal --return <file>`, which prints the route of the actor it names. The scout is spawned again
from its work order only on a `self` route, a malformed return or a refusal of either command, never replaced by a
placement of your own.

## Stage 2 — reuse

A card carrying a `## reuse` section had its scout run at kickoff, and the spec writers read it.
Otherwise they read the card's `**Reuse:**` field. This Skill spawns no scout.

## Stage 3 — spec-write

Read `unattended.sh --plan <slug> --paths`, then call `{{TOOL_ROOT}}workflows/unattended-build.js` by
`scriptPath` as the verbs guide's "Drive the build as ONE program" bullet composes it
(`{{MEMORY_ROOT}}/guides/UNATTENDED-VERBS.md`), with these differences: `mode: 'attended'`; every
`units[]` entry carries its `planState` and `rev` from that read; no `runStateExists`; `base` is the
READY line's; `roles` from `handoff.py harness-args unattended-build`; `efforts` from
`handoff.py stage-efforts spec-write --model <id>`;
beside `efforts`, `retries` from `policy.py get roles.retries`; `specAudit` only where the build
README declares `spec-audit:`; `disposal` beside it, the value on that read's
`spec-disposal:` line, omitted on `absent`. Act on its `nextAction`.

## Stage 4 — spec-review

Stage 3's harness runs it as its AUDIT stage, and only where `specAudit` was passed (M4).

## Stage 5 — build

Until `--plan --paths` prints `next: none - every tracked spec is terminal`, for the next READY unit:

1. set its spec's status to INPROGRESS and its date to today, an edit touching nothing else: the
   owner's go is the approval INPROGRESS records;
2. append a `## route` naming the unit, as the brief skeleton's route lines say, through the kickoff
   check script's `--card --append`;
3. call the hand-out's `dispatch.scriptPath` with `dispatch.args` plus `unitId`, `specPath`,
   `briefPath`, `roles` from `handoff.py harness-args unattended-unit`, `efforts` from
   `handoff.py stage-efforts build --model <id>`,
   `facts` from `handoff.py facts --build <slug>
   --unit <id> --input prompt=<briefPath> --input spec=<specPath>`, cut just before the call, on every
   dispatch, and `divergence` from `policy.py get build.divergence`, read once before the first
   dispatch, as the hand-out's `dispatch.readDivergence` orders;
4. act on the return's `nextAction`, where it carries one, before the next dispatch;
5. on a return carrying `fold`, act on it as it says, beside the next dispatch and never before it, or before the
   build's close where no dispatch follows;
6. on `diverged: true`, write a revision record under the build's `prompts/` holding `## The brief`
   and no `## The prompt`, its Goal the builder's `why` verbatim and its other four sub-heads copied
   from the build's brief; spawn `gov-spec-writer` on it with `--input spec=<path> --input
   prompt=<that record>`; then dispatch the unit again. On any other `committed: false`, stop and bring
   the `why` to the owner.

## Stage 6 — closing-review

Call `{{TOOL_ROOT}}workflows/tier2-review.js` as M8 composes it, adding `roles` from
`handoff.py harness-args tier2-review`, `efforts` from
`handoff.py stage-efforts closing-review --model <id>`,
and beside `efforts`, `retries` from `policy.py get roles.retries`. Each blocker's fix is a pass of the unit it lands in: write
the finding into a fix record under `prompts/`, set that unit back to INPROGRESS by the same
status-only edit, and dispatch it with that record as `briefPath`. Then re-review the fix (M8).

## Stage 7 — gate-bar

`bash {{TOOL_ROOT}}run-gates/run-gates.sh`, once, after the last unit is terminal; the governing
doc's merge-bar section decides its flags.

## Wrap-up

M9's derivation. Then ask before any merge or push.

## Shared with /unattended

| Stage | Shared carrier | Here, and why |
|---|---|---|
| orient | `/session-kickoff` | it ran before this Skill; a mandated run runs it after preflight |
| spec-write, spec-review | the build harness, M4 | `mode: 'attended'`, because no run-state file exists |
| build | the unit harness, M6 | no recording verbs; the main loop flips INPROGRESS and routes each unit |
| closing-review | M8 | identical, roles included |
| gate-bar | the merge bar | the main loop runs it; under a mandate the run's close does |
| wrap-up | M9 | identical |
| landing | the charter's `[land]` rule | the owner's ask; a mandate lands by its protocol |
[/.claude/skills/build/SKILL.md]
