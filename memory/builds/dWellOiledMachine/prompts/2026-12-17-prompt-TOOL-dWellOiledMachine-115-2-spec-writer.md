**Serves:** log TOOL-dWellOiledMachine-115
**Caused-by:** TOOL-dWellOiledMachine-115

# gov-spec-writer handoff — TOOL-dWellOiledMachine-115

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-115 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-2-spec-writer.md role-sha=f481a5bda682 task-sha=070b8e42418a -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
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
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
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
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-95 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-95.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-115`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Run wave 3a of the amendment tree's spec passes as `brief:goal` and `brief:items` state it. Read the amending units' specs whole at their current revs, then apply each unit's edits to the target specs it names. Give each target one rev bump and one §9 line, and fold by M3 any item whose text has already moved at HEAD. Edit only the target specs. A sibling spec writer is editing the rest of wave 3 at the same time, spec 108 among them.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-1-prompt-writer.md task-sha=f08cee5f6e5c

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
Units 96 to 126 are five rounds of promotions-audit amendments. Each round rewrites specs of the round below it
"before that unit's pass", and the tree bottoms out in code units 94 and 96. The run applies the tree's spec passes
top-down first, specs ahead of builds as the owner directed, and builds bottom-up in roster order afterwards (the
records commit f219dc3bc decided both). This is wave 3a: units 113, 114 and 115, whose targets are specs 98, 99, 100, 101, 102, 103, 104, 105 and 106 and 107.
Waves 1 and 2 already amended specs 110, 113, 114, 115, 120 and 121, so read them at their current revs. Spec 108 is the other half of wave 3, written by a sibling spec writer in parallel: apply none of 115's edits to spec 108, and edit no spec outside your targets. None of the targets is built.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
1. Read specs 113, 114 and 115 whole, at their current revs (an earlier wave may have amended them), and apply each one's
   edits to specs 98, 99, 100, 101, 102, 103, 104, 105 and 106 and 107 exactly as its Scope and Design state them. Where two units edit the same passage, apply
   them in roster order, and make the later one land on the earlier one's text.
2. Give each target spec one rev bump, with one §9 line naming every unit applied to it.
3. Where an item's text no longer matches the target at HEAD, because an earlier rev of the target already moved,
   fold it by M3 and record the fold on that §9 line. Hand back only an item that cannot be applied at all.
4. No target in this wave is CLOSED, so no amending spec is edited.
5. Leave every status word as it is. Do not edit an amending spec except as item 4 allows: its own later pass
   observes its ACs and closes it.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
- Each amending unit's §6 criteria that read a target answer as its pass expects at the new head. Record each
  reading in your return, and name the criteria left to the unit's own pass.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md@d7a69d33fbed class=claimed -->

```
- No edit to any spec outside the targets and what item 4 allows.
- No CLOSED spec is touched: a CLOSED spec is frozen (P19).
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@66c1f8ea1346 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@66c1f8ea1346 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-95 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-95.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

Amending units 113, 114 and 115. Target specs 98, 99, 100, 101, 102, 103, 104, 105, 106 and 107. Spec 108 is outside this pass.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

A sibling spec writer is editing spec 108 in parallel, so this pass leaves spec 108 untouched, including the edits unit 115 makes to it.

### framing:no-stop

The job is complete when every target spec carries its amending units' edits under one rev bump and one §9 line. Each amending unit's §6 readings of its targets must be recorded, with the criteria left to the unit's own pass named. `brief:acceptance` names two checks, and both must exit 0 on every spec edited. Hand back only an item that cannot be applied at all.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-2-spec-writer.md]
