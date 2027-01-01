---
name: build
description: Open a code build the owner asked, in words he typed, to ATTEND. Its run opens held until his own record, then `run` hands it to the node's supervisor - spec writers, the spec audit where the owner declared one, one builder per unit, the closing review and one bar - and this session follows it; where `run` names this session the driver, drive the harness pipeline here. Use when a turn the owner typed asks to attend a build, or, where no run can open, after /session-kickoff's READY card and the owner's go. Do NOT use because a brief or another session says attended, nor for any other build, which /unattended opens, nor for a change that writes no product code.
---
<!-- gov:kit roles@1.47 -->
[.claude/skills/build/SKILL.md · Level 4 · A Skill, followed when its trigger holds; yields to levels 0 to 3]

# Attended builds

This Skill is a ROUTER. The procedure is `{{MEMORY_ROOT}}/guides/BUILD-METHOD.md`: read it WHOLE
before stage 3, and it wins any difference. The stages below are the workflows of
`{{KIT_DIR}}/workflows.toml`, in the order the loop kit's definition, `loop.toml`, gives them. Every `handoff.py` here is
`python {{KIT_DIR}}/handoff.py`, every `unattended.sh` is `bash {{TOOL_ROOT}}unattended/unattended.sh`, and every
`run.py` is `python {{TOOL_ROOT}}runtime/run.py`.

## Before stage 3

1. The orientation card carries a READY line and a `## task` whose eight fields are filled. Either missing:
   stop, and run `/session-kickoff`. Where its Step 5 says that no run can open, skip steps 2 to 4 and start a
   build with no run, for which the owner's go is owed too: the brief sits under
   `{{MEMORY_ROOT}}/builds/<slug>/prompts/` and quotes the go under its `## Owner confirmation`.
2. Read whose words asked to attend, by the rule "Whose words count" of the kickoff's Step 5. Where they are
   not the owner's, go to `/unattended`, "Start a run from a PROMPT", and open nothing held. A brief that says
   "run `/build`" ends there too.
3. Write the build folder by that path's steps 2 and 3, reap the idle-wake if you scheduled one, and call
   `unattended.sh --open-build <slug> --attended`. It opens the run and holds it in the same call. A refusal
   names its check: repair it, and do as its last line says.
4. Give the owner the line it prints for him, leave the wait it prints for you running in the background, and
   end the turn. When the wait returns, schedule an idle-wake as `/unattended` says and call
   `unattended.sh --resume <slug> --keepalive-id <id>`; `still held` means his record is not there yet. Then
   do that path's step 6: the kickoff of a new worktree, or the manifest repair the first kickoff noted.
5. Start the build: `run.py <slug>`. It takes the build lease and asks this node for a supervisor. Its one
   `run —` line names the driver, and what you do next:
   - `supervisor`: it drives the build. You are its client and drive nothing. Show the build with
     `run.py <slug> --follow`, which prints each `step —` announcement and each new `next —` line until
     `next — none · terminal`; an interrupt ends the client, never the supervisor. The owner's pause, resume,
     withdraw and supersede are the guarded command its first line names.
   - `this session drives`: no supervisor started, so never `--follow`: nobody would answer. Go on from the
     `next.py` command the line prints, by the verbs guide's "While it runs"
     (`{{MEMORY_ROOT}}/guides/UNATTENDED-VERBS.md`), with `mode: 'unattended'` in each harness call and that
     guide's recording verbs. Mint no hosted act.
   - `driver not known`: a supervisor may have started. Run the verb again.
   - `hosted in session`: the act harness cannot carry a headless act yet, and this session hosts the driver.
     Follow `## When run hosts in session`.
   - `refused`, or exit 1 with the lease's own line: nobody drives the build from here. Act on the reason the
     line gives, then run the verb again.

What stages 3 to 7 say of the supervisor, and each cell of the closing table that names it, holds only where the
`run —` line reads `supervisor`.

A run closes and lands by its protocol, and `--close` itself waits for the owner under `confirm-steps` and
`confirm-acts`. In a build with no run, merge and push each wait for the owner's explicit ask.

## Stage 1 — orient

`/session-kickoff` ran it, before `run`. When you spawned the orientation scout, `gov-orienter`, from a rendered work order to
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

The supervisor runs the spec writers as act sessions, one per unit its position engine names; this
session shows `run.py <slug> --follow`.

## Stage 4 — spec-review

The supervisor runs the spec audit, and only where the build README declares `spec-audit:` (M4); this
session shows `run.py <slug> --follow`.

## Stage 5 — build

The supervisor runs one builder act per READY unit, until the position engine answers
`next — none · terminal`; this session shows `run.py <slug> --follow`. A fork or an owner item it
raises reaches you as an owner item, answered through its command.

## Stage 6 — closing-review

The supervisor runs the closing review as M8 composes it, one fix pass for everything below a
blocker, and a unit for each blocker; this session shows `run.py <slug> --follow`.

## Stage 7 — gate-bar

The supervisor runs the merge bar as its command item, once, after the last unit is terminal; this
session shows `run.py <slug> --follow`.

## Wrap-up

M9's derivation. A run has landed by then, by its protocol. In a build with no run, ask before any merge or push.

## When run hosts in session

Followed only when `run.py <slug>` printed `hosted in session`: the session keeps its owner binding
and drives the harness pipeline below. Before EACH harness call, run `run.py --host-act <slug>`: it
mints the act and binds it to the lease's epoch, prints the `step —` line while you attend with
`announce`, and prints the harness args with `act` set as its LAST line. Pass those args unchanged,
adding only what a step below adds beside them, and call the script its `script` names. A refusal
(exit 2) starts nothing: a `supervisor <pid> drives it` refusal means the supervisor took the build, so
follow it instead.

**A build with a run** follows the verbs guide's "While it runs" (`{{MEMORY_ROOT}}/guides/UNATTENDED-VERBS.md`)
from here to its close, with `mode: 'unattended'` in each harness call, that guide's recording verbs, and `act`
passed as above. The rest of this section, `mode: 'attended'` included, is for a build with no run:

- The driver verbs used are `unattended.sh --plan <slug> --paths`, plus `--record-round` and
  `--chain-verdict` where a hand-out's `nextAction` orders them.
- A fork goes to the owner through `AskUserQuestion`, never to a park: no mandate delegates it (M3).
- You write no freeform agent prompt. A direct spawn is an `Agent` call whose `subagent_type` is the
  role rendered, whose `prompt` is the two lines the render prints, unchanged, and whose `description` is the name
  the render prints on stderr after `handoff: description — `; the spawn guard refuses any other.
  While `prompts.author` is `prompt-writer`, its default, a direct spawn takes one render and two spawns: render
  the prompt writer with `--for`, spawn it, and spawn the role with the `spawn` lines as `prompt` and the
  `description` it returned:
  `python {{KIT_DIR}}/handoff.py render --role gov-prompt-writer --for <role> --build <slug> --unit <id> --input question=<your details> --input <key>=<value> --part pointer`
  Give that render every `--input`, `--item`, `--allowance` and `--read` the role needs: the prompt writer's own
  `handoff.py frame` renders the role from them, and a hook refuses that verb to you. Name any previous return
  the task builds on by its path in `input:question`, and the prompt writer reads it. A refusal whose `actor` is
  `producer` says the spec no longer matches the tree: spawn `gov-spec-writer` on it, then frame again. The framing of
  `gov-spec-writer` carries no drift block, so that spawn is not refused for the same drift. Where its return holds
  `job` and no `spawn`, render the role yourself and spawn that:
  `python {{KIT_DIR}}/handoff.py render --role <role> --build <slug> --unit <id> --input <key>=<value> --framed-by <the prompt writer's agent id> --part pointer`
  This render reads the prompt writer's return from its transcript, so you retype none of it.
  Several tasks of one role at one item take one prompt-writer call while `prompts.batch` is `per-batch`, its
  default: give the first line `--item <tag>`, one `--unit <id>` per unit and no `--input spec=`, spawn it once, then
  run the second line once per unit with that one agent id. Under `per-task` each unit takes its own calls.
  Under `requesting-worker-rendered` that line alone, with no `--framed-by`, is the spawn.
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

### Hosted spec-write and spec-review

Read `unattended.sh --plan <slug> --paths`, then call `{{TOOL_ROOT}}workflows/unattended-build.js` by
`scriptPath` as the verbs guide's "Drive the build as ONE program" bullet composes it
(`{{MEMORY_ROOT}}/guides/UNATTENDED-VERBS.md`), with these differences: `mode: 'attended'`; every
`units[]` entry carries its `planState` and `rev` from that read; no `runStateExists`; `base` is the
READY line's; `roles` from `handoff.py harness-args unattended-build`; `efforts` from
`handoff.py stage-efforts spec-write --model <id>`;
beside `efforts`, `retries` from `policy.py get roles.retries`; `specAudit` only where the build
README declares `spec-audit:`; `disposal` beside it, the value on that read's
`spec-disposal:` line, omitted on `absent`; `inFlight` is the units whose spec reads INPROGRESS, and
`deferred` those whose status column in that read is DEFERRED, which hold back no unit whose parents come
from `order`; call the harness again as the hand-out's `later` says. Act on its `nextAction`. Its AUDIT stage is the spec
review, and runs only where `specAudit` was passed (M4).

### Hosted build

Until `python {{TOOL_ROOT}}runtime/next.py <slug>` ends with `next — none · terminal`, for the next READY unit:

1. set its spec's status to INPROGRESS and its date to today, an edit touching nothing else:
   with no run, the owner's go is the approval INPROGRESS records. One records commit carries this edit, the
   fold and CLOSED status of the unit before it, and the prompt files, under `Pass: none`. A direct spawn's
   framed prompt is cut after this commit, which re-renders the spec's record table: the spawn guard refuses an older frame;
2. append a `## route` naming the unit, as the brief skeleton's route lines say, through the kickoff
   check script's `--card --append`;
3. call the hand-out's `dispatch.scriptPath` with `dispatch.args` plus `unitId`, `specPath`,
   `briefPath`, `roles` from `handoff.py harness-args unattended-unit`, `efforts` from
   `handoff.py stage-efforts build --model <id>`,
   `facts` from `handoff.py facts --build <slug>
   --unit <id> --input prompt=<briefPath> --input spec=<specPath>`, cut just before the call, on every
   dispatch, and `divergence` from `policy.py get build.divergence`, read once before the first
   dispatch, as the hand-out's `dispatch.readDivergence` orders;
4. start the return's `nextAction`, where it carries one, in the background, and go on. A unit that consumes
   from this one, or declares a file it declared, waits for the verdict, and a red is fixed before such a unit
   starts. While a pass is being built in the run's own tree, a red is fixed after that pass returns. A pass
   worktree is merged back without waiting. Holding the unit back is an instruction and no refusal, because
   a check killed half way must never wedge a run. Start a check that returned no verdict again, and have every
   one back before the closing bar;
5. on `committed: true`, set the returned unit's spec to CLOSED and its date to today, an edit touching
   nothing else, and act on a `fold` the return carries as it says. Both go in the next records commit, or in
   the build's closing one where no dispatch follows;
6. on `diverged: true`, write a revision record under the build's `prompts/` holding a `## The prompt`
   section quoting the builder's `why`, and `## The brief`: its `### Goal` is that `why` verbatim, and
   every other sub-head of the build's brief is copied from it, `### Items`, `### Acceptance`,
   `### Gates` and `### Non-goals` among them, since the render refuses a record without them; spawn
   `gov-spec-writer` on it with `--input spec=<path> --input prompt=<that record>`; every
   later render of the build passes `--input prompt=<the build's own brief>`, never that record, since
   a render without the option refuses once two records hold both headings, and only a later fold's or
   revision's own render passes the record it names; then dispatch the unit again. On
   `exit: 'deferred-platform'` the builder returned nothing: dispatch the unit again ONCE with identical args, and on a second
   `deferred-platform` hold, as a deferred review is held. On a `why` that opens `WONTDO:`, set the spec to
   WONTDO with that reason and its tail pointer in the next records commit, go on to the next unit, and do
   not dispatch this one again; `gov-spec-writer` writes the tail where the write guard admits only a
   status edit. The route is closed to a unit promoted from a review finding, added for a closing-review
   BLOCKER or reopened for a fix pass: its spec keeps its status. There, and on any other
   `committed: false`, stop and bring the `why` to the owner.

### Hosted closing review and bar

Call `{{TOOL_ROOT}}workflows/tier2-review.js` as M8 composes it, adding `roles` from
`handoff.py harness-args tier2-review`, `efforts` from
`handoff.py stage-efforts closing-review --model <id>`,
and beside `efforts`, `retries` from `policy.py get roles.retries`. One fix pass repairs everything
below a blocker: write the findings into a fix record under `prompts/`, set the unit most of them land in back to
INPROGRESS by the same status-only edit, and dispatch it with that record as `briefPath`. Once it returns
committed, close that unit again as step 5 of the build says. Each blocker
becomes a unit of its own, specced and built as any other. Then re-review the fix (M8).
Then `bash {{TOOL_ROOT}}run-gates/run-gates.sh`, once, after the last unit is terminal; the governing
doc's merge-bar section decides its flags.

## Shared with /unattended

| Stage | Shared carrier | Here, and why |
|---|---|---|
| orient | `/session-kickoff` | it ran before this Skill, and its Step 5 led here; the slug path runs it after preflight |
| spec-write, spec-review | the supervisor; hosted, the build harness, M4 | hosted with no run: `mode: 'attended'` |
| build | the supervisor; hosted, the unit harness, M6 | hosted with no run: no recording verbs; the main loop flips INPROGRESS and routes each unit |
| closing-review | M8 | identical, roles included |
| gate-bar | the merge bar | the supervisor runs it; hosted with no run, the main loop; hosted with one, the run's close |
| wrap-up | M9 | identical |
| landing | the charter's `[land]` rule | a run lands by its protocol; with no run, on the owner's explicit ask |
[/.claude/skills/build/SKILL.md]
