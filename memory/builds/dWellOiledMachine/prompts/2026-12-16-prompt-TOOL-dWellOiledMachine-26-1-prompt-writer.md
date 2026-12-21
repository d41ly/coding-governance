**Serves:** log TOOL-dWellOiledMachine-26
**Caused-by:** TOOL-dWellOiledMachine-26

# gov-prompt-writer handoff — TOOL-dWellOiledMachine-26

<!-- gov:handoff role=gov-prompt-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-26 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-1-prompt-writer.md role-sha=05124eca6a8e task-sha=a7e9092739ed -->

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
- unit: TOOL-dWellOiledMachine-26 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-26.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-26`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:0a2ffc0c6f82 class=claimed -->

Revise spec TOOL-dWellOiledMachine-26 to rev-8 so it builds after unit 991's shape-line verb, from the brief.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:bef0a1b8795d class=witnessed -->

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
- unit: TOOL-dWellOiledMachine-26 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-26.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]

This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-26`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
Revise spec TOOL-dWellOiledMachine-26 to rev-8 so it builds after unit 991. Its builder handed it back on 2026-12-16 because
S2 calls `handoff.py shape-line`, which no build had built. Unit 991, adopted ahead of it, builds that verb and closes ask
TOOL-dBoundRoles-116. F5's owner pick (a) stands; only the verb's home moves from an ask of dBoundRoles to unit 991.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
1. S2 and §8 F5: name unit 991 as the builder of `handoff.py shape-line <head> --doc <path> --field <name>=<value>...`, add an
   `As built` note to F5 recording that the ask was filed as TOOL-dBoundRoles-116 on 2026-12-16 and is taken up by unit 991, and
   add 991 to §3's edges as a consumes-from. Keep F5's resolution (a) and the subprocess call; step.py still imports no sibling kit.
2. Move each stale citation to HEAD: `extract_microformat_shapes` is at `tools/roles/roles_lib.py:955`, `render_shape_line` at
   `tools/roles/handoff.py:2387`, the handoff verb list at `tools/roles/handoff.py:2667-2727`, and the charter fence at
   `coding-governance-agents.template.md:47-66`. Verify each against the file before writing it.
3. §4 Files touched: add the renders and checks the fence line moves, from unit 2's pass commit 942c274fc, which added the
   `next —` line to the same fence: `.governance/instructions.lock`, `tools/check-microformats.test.sh` and the codebase-map
   renders. Add `memory/guides/SESSION-KICKOFF.md`, whose `last-audit:` a template edit re-stamps.
4. Add a revision-log row for rev-8 naming this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
Spec 26 reads rev-8 with its Status still DEFERRED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and every new figure is pinned.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-shape-line-brief.md@8c476bb76cc9 class=claimed -->

```
- No change to S1, S3, S4 or the acceptance criteria beyond the verb's home and the moved citations.
- No edit to spec 991, which a sibling spec pass writes.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-26.md@d8f96856cf6a class=claimed -->

```
# TOOL-dWellOiledMachine-26 — the `step —` announcement before each act while attended, and once when attendance begins, rendered from `next` and the item's declaration

**Status:** DEFERRED · rev-7 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 59 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0304@498bf1e8 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-26-deviation-261.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-26-deviation-261.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-26-deviation-262.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-26-deviation-262.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer.md) | journal | — |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-26-2-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-26-2-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-26-3-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-26-3-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |

<!-- /gen:spec-records -->

## 1. Goal

Nothing tells an attending owner which step, item and role gov is about to take, or why: the
recommendation explains only a step's exit, and `notify.owner` only transitions and parks
(gap-orient-16, gap-register:147). The night pass fixes the announcement: before each act while
attended, and once when attendance begins, gov prints
`step — <build> · <step> · <item> · <role> · <why> · writes <set>`, rendered from `next` and the
item's declaration and never typed by a model
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md:97-99`). This unit
defines the shape once in the charter's micro-format fence, renders it from the position engine's
answer and the loop definition, writes it before each act the supervisor runs while the attendance
value announces, and arms KICK-dKeptSession-17's `announce` member, a stand-in until now.

## 2. Scope (IN)

- **S1** — The shape (I30), one definition in the charter template's fence
  (`coding-governance-agents.template.md:57-74`, `<!-- microformats -->`), beside unit 2's `next —`:
  `` `step — <build> · <step> · <item> · <role> · <why> · writes <set>` ``, rendered into `AGENTS.md`
  by the playbook kit and graded by `tools/check-microformats.sh` under its existing grammar.
  Observed by AC4.
- **S2** — The renderer, `render_step_line(position, item, definition)` in `tools/runtime/step.py`,
  for an `act` answer only: `build` the slug; `item` the answer's `next.item` and `step` that item's
  declared `step` tag (TOOL-dDeclaredLoop-12 S1); `role` the slot of an actor `role:<slot>`, else the
  actor as declared (TOOL-dDeclaredLoop-9 S1); `why` the engine's `reason` (TOOL-dDeclaredLoop-7, its
  data model); `set` the item's `allowance` as `resolve_item_declaration` resolves it
  (TOOL-dDeclaredLoop-9 S2), a role item's being its role's `writes`, read through the landed loop-kit
  verb §8 F4 names, `python <loop kit>/loop_lib.py declaration --item <tag> --json --root <repo>`
  (`tools/loop/loop_lib.py#run_declaration_command`): one line of sorted JSON, `derive_composed_declaration`'s
  object for the composed row, its `allowance` the field read; its exit 1 (an item no composed row
  declares, a root in no work tree, a definition that does not hold) and its exit 2 (usage) each refuse
  the line. The definition is read from the governing doc's fence and filled, its list marker cut,
  through the roles-kit verb §8 F5 asks, `handoff.py shape-line`, as `extract_microformat_shapes`
  (`tools/roles/roles_lib.py:252`) and `render_shape_line` (`tools/roles/handoff.py:708`) fill a shape
  today, so a value holding ` · ` cannot add a field and a doc with no `step` shape refuses, exit 2,
  naming the doc: the line is never composed from a guess or typed. Neither kit is imported: each verb
  runs as a bounded subprocess found through the inline `resolve_kit_dir` block (TOOL-dGroundRules-1 §4;
  PLAY-dOrderedCharter-7 :202-205), and a verb that refuses, or a kit not found, refuses the line, exit
  2, naming it. Observed by AC1, AC4.
- **S3** — The verb, `python tools/runtime/step.py <slug>`: it runs `python <loop kit>/position.py
  <slug> --json` (TOOL-dDeclaredLoop-7 S7) as a bounded subprocess, the loop kit found through the
  inline `resolve_kit_dir` block and its exit 2 (`invalid-input`) a refusal, and prints S2's line for an
  `act` answer; for any other answer it prints
  the terminal line `next.py --tail <slug>` prints (TOOL-dWellOiledMachine-2 S2) and nothing of its
  own. Exit 0, or 2 on a refusal. Observed by AC1, AC5.
- **S4** — Before each act while attended. The supervisor (TOOL-dWellOiledMachine-6 S1), on every `act`
  answer and before it launches the act or runs the command item, reads the `attendance` value and
  its `adds` (KICK-dKeptSession-17 S2) from the `breakpoints: attendance · <value> · adds <members>[ ·
  <member>: stand-in <owner>]…` line (its S6; `tools/loop/breakpoints.py`, `SAY`) of `python <loop
  kit>/breakpoints.py list --build <slug>` (TOOL-dDeclaredLoop-19), run as a bounded subprocess found
  through the inline `resolve_kit_dir` block. `list` prints that line only under a value whose `adds`
  is non-empty, so an absent line reads as `unattended`. The value `list` prints is the policy read
  `tools/loop/breakpoints.py#read_policy_values`, which knows no owner override at HEAD; the override
  enters that same line through TOOL-dWellOiledMachine-3 S8's re-point in
  `tools/loop/breakpoints.py#read_breakpoints`, so this unit reads no override itself (§8 F6). A refused list prints its refusal and announces nothing, and the act still
  launches. When the value's `adds` holds `announce`,
  it calls
  `write_step_announce(slug, line, value)`, which appends `<utc> <line> · attendance <value>` to
  `<git-common-dir>/gov/announce/<slug>.log` and prints the line, and only then launches. Under a value
  whose `adds` lacks `announce`, `unattended` the default, nothing is written. Observed by AC2.
- **S5** — Once when attendance begins. At each beat the supervisor compares the resolved value's
  `announce` membership with the `attendance` field of the slug's last announce line: when the value
  announces and the last line's value did not, or no line exists, it writes the current position's line
  once with the field `· begins`, S3's line for any answer, so an owner who starts attending learns
  what comes next before anything runs. A restarted supervisor reads the same log and announces no
  second beginning. Observed by AC3.
- **S6** — The arm. KICK-dKeptSession-17's `ATTENDANCE_INTERACTIONS` entry `announce`
  (`tools/loop/loop_lib.py`, its S6) changes from `stand-in dWellOiledMachine` to the armed answer
  `step.py`, in this unit's landing, so `python breakpoints.py list` names the member without a
  stand-in. Observed by AC6.
- **S7** — The page `help/runtime.md` gains a section on the announcement: the line, when it prints,
  where it is kept and the attendance values that turn it on. Observed by AC5.

## 3. Non-goals (OUT)

- The `attendance` key, its rows and the owner gates it places: KICK-dKeptSession-17. The attend and
  unattend requests and the `attendance override` record: TOOL-dWellOiledMachine-3.
- Showing the announcement in the owner's session, the supervisor's client: TOOL-dWellOiledMachine-25,
  which reads the announce log.
- Holding an act for the owner's confirmation: `confirm-acts` places an owner gate through
  dDeclaredLoop's breakpoint list (KICK-dKeptSession-17 S4); this unit only announces.
- Owner questions asked live: dFurnishedOrders' `ask-live` member.
- A per-act `notify.owner` push: the owner's channel is TOOL-dWellOiledMachine-48's.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-2` — `next —`, the answer the `step —` line is rendered from, and `next.py --tail`, which S3 prints for any other answer
- **consumes-from** `TOOL-dWellOiledMachine-6` — `supervise.py`, whose launch S4 precedes with the announcement and whose beat S5 reads attendance at
- **hands-off** `TOOL-dWellOiledMachine-25` — `step —`, the announce log the owner's session shows as the supervisor's client
- **consumes-from** external — TOOL-dDeclaredLoop-7's `position.py <slug> --json`, -9's actor grammar and the resolved declaration (the `loop_lib.py declaration` verb §8 F4 names, landed with TOOL-dBoundRoles-3), -12's item `step`, -19's `breakpoints.py list`, and KICK-dKeptSession-17's `breakpoints: attendance ·` line and `ATTENDANCE_INTERACTIONS`, each specced and unbuilt at base `0689e7fa`; a roles-kit shape-fill verb, asked in §8 F5

## 4. Design

### Evidence

- `git grep "step —"` finds prose only (scout B's row): no code prints a step line.
- The fence holds every micro-format, read by one extractor (`tools/roles/roles_lib.py:252`), and the
  roles kit already fills a fence shape by name with `render_shape_line` (`tools/roles/handoff.py:708`)
  for its `agent` and `returned` lines (`:816`): the same "derived, never typed" path.
- KICK-dKeptSession-17 S6 leaves `announce` a stand-in naming this build, to be armed "by changing
  its entry in `ATTENDANCE_INTERACTIONS` … in the same landing as its mechanism".

### The line, field by field

| Field | Source |
|---|---|
| `build` | the slug |
| `step` | the item's declared `step` (TOOL-dDeclaredLoop-12) |
| `item` | the engine's `next.item` |
| `role` | the actor's slot, or the actor (TOOL-dDeclaredLoop-9 S1) |
| `why` | the engine's `reason` (TOOL-dDeclaredLoop-7) |
| `set` | the resolved `allowance` (TOOL-dDeclaredLoop-9 S2) |

Example: `step — fx · step.build · item.build.unit · gov-builder · unit TOOL-fx-1 is designed and
unbuilt · writes product`.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `step —` | micro-format, the charter's fence | none |
| `step.py` with `<slug>` and `--fixture` | runtime kit file | none |
| `render_step_line`, `write_step_announce` | Python functions | `py.function`, OK |
| `<git-common-dir>/gov/announce/<slug>.log` | node-local log | none |

### Files touched (estimate)

- `coding-governance-agents.template.md`: the fence's `step —` line, rendered into `AGENTS.md` by the
  playbook kit
- `AGENTS.md`: the render
- `tools/runtime/step.py`
- `tools/runtime/supervise.py`: the announcement before each launch and the beginning check at the
  beat
- `tools/loop/loop_lib.py`: the `announce` member armed
- `help/runtime.md`

### Alternatives rejected

- **A journal class for the announcement.** The journal is a node-local machine record with a closed
  grammar; the announcement is owner-facing text the client tails, so it keeps its own log, which also
  carries the attendance value S5 compares.
- **A typed format string in `step.py`.** A second definition beside the fence; S2 reads the fence.
- **Announcing only role acts.** The design's announcement precedes each act, and a command item the
  supervisor runs is one (layer-runtime `[terms]`, the actor kinds).

## 5. Production-readiness checklist

- security — the line carries tags, a role, the engine's reason and a write class, never a payload or a
  secret; the log is node-local.
- perf / scale — one fence read and one line per act while attended; nothing while unattended.
- error / empty / loading states — a fence with no `step` shape refuses with exit 2 and the act is
  still launched, the refusal printed, since an announcement never blocks work; a non-`act` answer
  prints the `next —` line.
- observability — the announce log is the record of what was announced and when attendance began.
- risks — an owner attending through a session that does not tail the log sees nothing until the
  client of TOOL-dWellOiledMachine-25 lands; the log still holds every line.
- testing — the fixture plants under §6 and the arm in §7.
- migration — none: the default `unattended` announces nothing.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

The fixture is `python step.py --fixture --plant <case>`: a scratch build with planted loop rows,
`position.py` stubbed to answer `act` for `item.build.unit` with actor `role:gov-builder`, the
charter's fence, a planted `attendance` value and the supervisor's launch stubbed to record its order.

- **AC1** — When `--plant render` runs `python step.py fx`, it prints `step — fx · step.build ·
  item.build.unit · gov-builder · <the planted reason> · writes product`, and with a reason holding ` · `
  the field reads `, ` in its place.
  Red when: a field is typed instead of read, as a stub declaration with another `step` shows.
- **AC2** — When `--plant announce` sets `attendance` to `announce` and runs two beats with an act each,
  the announce log holds two lines, each written before the stub launch it precedes; when `--plant
  unattended` runs the same beats, the log is empty.
  Red when: the line follows the launch, or an unattended run writes one.
- **AC3** — When `--plant begins` runs one beat under `unattended`, then sets `announce` and runs three
  beats, exactly one line carries `· begins`, the first beat under `announce`; when the supervisor is
  restarted between the second and third, no second `· begins` line is written.
  Red when: a restart announces a second beginning, or the beginning is never announced.
- **AC4** — When `grep -n "step — <build>" coding-governance-agents.template.md AGENTS.md` runs, each
  file holds the one definition inside its fence; when `--plant no-shape` removes it from the fixture's
  doc, `python step.py fx` exits 2 naming the doc and prints no line.
  Red when: a line is printed from a doc with no `step` shape.
- **AC5** — When `--plant awaiting` stubs the answer `awaiting`, `python step.py fx` prints the `next —
  none · awaiting` line and no `step —` line; `grep -n "step —" runtime.md` names the line on the help
  page.
  Red when: a non-`act` answer prints a step line, or the page omits it.
- **AC6** — When `python breakpoints.py list` runs under `announce`, the line names `announce` with no
  `stand-in dWellOiledMachine`.
  Red when: the member still answers as a stand-in.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates` · `micro-format definitions` · `playbook render wiring` · `playbook render selftest` · `policy fixtures` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/step.py · covers AC1 AC2 AC3 AC5 · each plant run by `--fixture`, staged against a supervisor whose announcement call is moved after the launch and a beginning check that ignores the log · none

## 8. Open questions

- **F1 — May the charter template's fence gain the `step —` definition?** The fence is a governance
  carrier, and the clause names "the `step —` announcement". Rung 3, the grant lifting veto 2 for what
  the clause names. RESOLVED (agent, 2026-10-26, delegated): one definition in the fence. widens: none
  · relaxes: none · grants: PLAY-dClosedLoop-3 the `step —` micro-format in the charter template's fence
- **F2 — What is the line's `why`?** (a) The position engine's `reason` for its answer; (b) a purpose
  field on each item declaration. No item row carries a purpose (TOOL-dDeclaredLoop-12's data model),
  so (b) adds a field to every item row of another build's table; (a) is the answer `next` already
  gives. Rung 3, reuse of the parent seam. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none
  · relaxes: none
- **F3 — Which acts are announced?** (a) Every `act` answer the supervisor carries out, role and
  command items alike; (b) role acts only. Rung 1: layer-runtime `[terms]` makes a command item an act
  the supervisor runs, and the clause says "each act". RESOLVED (agent, 2026-10-26, delegated): (a).
  widens: none · relaxes: none
- **F4 — How does `step.py` read an item's resolved `allowance`?** `resolve_item_declaration` is a
  loop-kit function (TOOL-dDeclaredLoop-9 S2, `tools/loop/loop_lib.py`) with no read verb, and `loop_lib.py
  --check` prints every item's effective declaration only as a check's output (its §5). A kit imports no
  sibling kit (TOOL-dGroundRules-1 §4). Options: (a) an ask to dDeclaredLoop for a read verb, `python
  loop_lib.py declaration <item> --json`, printing the function's answer and exiting 2 on an unknown
  item; (b) a `requires_if` row on `tools/runtime/kit.toml` naming the loop kit and admitting the
  in-process call, since the supervisor drives that kit's engine on every beat; (c) parse `--check`'s
  output. (c) reads a check's text as an interface; (b) widens the runtime kit's import surface for one
  field. Recommendation: (a), the read-verb form dl7's `position.py --json` and dl19's `breakpoints.py
  list` already take. RESOLVED (owner, 2026-10-29): (a) the loop-kit read verb, asked. It is the verb
  TOOL-dBoundRoles-3 §8 F5 already asks, `loop_lib.py declaration --item <tag> --json`, printing
  `resolve_item_declaration`'s answer for one item and refusing an undeclared tag. As built
  (2026-12-03): the verb landed with TOOL-dBoundRoles-3 as `tools/loop/loop_lib.py#run_declaration_command`,
  `declaration --item <item tag> --json [--root <dir>]`, printing `derive_composed_declaration`'s object
  (the resolved `inputs`, `allowance`, `returns` and `source` beside `tag`, `actor`, `step`, `outcomes`
  and `witness`); it exits 1 on an undeclared tag, not 2 as option (a) put it, and 2 on usage. No ask is
  filed: S2 calls the landed verb. widens: none · relaxes: none
- **F5 — How does `step.py` fill the fence's `step` shape?** `extract_microformat_shapes` and
  `render_shape_line` are roles-kit functions, and no `handoff.py` verb prints a filled shape line: its
  verbs are `render`, `harness-args`, `stage-efforts`, `check`, `roster` and `agents`
  (`tools/roles/handoff.py:942-957`). Options: (a) an ask to dBoundRoles for a verb, `python handoff.py
  shape-line <head> --doc <path> --field <name>=<value>…`, printing the filled line or exiting 2 naming the
  doc or the field; (b) carry both functions in the runtime kit; (c) a `requires_if` row on
  `tools/runtime/kit.toml` naming the roles kit. (b) makes a second filler that can drift from the first
  on the ` · ` rule S2 relies on, which would need a parity row. (c) admits a sibling import for two pure
  functions. Recommendation: (a), so one filler stays. The ask the build run would file with dBoundRoles:
  "a `handoff.py` verb that fills one fence shape by name from given fields". RESOLVED (owner,
  2026-10-29): (a) the `handoff.py shape-line` verb, asked of dBoundRoles; the build run files it in
  the owning build's `BACKLOG.md`. widens: none · relaxes: none
- **F6 — Where does the owner's attend override enter the value S4 reads?** As built, `breakpoints.py
  list` prints the value of `tools/loop/breakpoints.py#read_policy_values`, a policy read with no
  override, and the rev-3 text read "the owner's attend override included" from that line.
  TOOL-dWellOiledMachine-3 S8 writes the override and answers it through `python <runtime
  kit>/lifecycle.py attendance --build <slug>`, re-pointing the breakpoint list's `attendance` read to
  that verb. Options: (a) one read, the list line, the override entering it when unit 3's re-point
  lands, so this unit reads no override itself; (b) the value from unit 3's `lifecycle.py attendance`
  verb and its `adds` from the loop definition's `[[attendance]]` rows, read through `loop_lib.py
  --check`'s `loop: attendance <value> · adds <members|none>` lines. (b) reads a check's output as an
  interface, the form F4 rejected, and adds a second attendance reader beside §10's "no attendance
  reader is written". Recommendation: (a), the re-point being unit 3's to state against the landed
  `read_policy_values`. RESOLVED (agent, 2026-12-04, delegated): (a), rung 3, TOOL-dWellOiledMachine-3
  S8 already states the re-point in `read_breakpoints`, which `breakpoints.py list` calls before it
  prints the `breakpoints: attendance ·` line, so (a) carries the override once unit 3 lands with no
  second reader; (b) reads a check's output as an interface, the form the owner's F4 pick rejected,
  and writes the attendance reader §10 says none is. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · S2, S3, S4, §3 Edges, §6's fixture, §8 (F4 and F5 added) and §10 moved: the loop kit's `derive_position`, `resolve_item_declaration` and `read_attendance` and the roles kit's `extract_microformat_shapes` and `render_shape_line` are no longer called in process. `position.py --json` and `breakpoints.py list --build` run as subprocesses, and the declaration and shape-fill verbs are asked (TOOL-dGroundRules-1 §4; PLAY-dOrderedCharter-7 :202-205). Source: the parents cross-check record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 62.
- rev-3 · 2026-10-29 · §8 F4 and F5 RESOLVED (owner) to (a) each, as each recommends; F4's ask is TOOL-dBoundRoles-3 §8 F5's own verb, filed once. S2 moved: it names both asked verbs. Source: the owner-forks brief `2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer`.
- rev-4 · 2026-12-03 · S2, S4, §3 Edges, §7, §8 F4, F6, §10 · S2 calls the landed `loop_lib.py declaration` verb, its object and exits 1 and 2 stated, and F4 records it landed with no ask filed; S4 parses the `breakpoints: attendance ·` line, an absent line read as `unattended`, and F6 opens where the owner's override enters; §7 gains `playbook render selftest`, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief and the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 32, 33.
- rev-5 · 2026-12-04 · S4, §8 F6 · F6 resolved (a), the override entering the list line through unit 3 S8's `read_breakpoints` re-point, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/step.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are the charter's micro-format fence with its one extractor
`extract_microformat_shapes` (`tools/roles/roles_lib.py:252`) and the roles kit's
`render_shape_line` (`tools/roles/handoff.py:708`), which already fill a fence shape by name, reached
through the verb §8 F5 asks for and never imported; dDeclaredLoop's `position.py --json` and
`breakpoints.py list`, run as subprocesses; unit 2's `next.py --tail`; the supervisor's beat and launch
(unit 6); and KICK-dKeptSession-17's `breakpoints: attendance ·` line and interaction set, whose stand-in this unit
arms. No format string and no
attendance reader is written. `python tools/codebase-map/reuse_lookup.py "render an announcement line
before each act from the position answer"` ranked `before`, `render`, `check_line` and `render_line`
by name stem; `render_line` is the journal grammar's, a different shape, and the shape filler it did
not rank, `render_shape_line`, is the one S2 uses. Scout B's row names it at `:708`, which holds at
this base.

Recall terms used: `python tools/memory-recall/query.py "how is the step announcement rendered before each act while attended" --terms "step announcement attended attendance announce next item declaration role writes stand-in ATTENDANCE_INTERACTIONS"`
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@4d4267474a28 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@4d4267474a28 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-26 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-26.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### allowance

- memory/builds/dWellOiledMachine/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-26-1-prompt-writer.md]
