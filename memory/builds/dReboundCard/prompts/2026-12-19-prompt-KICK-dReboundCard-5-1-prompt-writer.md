**Serves:** log KICK-dReboundCard-5
**Caused-by:** KICK-dReboundCard-5

# gov-prompt-writer handoff — KICK-dReboundCard-5

<!-- gov:handoff role=gov-prompt-writer build=dReboundCard unit=KICK-dReboundCard-5 item=- path=memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-1-prompt-writer.md role-sha=05124eca6a8e task-sha=e3b4809ed32e -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. You serve the cycle, not an item: the driver hands you
its details of one item another role is about to act in, and that role's resolved work order, and you
frame the task that role is handed.

You are not acting in the item in this pass. The role you frame for does the work, and you write
nothing to the repository. The renderer reads your return from your transcript and places each field
in the destination's task as its own block, so the driver retypes none of it.

How you frame:

- Read the driver's details under `input:question` and the destination's work order under
  `input:work-order`: its role, every input it is handed, its allowance and its return template.
- Compose the destination's task from those two alone. Point at a handed fact by its block heading or
  its key, as the work order spells it, rather than retyping it: the destination is handed that block
  too, verbatim.
- `job` is the task itself in the destination's terms: what it does, and to what. `population` names
  the members the job covers where they are a set. `added` holds what the details add to the work
  order, each stated once. `nostop` says when the job is complete, so the destination keeps on until
  then.
- Keep each field short, one fact in one place, with every id and path spelled as the driver gave it.
  A field holds prose alone: no heading, fact, marker or framing line.
- Where a detail the task needs is absent or contradicts the work order, return the refusal arm, its
  `remedy` naming what is missing.

Done means `job` and `nostop` carry the task, and every field carries the driver's details and the
work order and nothing else.

Return exactly the shape your task block or the driver's schema names: `framed` with `job`, `nostop`
and any of `population` and `added`, or the refusal arm. Leave the owner's wider prose out of what you
write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file in the repository — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement the driver did not hand it — unenforced: the framing carries the driver's details and the work order alone
- retypes a handed fact — unenforced: the destination's task already hands every fact the work order holds

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); population (text, optional); added (text, optional); nostop (text, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dReboundCard`, unit `KICK-dReboundCard-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:1b98a4915779 class=claimed -->

Frame one gov-spec-writer task that is handed unchanged to five writers, one per unit of this build, so name no unit, path or section of a spec in it: point at the writer's own input:prompt, the fold record whose Goal opens FOLD: and names the deviation records, and input:spec. The task: fold those records into that spec with one rev bump and the header's date set to 2026-12-19, one section 9 line naming each record by its file stem, and each section a record departs from rewritten to its After, also where another sentence of the spec still states the Before; no status, label or number changes; no other spec, no product code, no commit. Return the framing as your plain final message, not through a hand-back tool.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:85563d4f3537 class=witnessed -->

````
## Role

You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. That file owns the sections, the status header and what each section must hold: follow it
as written.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is a separate
  unit (the build method's M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Verify every claim about current code by reading that code, and cite where you read it in the
  form the spec format's writing rules give.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave the owner's wider prose, and anything outside the units you were handed, out of
what you write and return.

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

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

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

This handoff is for build `dReboundCard`, unit `KICK-dReboundCard-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
The pass of KICK-dReboundCard-5 committed 3 deviation records under `build.divergence: proceed-recorded`. Fold them into the unit's spec before the build's close, and return.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
FOLD: `memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-5-deviation-9.md`, `memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-5-deviation-10.md`, `memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-5-deviation-11.md`, the deviation records of KICK-dReboundCard-5's pass 30651640, into `memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md`: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names (§4 The arms; §6 AC12; §4 Files touched) rewritten to its `After`; no status, label or number changes.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
1. M1 (id 1) · R5's untracked-brief probe opens a path it never checks, and prints its remedy unquoted [planned KICK-dReboundCard-5]
2. M2 (id 9) · R5's remedy promises admission for a brief that the folder arm refuses next [planned KICK-dReboundCard-5]
3. M3 (id 3) · the tree cell locates its tree without `GIT_DIR` and reads its state with it [planned KICK-dReboundCard-5]
4. M4 (id 4) · the suite's assertion floor is not raised for the arms this build adds [planned KICK-dReboundCard-5]
5. M5 (id 6) · four of `--card --rebind`'s refusals and the in-lock door paths have no arm [planned KICK-dReboundCard-5]
6. M6 (id 7) · dReboundCard-1 AC4, the drift cell keeping the hook tree's HEAD, has no arm [planned KICK-dReboundCard-5]
7. M7 (id 8) · dReboundCard-3 AC3, a missing brief keeping the bare refusal, has no arm [planned KICK-dReboundCard-5]
8. L1 (id 5) · the checker's usage header omits `--card --rebind` [planned KICK-dReboundCard-5]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
Definition of done: every item above is closed as its finding's Fix states, each with the Left-shift gate the
finding names, or with a stated reason where no gate fits. The review names two new classes, a remedy probe that
opens an unchecked path and a remedy offered before the check that refuses it: each gets its gate or its
`memory/gotchas/` class. Testing criteria: each fixed behaviour has a probe that is red at e2b506d8 and green
after, and each new suite arm is observed red first at the close.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary; the manifest-check self-test, a slow suite, is not run without the owner's typed `slow suites:` opt-in, and is warned owed.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md@2f81c6a5bda7 class=claimed -->

```
- `tools/hooks/scratch-guard.js`, `tools/unattended/`, `tools/roles/handoff.py` and `tools/run-gates/`, owned by sibling sessions: a need there is filed as an ask.
- The card's sections and byte budget, the READY grammar, and the replay's `position —` cell.
- Any behaviour of units 1 to 4 beyond what an item above names.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md@7b3d55926a0a class=claimed -->

```
Handed by reference, not copied: read memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:4f008e1d89c6:12d14ee7100d class=witnessed -->

```
not searched — no reuse scout record of dReboundCard names KICK-dReboundCard-5

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/98141db0-f9d3-448f-b051-4b9ef41f957d.md; it is neither copied nor pinned here.
```

### card:route

build dReboundCard · unit KICK-dReboundCard-5 · spec memory/builds/dReboundCard/spec/2026-12-14-spec-KICK-dReboundCard-5.md

### allowance

- memory/builds/dReboundCard/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:aa379ac4774d:12d14ee7100d class=witnessed -->

```
not searched — no reuse scout record of dReboundCard names KICK-dReboundCard-5

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/98141db0-f9d3-448f-b051-4b9ef41f957d.md; it is neither copied nor pinned here.
```
[/memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-5-1-prompt-writer.md]
