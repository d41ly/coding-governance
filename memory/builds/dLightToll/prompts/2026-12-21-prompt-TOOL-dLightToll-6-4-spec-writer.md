**Serves:** log TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-6

# gov-spec-writer handoff — TOOL-dLightToll-6

<!-- gov:handoff role=gov-spec-writer build=dLightToll unit=TOOL-dLightToll-6 item=- path=memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-4-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=a8f96db081cb -->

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
[memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLightToll`, unit `TOOL-dLightToll-6`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fold the deviation record that brief:goal names into the CLOSED spec of TOOL-dLightToll-6 named under input:spec, as brief:goal and brief:items say. Read that spec in full first. Then make one rev bump, rev-3 to rev-4, and leave the status header's date as it is. Add one section 9 line that names the record by its file stem, and rewrite the section the record's `Departs from` names to its `After`. Change no status, criterion label or criterion number. Then run your four gates over the spec and fix every finding.

Framed by: memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-3-prompt-writer.md task-sha=fa78bac13064

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
The record below departs from the revision of unit 6's spec that its fix pass built. `build_records.py fold` answered that the spec writer folds it, because it rewrites a section, so the spec writer folds it.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
FOLD: fold `memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-6-deviation-3.md` into the CLOSED spec of TOOL-dLightToll-6: one rev bump from rev-3 to rev-4, the status header's date left at 2026-12-21, one section 9 line naming the record by its file stem, and the section it departs from rewritten to its `After`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
1. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md`, rev-3 to rev-4, folds `2026-12-21-build-TOOL-dLightToll-6-deviation-3.md` [planned TOOL-dLightToll-6]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
- D1 The spec reads rev-4 in its status header, and its section 9 names the record's file stem.
- D2 Section 4's files-touched passage names the third shared row the record's `After` names, and no sentence left in the spec contradicts it.
- D3 `git diff --stat` shows the spec alone.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
The spec writer's own gates over the spec. A figure the record carries into the spec is pinned as the writing-practice leg's pinned-facts arm asks, or left to the record the section 9 line names.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fold.md@cc3bea679006 class=claimed -->

```
- Any code, any record, any index, and any other spec.
- The generated `gen:spec-records` block, which the main loop renders.
- A status change or a renumbered criterion.
- A commit: the main loop commits.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md@8f5afcacc007 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:4bee679f6bf3:283832cbee37 class=witnessed -->

```
not searched — no reuse scout record of dLightToll names TOOL-dLightToll-6

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/dfdb8fa6-2621-489b-81ea-f800d2ababa5.md; it is neither copied nor pinned here.
```

### card:route

build dLightToll · unit TOOL-dLightToll-6 · spec memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md

### framing:population

The one spec that brief:items lists for TOOL-dLightToll-6.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

Keep going until brief:acceptance D1 to D3 all hold, your four gates pass over the spec with no finding left, and the unit is listed in your return as authored or refused with its reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-4-spec-writer.md]
