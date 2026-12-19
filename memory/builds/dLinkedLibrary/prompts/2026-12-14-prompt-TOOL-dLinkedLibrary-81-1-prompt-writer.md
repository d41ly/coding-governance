**Serves:** log TOOL-dLinkedLibrary-81
**Caused-by:** TOOL-dLinkedLibrary-81

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-81

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-81 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-1-prompt-writer.md role-sha=05124eca6a8e task-sha=bdc8da7afdb6 -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-79 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-79.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-81`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:322dbdfba4d7 class=witnessed -->

`````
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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-79 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-79.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-81`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-81.md` (rev-4) to rev-5 at the run
branch's head `762399554`, so its build pass reads unit 79 as built and every other unit it reads as that unit now stands.
The status stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired,
carries no row, and if none is left to build, retire the unit instead, as units 57 and 75 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
- **R1 — unit 79 is CLOSED, merged at `66eba9d3a`.** Its rev-4 built, inside
  `tools/memory-tree/adopt_program.py#read_ci_jobs`, the credential read of every block applied to a job: GitHub's
  workflow-level `env:`, GitLab's top-level `variables:` and `default:`'s `id_tokens:` and `secrets:`, and Azure's
  pipeline-level and stage-level `variables:` and a job's `- group:` item, read as `group <name>`, with a block's
  reason last in a job's chain (79's section 8 F2) and the cases of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`. Read that code and 79's acceptance ledger as the
  contract this unit extends, and re-read each row against it. Say for each of S1 to S4 whether the item form it names is already read or refused there. The spec cites 79 by line range; those
  lines moved at 79's rev-4, so cite 79 by row id or its code by full tracked path instead.
- **R2 — every other row.** Re-observe each remaining row and criterion at `762399554`: a criterion already green there
  carries no row.
- **R3 — the mirrors.** The Edges block names units 79, 87, 88, 91, 94 and 99; say whether each still reads true of what this revision
  keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-5 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
- Unit 81 is at rev-5, or WONTDO with its retirement recorded in section 8; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-81` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md@d2b8302bbad5 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 81; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-81.md@8b3162bf674e class=claimed -->

````
# TOOL-dLinkedLibrary-81 — the CI census reads an Azure `variables:` list as a closed set of item forms, refusing any other

**Status:** DEFERRED · rev-4 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 32 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-811.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-811.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-812.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-812.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-86 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
finding **id 13 at HIGH**, report item **H1**. Id 34 shares the item and is its own unit,
`TOOL-dLinkedLibrary-82`.

`TOOL-dLinkedLibrary-79` S2 reads an Azure `variables:` list by two item forms, `- name:` and `- group:`.
Every other form is read by nothing: `- template: <file>`, which id 34 names, and the template-expression
items Azure also admits there, a conditional insertion `- ${{ if <cond> }}:` or an `- ${{ each ... }}:`
loop, whose nested items the reader never reaches. A form outside the two the reader knows is an
import it cannot read, and today it grades the jobs it applies to `importable`.

This unit turns the item read into a closed set: the forms the census reads are listed, and any item
outside the list refuses the jobs its block applies to. Id 34's unit gives `- template:` its own
reason; this unit makes the class deny by default, so the next unlisted form cannot pass either. It
repairs `TOOL-dLinkedLibrary-79` and builds one step after it (order 32).

## 2. Scope (IN)

- **S1** — The known forms. In `tools/memory-tree/adopt_program.py`'s `ci-job` class, an
  `azure-pipelines.yml` `variables:` block at any level 79 S1 names, and on a job, is read as one of two
  shapes. A list: each item at the list's own indentation opens with `- name:` (its `value:` and
  `readonly:` keys read as 79 S2 states), `- group:` (79 S2) or `- template:` (`TOOL-dLinkedLibrary-82`).
  A block mapping: each key a plain variable name, read as 79 S2 reads a name. Observed by AC1 and AC3.
- **S2** — Every other form refuses. A list item opening with any other key, or with `${{`, and a
  mapping key opening with `${{`, refuses every job its block applies to, scoped as 79 S3 scopes a hit:
  a pipeline-level hit refuses every job, a stage-level hit that stage's jobs, a job-level hit that job.
  Each reads `refused: unreadable variables item <form>`, `<form>` being `expression` for an item or key
  opening `${{` and the item's first key otherwise. A `variables:` whose value is a scalar on its own
  line, `variables: ${{ parameters.vars }}` say, refuses the same way with `<form>` `expression`.
  Observed by AC1 and AC2.
- **S3** — Precedence. `- group:` keeps 79 S2's reason. A `- template:` item keeps the reason unit 82
  gives it where unit 82 has landed, and reads S2's `refused: unreadable variables item template`
  until then, so the item never reads `importable` in either order of the two passes. Observed by
  AC3.
- **S4** — The plants, cases of `adopt_program.py --fixture --plant ci-census`, each a scratch tree of
  its own with two plain jobs, `publish` running `./publish.sh` and `test` running `npm test`, one
  before and one after the block where YAML allows: an Azure file whose pipeline-level `variables:` list
  holds `- ${{ if eq(variables['Build.SourceBranchName'], 'main') }}:` over a nested `- group:
  release-vars`; an Azure file whose pipeline-level `variables:` mapping holds a key `${{ if
  eq(parameters.release, true) }}:` over a nested `NUGET_API_KEY: $(nugetKey)`; an Azure file with two
  stages, the first holding a stage-level `variables:` item `- ${{ each v in parameters.vars }}:` and the
  second none, each stage holding the two plain jobs; and an Azure file whose pipeline-level `variables:` list holds only `- name:
  BUILD_CONFIGURATION` with `value: Release`. Observed by AC1 to AC3.

## 3. Non-goals (OUT)

- The `- template:` item's own reason: `TOOL-dLinkedLibrary-82` (id 34).
- Evaluating a template expression or a condition: the census stays a text reader, as 63 §3 keeps it.
- GitLab's and GitHub's variable blocks: 79 S1's rows for them are unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-79` — S1's Azure levels, S2's `- name:` and `- group:` reads and S3's scoping, which S1 and S2 close over every other item form (id 13)
- **hands-off** `TOOL-dLinkedLibrary-87` — S2's unknown-key and scalar branches and S3's interim template refusal, which unit 87 plants and stages red (id 1)
- **hands-off** `TOOL-dLinkedLibrary-88` — S1's closed set and S2's `unreadable variables item <form>` reason, which unit 88 extends to a flow-style value and item (id 27)
- **hands-off** `TOOL-dLinkedLibrary-91` — S4's plant trees, S3's "Observed by" claim, §5's user docs, its Rollout and §4's 79 cite, which unit 91's S1 to S5 and S30 correct at this unit's pass (ids 2, 28, 7, 25, 11, 17)
- **hands-off** `TOOL-dLinkedLibrary-94` — S1's list and mapping reading and S2's scalar branch, which unit 94 applies to a `variables:` value on the line after its key (id 22)
- **hands-off** `TOOL-dLinkedLibrary-99` — S1's item reading at the list's own indentation and S3's precedence keeping 79 S2's `- group:` reason, which unit 99 feeds from 94's locator for a list at the key's own indentation (id 24)

## 4. Design

### Evidence

- 79 S2 (`2026-10-27-spec-TOOL-dLinkedLibrary-79.md:46-53`): an Azure list item `- name: <NAME>` names its
  variable, and `- group: <name>` is an unreadable credential; no other form is stated.
- 72 S1 refuses `- template:` only under `stages:` or `jobs:`; 63 S2 refuses a step-level `template:`;
  neither reads an item of a `variables:` list.
- Azure's YAML schema admits a `variables:` list of `name`/`value`, `group` and `template` items, and
  template expressions `${{ if }}`, `${{ elseif }}`, `${{ else }}` and `${{ each }}` as list items or
  mapping keys at any of those levels.

### An Azure file after S1 and S2

```yaml
variables:
- ${{ if eq(variables['Build.SourceBranchName'], 'main') }}:   # S2: refused, item form expression
  - group: release-vars
jobs:
- job: publish
  steps:
  - script: ./publish.sh       # refused: unreadable variables item expression
```

### Rollout

Order 32 beside `TOOL-dLinkedLibrary-82`. Both write `adopt_program.py`, so BUILD-METHOD M6's clause 1
sequences the passes; S3 holds for either order, and neither unit's criteria read the other's plant.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4

### Alternatives rejected

- **Listing `- template:` as the one missing form.** It closes the instance and leaves the class: the
  next form Azure admits, or the expression items already admitted, passes unread.
- **Descending into an expression item and reading its nested items.** Which branch applies depends on
  the condition, which the census cannot evaluate, so the read would be a guess.

## 5. Production-readiness checklist

- security — closes the import of a job whose variables arrive through an item form the census does not
  read; deny by default.
- perf / scale — one test per `variables:` item, as before.
- error / empty / loading states — an empty `variables:` block refuses nothing.
- observability — each refusal names the item form.
- risks — a pipeline using a conditional variable item refuses its jobs; the owner may rule a job in.
- testing — S4's plants under `adopt_program.py --fixture`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/` from this unit: 79 S5's sentence names the blocks read, and the closed
  item set is the census's own reading of them.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both jobs of the
  tree whose pipeline-level list holds the `${{ if }}` item, and both jobs of the tree whose mapping holds
  the `${{ if }}` key, read `refused: unreadable variables item expression`.
  Red when: 79's two-form read leaves an expression item unread and a job reads `importable`.
- **AC2** — When the same plant runs, the jobs of the stage holding the `${{ each }}` item read `refused:
  unreadable variables item expression`, and both jobs of the second stage read `importable`.
  Red when: a stage-level hit reaches another stage's job, or misses one of its own.
- **AC3** — When the same plant runs, both jobs of the tree holding only `- name: BUILD_CONFIGURATION`
  read `importable`, and no job anywhere in the plant reads `importable` beside a `variables:` item whose
  first key is not `name`, `group` or `template`.
  Red when: the closed set refuses a known form, or an unknown form passes.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's four `variables:` item-form trees, the failing case staged by 79's `- name:`/`- group:`-only read · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, id 13 (HIGH, item
  H1, which id 34 shares).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 87, 88 and 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.
- rev-3 · 2026-10-27 · §3 · the hands-off edge to unit 94, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.
- rev-4 · 2026-10-27 · §3 · the hands-off edge to unit 99, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.

## 10. Reuse audit

The seam extended is 79 S2's Azure `variables:` item read inside `TOOL-dLinkedLibrary-8`'s `ci-job` class
in `tools/memory-tree/adopt_program.py`, with 79 S3's scoping reused for the refusal. `python
tools/codebase-map/reuse_lookup.py "refuse an azure job whose variables list holds an item the reader does
not know"` ranked `read`, `read_text`, `note` and `read_conf`, none a CI reader, so no existing seam fits
beyond the census being extended.

Recall terms used: `python tools/memory-recall/query.py "how does the census read an azure variables list item it does not know" --terms "census ci-job azure variables group template item expression refused credentials deny-by-default"`
````

### task:reuse

<!-- gov:fact key=cmd:3b239d5e3399:55306d129c3f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-81

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@c5b6c2932360 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-79 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-79.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````

### task:reuse

<!-- gov:fact key=cmd:6c0f89dc04eb:55306d129c3f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-81

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-1-prompt-writer.md]
