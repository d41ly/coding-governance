**Serves:** log TOOL-dFreeFlow-15
**Caused-by:** TOOL-dFreeFlow-15

# gov-spec-writer handoff — TOOL-dFreeFlow-15

<!-- gov:handoff role=gov-spec-writer build=dFreeFlow unit=TOOL-dFreeFlow-15 item=- path=memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-2-spec-writer.md role-sha=727020cd4553 task-sha=a44b3765322f -->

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
- runs a gate beyond its three — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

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
[memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFreeFlow`, unit `TOOL-dFreeFlow-15`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the Tier-2 spec of unit TOOL-dFreeFlow-15 from the brief blocks you are handed (brief:prompt, brief:goal, brief:items, brief:acceptance, brief:gates, brief:non-goals), into memory/builds/dFreeFlow/spec/.

Framed by: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-1-prompt-writer.md task-sha=9e972e273c8f

### brief:prompt

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
TOOL-dFreeFlow-13's pass legs redded `positional` on four rendered handoffs, the prompt-writer and spec-writer
handoffs of TOOL-dFreeFlow-13 and -14. Each red is a citation the handoff copied, fenced, from the promotion
brief it was handed. The briefs are fixed at 7a24a8ef0; the handoffs cannot be: a spawned handoff is the record
of what its agent was sent, its marker pins the task's sha, and the next handoff's `Framed by:` line pins that
sha again. Adopted under `doc.build-method#m10-if-the-run-is-unattended` as a discovery of this run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
ADDED: `positional` grades a handed record's text where the record lives, never in the copy a rendered handoff
carries. A line inside the fenced block that a `<!-- gov:fact key=record:<path>@<blob> ... -->` line heads, in a
file under a build's `prompts/` folder whose first line is a `gov:handoff` marker, is not read as a file:line or
section citation, the way the symbol reader already reads only unfenced lines. The source record stays graded,
so the citation is still red exactly once, where it can be fixed.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
1. The four handoffs `2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer`, `-13-2-spec-writer`, `-14-1-prompt-writer` and
   `-14-2-spec-writer` stop redding `positional`, with no edit to them [planned TOOL-dFreeFlow-15]
2. A planted handoff whose handed block's source carries the same citation still reds once, at the source; a
   citation in the handoff outside every handed block still reds [planned TOOL-dFreeFlow-15]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
Definition of done: both items hold, the positional kit's own fixture or self-test plants each case, and its
docs state what the skip does not check. Testing criteria: `python tools/playbook/positional.py check` over the
tree at 7df155b76 reds the four handoffs and is green on them after; each new plant is observed red first at the
close.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suites of every kit touched, each run directly as its kit documents and outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`).
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md@ca9a6cf0a9d7 class=claimed -->

```
- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.
```

### task:reuse

Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/2c7e26dd-be0b-472b-a18e-3227ab213130.md; it is neither copied nor pinned here.

### card:route

build dFreeFlow · unit TOOL-dFreeFlow-15 · spec -

### framing:added

The spec's base is the build's base, 71ac11eeb. Ground every claim about current code at HEAD. The spec's order is 7. The main loop commits the spec, so you commit nothing.

### framing:no-stop

The job is complete when the spec of TOOL-dFreeFlow-15 holds every section its format requires, both brief:items are covered by criteria, and your three gates are clean over it. Return the unit as authored, as already present, or as refused with its reason.
[/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-2-spec-writer.md]
