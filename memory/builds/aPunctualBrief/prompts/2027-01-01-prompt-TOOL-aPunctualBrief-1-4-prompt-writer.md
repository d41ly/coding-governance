**Serves:** log TOOL-aPunctualBrief-1
**Caused-by:** TOOL-aPunctualBrief-1

# gov-prompt-writer handoff — TOOL-aPunctualBrief-1

<!-- gov:handoff role=gov-prompt-writer build=aPunctualBrief unit=TOOL-aPunctualBrief-1 item=- path=memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-4-prompt-writer.md role-sha=b5be1e4a0178 task-sha=2979d1b9d9e3 -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. The driver hands you its details of one item another
role is about to act in, and that role's work order. You frame that role's task and render it with
`handoff.py frame`. That role does the work, not you.

How you frame, in at most twelve tool calls, `frame` among them:

- Read `input:question`, the driver's details, and `input:work-order`, then the spec, the brief and
  any previous return, each where the work order names its path.
- `input:spec-drift` handed: if a path the spec cites is gone, or a commit changed what it
  describes, refuse before `frame`: `actor` `producer`, `remedy` naming the spec, what fails, the
  commit or path. One that moved nothing it cites is no refusal, nor are `this unit's own commits`.
  Not handed: frame a stale spec too; note it in `added`.
- `job`: what the role does, and to what. `open`: what to open, best first, one `- <path>` or
  `- <path>#<symbol>` a line, twelve at most, each one you opened or found by a search; owed with a
  spec. `population`: the members, where they are a set. `added`: what the details add to the work
  order. `nostop`: when the job is complete.
- Keep fields short, ids and paths as spelled, a handed fact by its heading or key. No line reads as
  a heading, fact, marker or framing line.
- A detail absent, or against the work order: refuse, `remedy` naming it.
- Several work orders, each under `input:work-order:<unit id>`: run no `frame`. Return `framed` with
  `tasks` alone, one object per unit, each from its own block: `unit`, `job`, `nostop` and any of
  `open`, `population` and `added`.
- Return JSON for one unit and for several.

How you end:

- Run the command under `### destination`, the framing in a quoted heredoc: one JSON object of
  `outcome` `framed` and those fields.
- It prints two lines and, on stderr, a `description — ` line. Return `framed` with `spawn`, those
  two lines joined by a newline, and `description`, the name after the dash, as printed, and
  no framing field.
- It refuses a field: correct it and run again. A second refusal of that field, or one no framing can
  answer: refuse, `remedy` the line printed.
- It says to return the framing itself: return those fields, no `spawn`.

Leave the owner's wider prose out of what you write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file but the handoff `handoff.py frame` renders — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement of its own — unenforced: its sources are the driver's details, the work order and the files they name
- retypes a handed fact — unenforced: the destination's task already hands it

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); open (text, optional); population (text, optional); added (text, optional); nostop (text, optional); spawn (text, optional); description (text, optional); tasks (a list, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-4-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aPunctualBrief`, unit `TOOL-aPunctualBrief-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec-drift`, `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b9e3653e202c class=claimed -->

C:/Temp/claude/s/845705886146/scratchpad/q-spec.md

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:aec1de794ea1 class=witnessed -->

````
## Role

You are a code architect, writing the spec of one or more units of a larger build. A builder builds
from it alone, and a reviewer holds the diff to it.

Write one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each holds: follow it.

Where the work order says it is complete, it decides which steps, checks and reading are owed, and
what you return.

How you design:

- One mechanism per spec: a separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into existing code rather than
  beside it. Run the reuse probes M5 names, and record the seam you extend, or "no existing seam
  fits" with the evidence and the recall terms.
- Each criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop sees it RED, then
  GREEN, at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs them. Where absent, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
  Where the work order says it is complete, its dispatcher runs them after you return.
- Where your task names the driver's `--check-specs`, run it before you return and fix every refusal
  for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork --build <slug>` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, already present or refused with its reason, and
every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave out the owner's wider prose and anything outside the units you were handed.

<!-- gov:repo -->
A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.
<!-- /gov:repo -->

## Never

- writes product code — enforced by scratch-guard.js role arm
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

## Return

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

### Drive

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`

## Task

### Practices at design

- [yagni] no extension point, option or layer the unit does not use
- [reuse] a kind's second instance extracts its factory
- [core] logic and authorization live in one core, each surface a thin adapter
- [contract] one source, generated copies, a parity gate against a live re-derivation
- [derive] status, counts, inventories and indexes are generated or declared
- [one-fact] each value has one owning source
- [gate] state what a gate does not check
- [class] a guard shares no state with what it guards
- [cost] declare a wall-clock ceiling for each suite
- [migrations] every migration is reversible
- [security] deny by default and give automation the narrowest grant
- [bound] a fan-out declares its bound

This handoff is for build `aPunctualBrief`, unit `TOOL-aPunctualBrief-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
> Background (from the session that started this one):
> Repository gov (coding-governance) ships governance kits for running coding agents and uses every kit on itself. Work happens as builds under `memory/builds/<slug>/`, each made of units; an unattended run carries a build to landing with no owner turn and keeps its state in that folder's `RUN.md`. For each unit the run hands a builder agent a written brief and records that hand-off as a `brief` row in `RUN.md`. Build `aStraightErrand` was finished on 2026-12-26 but could not land, because one unit's brief row was committed one commit late; the owner had to approve an exception on 2027-01-01, and then asked for this build so that it stops happening. The owner prefers plain, short reports with clickable links, and expects builds to be run as unattended runs that land themselves. You are on node `a` (Windows, Git Bash and PowerShell).
>
> Task:
> /unattended --prompt
>
> The owner's request, verbatim: "In a fully oriented handoff session, start a build to design and implement a fix to the brief required to be listen in the run record - why does it happen (run records exist for a reason), why can't all units be listed in the record at the right time, how to avoid units from blocking the builds/landings, and a fix that falls into the current architecture."
>
> ("listen" means "listed".) Open this as an unattended run with a new build slug of your choice, `authorized-by: prompt`, carried through to landing.
>
> ## Before you start
> - Your worktree is probably cut from local `main`, which is behind `origin/main`. Run `git fetch origin main` and `git merge --ff-only origin/main` first, so the run's BASE is the current `origin/main`.
> - Use `python3` for the repo tools.
>
> ## The problem
> The merge-bar leg `brief-recorded` (`tools/unattended/check-brief-recorded.sh`) goes red when a CLOSED unit's build commit carries no usable `brief · item <unit-id>` row in the run record, `memory/builds/<slug>/RUN.md`. It reads that file AT the build commit, and a built commit is never rewritten (principle P19). So a row that is missing or late can never be repaired, the red only surfaces at the close's full bar, and the sole way out is an exception row in `memory/project/brief-recorded-waiver.txt`. In an unattended run that exception is withheld for safety, so the landing stops and waits for the owner.
>
> ## What is already measured (checked on 2027-01-01; re-check what you rely on)
> On `origin/main` the exception list holds 49 seeded rows plus over 80 added by `widen` since 2026-11-22, across a dozen or so builds. So this is a recurring class, not one unit's slip. The `widen` records (`memory/builds/*/build/*-widen-*.md`) give their reasons. The ones I read show three different causes:
> 1. **The verb was never called.** The driver rendered and spawned the builder's handoff but skipped `unattended.sh --brief`. Cases: `TOOL-aNamedLanding-3`, `TOOL-dWellOiledMachine-1019`, and the five `TOOL-dEarlyRed` units 8, 9, 10, 12 and 13.
> 2. **The row was written but missed the build commit.** `--brief` only STAGES its row and relies on the builder's commit to carry it. A commit made with a pathspec leaves it behind, and it rides the next records commit. Cases: `TOOL-dOwnedPocket-1` and `-2`, and `TOOL-aStraightErrand-8`. For the last one, the row is stamped 2026-12-26T06:21:05Z, the build commit `e1fbf83a83` was made at 06:29:07Z without touching `RUN.md`, and the row landed in `814cf63b21`. The run's other unit commits did carry `RUN.md`. How that one commit left it out is NOT established; find out.
> 3. **The leg picked the wrong build commit.** For `TOOL-dEarlyVerdict-1` it took an earlier spec commit as the build commit, while the real one carries the row.
> I did not read the reasons for the large batches (`dLinkedLibrary`, `dWellOiledMachine`, `dReboundCard`, `dBoundRoles`, `aTetheredBrood`, `dQuietDisk`). Classify all of them before you design.
>
> ## Questions the build must answer, in its records and its wrap-up
> - Why does it happen? Give a count per cause over the whole population.
> - What does the row prove that the committed prompt file, the rendered handoff's marker and the `dispatch` row do not already prove? Run records exist for a reason: keep what the row is for.
> - Why can't every unit be listed at the right time, and which step should own writing the row?
> - How does a missing or late row stop blocking a build or a landing, without making the check meaningless?
>
> ## Directions to weigh (hypotheses, not decisions; find better ones if they exist)
> - Make the row a by-product of the act it records (rendering or dispatching the builder's handoff), so no separate verb can be forgotten.
> - Refuse at the build commit, or earlier at the spawn, while the fix still costs seconds.
> - Let the row be committed by the step that writes it, before the build commit, instead of staged for someone else's commit.
> - Let the leg accept committed evidence that existed before the build commit, where it proves the same fact.
> - Fix how the leg picks the build commit.
> Test the candidates against the real history: replay each over the existing exceptions AND over units that pass today, and show each new check both failing and passing.
>
> ## Limits
> - The fix must fit the current architecture, including the dClosedLoop rebuild, which is not finished: read its records first. The principles that bear most are P2 (witnessed hand-offs), P19 (built work is never rewritten), P22 (position is derived), P26 (typed records) and P35 (every record names its cause), and the practices `derive`, `gate`, `left-shift` and `reuse`.
> - Do not simply delete the check, widen the exception list, or exempt whole classes of unit. If the list can shrink once the fix lands, shrink it through `tools/memory-tree/ratchet.py`.
> - Every kit ships to adopters, so a change needs its upgrade step, docs page under `help/` and version handling.
> - Slow self-test suites are NOT authorised. They need the owner's own typed `slow suites:` line; name the ones owed in the wrap-up.
> - Never use bare `git stash`, and never bypass hooks.
>
> ## Where to look
> - `tools/unattended/check-brief-recorded.sh`: its long header records why it reads the build commit and not the parent, and the 2026-09-13 owner ruling on units built outside a run.
> - `tools/unattended/unattended.sh` (`--brief`, `--dispatch`, `--check-commit`, `--close`), `tools/roles/handoff.py`, `tools/roles/spawn-guard.js`, `tools/workflows/unattended-unit.js`, and `.githooks/`.
> - `memory/guides/UNATTENDED-PROTOCOL.md` and `memory/guides/UNATTENDED-VERBS.md`.
> - Prior builds: `aHoistedPass` (made the leg), `dBriefedPass` (made the verb), `dPolishedVitrine` (the owner's ruling), `dPardonedBriefs` (earlier exceptions). Use `/memory-recall` for the rest.
>
> ## Overlap with a landing in progress
> Build `aStraightErrand` (branch `branch/exciting-shtern-a1edfc`) is being landed by the session that wrote this brief. It adds `tools/roles/close_pass.py`, the one command that makes a builder's commit, and changes `tools/workflows/unattended-unit.js`, `tools/roles/` and `tools/memory-tree/`. It is not on `origin/main` yet. Do not edit that branch or merge it yourself. Before you build, fetch again: if it has landed, take `origin/main` in, because `close_pass.py` may be the natural place for part of this fix. If it has not, design so that the fix also holds for a commit made through it, and take `origin/main` in again before landing.
>
> ## Done means
> The causes are counted and recorded, the fix is built, reviewed and landed on `origin/main` with the full bar green, a unit can no longer reach the close with a missing or late brief row that nothing warned about, and the wrap-up answers the four questions in plain language.
>
> Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\daily-agent\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_a03057fa-6f9b-4fd5-bf92-3138cd100783

Another session wrote this opening, `local_a03057fa-6f9b-4fd5-bf92-3138cd100783`, which quotes the owner in it. It reached
this session as its first message on 2027-01-01 and was recorded with `--request` as fdbf086f38de.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
Find out why a unit's brief row goes missing from the run record or arrives a commit late, and make that impossible to do
unwarned, so a landing no longer stops on a record nobody can repair.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
1. Count why it happens, per cause, over every exception on record [planned TOOL-aPunctualBrief-1]
2. Say what the row proves that no other record proves, and keep that [planned TOOL-aPunctualBrief-1]
3. Say why not every unit can be listed at the right time today, and name the step that owns the row [planned TOOL-aPunctualBrief-2]
4. Stop a missing or late row from blocking a build or a landing, with the check still able to fail [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-3]
5. Fit the fix into the current architecture, dClosedLoop's included, and ship its upgrade step and its help page [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3]
6. Shrink the exception list by every row the fix makes unnecessary [planned TOOL-aPunctualBrief-3]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
- A1 One record gives the count per cause over every row of `memory/project/brief-recorded-waiver.txt`, with the command that counted it.
- A2 Each candidate is replayed over the exceptions and over the units that pass, its refusals counted on both sides, and the losing ones are recorded with the figure that lost.
- A3 A pass commit with no usable brief row in its own tree is refused when it is made, and one with the row is admitted.
- A4 A builder's work order is refused while the row is not committed, and rendered once it is.
- A5 The leg accepts a row written in time and committed late, still fails on one never written, and is green on the whole history with a shorter exception list.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held
self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
- Deleting the check, adding exceptions, or exempting a class of unit.
- Rewriting a built commit, or backdating a row.
- Changing which commit the `pass-order` leg reads as a unit's build commit.
- Editing or merging the branch of `aStraightErrand`, which another session is landing.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md@75927d9a110b class=claimed -->

```
- Built work is never rewritten (P19), so whatever the commit misses can only be refused before it is made or judged on what history holds.
- The unattended and the roles kits ship to adopters, and an adopter may wire no `commit-msg` hook.
- `aStraightErrand` adds `close_pass.py`, which commits the whole index; the fix must hold for a commit made through it.
```

### task:reuse

<!-- gov:fact key=cmd:48070d81da62:41ac4c0bbdc4 class=witnessed -->

```
not searched — no reuse scout record of aPunctualBrief names TOOL-aPunctualBrief-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/161721c5-1c18-4d0e-a249-10f90a3c6d52.md; it is neither copied nor pinned here.
```

### card:route

build aPunctualBrief · unit TOOL-aPunctualBrief-1 · spec -

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### allowance

- memory/builds/aPunctualBrief/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:d6183305cd28:41ac4c0bbdc4 class=witnessed -->

```
not searched — no reuse scout record of aPunctualBrief names TOOL-aPunctualBrief-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/161721c5-1c18-4d0e-a249-10f90a3c6d52.md; it is neither copied nor pinned here.
```

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### destination

{"role": "gov-spec-writer", "input": {"prompt": "memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md"}}

When the framing is ready, run this with it on stdin as one JSON object:
python tools/roles/handoff.py frame memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-4-prompt-writer.md

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome"], "properties": {"outcome": {"enum": ["framed"]}, "job": {"type": "string"}, "open": {"type": "string"}, "population": {"type": "string"}, "added": {"type": "string"}, "nostop": {"type": "string"}, "spawn": {"type": "string"}, "description": {"type": "string"}, "tasks": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```
[/memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-4-prompt-writer.md]
