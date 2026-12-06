**Serves:** log TOOL-dWellOiledMachine-35
**Caused-by:** TOOL-dWellOiledMachine-35

# gov-prompt-writer handoff — TOOL-dWellOiledMachine-35

<!-- gov:handoff role=gov-prompt-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-35 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-35-1-prompt-writer.md role-sha=05124eca6a8e task-sha=d413b2e3cd7c -->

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-21 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-21.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-35-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-35`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:dc2c470315c5 class=claimed -->

Frame the alignment of four specs, TOOL-dWellOiledMachine-35, -40, -55 and -60, in that order, as the population; the other four ids of brief:goal (-23, -73, -11 and -33) belong to a sibling writer.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:c843871d9558 class=witnessed -->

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
- Your three gates: the naming lexicon over your specs; memory hygiene's spec-format check as
  `check-memory-hygiene.sh --only 12 --spec <path>` over each spec you wrote, since the whole-tree
  gate reads tracked files only and grades every other spec for minutes; and, where this repository
  has it, the spec-token checker as `check-spec-tokens.py --spec <path>`. Fix every finding before you
  return.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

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
- runs a gate beyond its three — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve)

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-21 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-21.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]

This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-35`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
Eight units follow in build order: TOOL-dWellOiledMachine-23, -73, -11, -33, -35, -40, -55 and -60. Each was specced
at base 0689e7fa. Since then nineteen units are CLOSED, among them -1, -10, -13, -14, -15, -16, -17, -20, -22, -31,
-36, -61, -68, -69, -71, -72, -86 and -88, and unit 21 is in progress. Each closed unit built a shape that can
differ from what a later spec assumed, and each bare line citation into code has drifted. Three builder passes this
run handed back divergences a spec read at its build's base would have shown. Revise each spec in your population so
a builder builds and commits it from its own text at this base, with no hand-back.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
The specs to revise are `memory/builds/dWellOiledMachine/spec/*-spec-<id>.md`, one per id your population names.

1. Edges: for each consumes-from edge on a CLOSED unit, read the symbols that unit built in the tree and point the
   spec at them by `path#symbol`. Where the spec assumed a shape the unit did not build, a symbol it renamed, or a
   file that is gone, correct the spec to the built shape and say so in its revision-log line. Keep the design
   otherwise. An edge on an unbuilt unit stays as its spec states it.
2. Population and counts: re-derive every inventory, site list and PINNED count the spec makes at this base, and
   drop every path that no longer exists, wherever the spec names it.
3. Files touched names every path the change writes, renders included, and only paths that exist or that the unit
   creates. Add `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README if absent. Section 7's leg line is
   re-derived with `python tools/check-spec-tokens.py --legs-for <spec>`.
4. Re-cite every bare line citation into code, a record or a kit descriptor as `path#symbol`, a section heading or a
   blob-pinned line.
5. Where a spec's open question or fork is decided by the built base, settle it in section 8 under
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, the way spec 14 rev-7's F5 did.
6. Bump each spec's revision once, leave its status word `DEFERRED`, and add one revision-log line in the log's form
   naming the sections moved and this brief by its file stem. A spec that needed no change stays at its revision
   and is reported as already aligned, with the evidence.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over each spec, and leave both printing
   no finding.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
Each spec in the population names no file that is gone and no symbol the tree does not define, points each edge on a
closed unit at the symbols that unit built, carries no bare line citation, and either reads one revision higher with
its log line or is reported already aligned. Both commands under Gates print no finding over each.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md@c0cfd90aa154 class=claimed -->

```
No code. No spec outside the population. No status word moved, no unit added, retired or superseded. No change to a
closed unit's spec.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@1c52c1c3467f class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@1c52c1c3467f class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-21 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-21.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### allowance

- memory/builds/dWellOiledMachine/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dWellOiledMachine/prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-35-1-prompt-writer.md]
