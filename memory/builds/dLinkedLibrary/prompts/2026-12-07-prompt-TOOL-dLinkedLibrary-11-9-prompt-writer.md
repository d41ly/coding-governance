**Serves:** log TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-11

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-11 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-9-prompt-writer.md role-sha=05124eca6a8e task-sha=396752513d7b -->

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
- unit: TOOL-dLinkedLibrary-11 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-9-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-11`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:2965367a2c59 class=claimed -->

What does S9 do about the ids: derivation once the pass may not write tools/memory-tree/gen_build_index.py, which paths leave Files touched, and does AC9's clause on the dUnstalledConvoy README still hold at the new base?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:c9b0253eb5fa class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-11 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-11`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-7) to rev-8 so its fourth
build pass can be dispatched. No builder ran: `unattended.sh --dispatch` refused the declaration rev-7's Files touched
gives, the item below. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
- **D7 — the pass may not write `tools/memory-tree/gen_build_index.py`.** `bash tools/unattended/unattended.sh
  --dispatch dLinkedLibrary --pass TOOL-dLinkedLibrary-11` with rev-7's paths, `memory/LIVE.md` left out, exits 1 on
  check 49: `--dispatch declares a generated index together with its generator ... memory/LIVE.md with
  tools/memory-tree/gen_build_index.py`. The generator pairing reads the unit's own open rows as well as its
  siblings' (`sibpaths`, from `read_open_passes`, in `tools/unattended/unattended.sh#verb_dispatch`), and a pass's
  declared set is the union of every row its key carries, which no later row narrows
  (`tools/unattended/unattended.sh#check_pass_open`). Unit 11's earlier dispatch rows in
  `memory/builds/dLinkedLibrary/RUN.md` (items `f61d2239`, `fedfc3b3`, `518c96e7`, `db928d51`) each declare
  `memory/LIVE.md`, so for this run unit 11 cannot declare the generator of that index, whatever its new row says.
  A second fact moves with it: the derived `ids:` line of `memory/builds/dUnstalledConvoy/README.md` already lists
  both ids the seeded home cites, rewritten by the records commit `dbe5a8357` because this build's own records cite
  them (DERIVED at `dbe5a8357`), so a pass that regenerates the index leaves that README as it stands without
  touching `tools/memory-tree/gen_build_index.py`. Settle what S9 does about the `ids:` derivation: (a) S9 keeps its
  `tools/memory-tree/corpus_ids.py` half alone, and `tools/memory-tree/gen_build_index.py`, its sentence in S9, its
  Files touched entry, its `New arm:` line and whatever AC9 says of it leave the spec; (b) the derivation half moves
  to a new unit of this build, dispatched apart from unit 11; or (c) another shape. Say whether AC9's clause on the
  dUnstalledConvoy README still holds as written at the new base, and re-derive the section 7 leg line for the paths
  that remain.
- List the item and this brief in the section 9 rev-8 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
- Unit 11 is at rev-8 with D7 folded; its section 9 rev-8 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-dispatch-refusal-brief.md@cd04b28e6c22 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 11.
- The unattended kit's dispatch rule; a defect in it is the closing report's, not this spec's.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md@ae70db67494a class=claimed -->

````
# TOOL-dLinkedLibrary-11 — the annotation resolve check's legacy and the untouched long comment blocks registered as ledger populations

**Status:** INPROGRESS · rev-7 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 14 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0248@8c261008 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-11-deviation-111.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-11-deviation-111.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-11-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-11-1-spec-reviewer.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-5-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-5-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-6-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-6-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-7-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-7-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-8-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-8-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-2-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-2-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-3-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-3-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Comment load is unbudgeted. The gap register's row gap-mem-18 measured comments at 41% of code bytes
and about 29% of commits adding a long block, PINNED there
(`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`). The
systems round set the budget in the Budget bullet of its `[design-annotations] Code annotations`
section (`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md`): a line
cap on a comment block a commit touches and a byte cap on a head line, both PINNED by that bullet
and carried as S1's two constants. The untouched legacy blocks over the cap are a ledger population
keyed by path and block anchor, and the resolve check's legacy is a second one, never a count a
drained block could offset (that bullet, and the retrofit record's section `[cross] Where retrofit
meets the five systems`, `memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md`).

This unit adds the budget arm and registers both populations through the ledger factory, so
`annotation-resolve-legacy` holds what the resolve arm finds unresolved at the seed,
`untouched-long-blocks` holds every comment block over the cap, and each shrinks only.

## 2. Scope (IN)

Landed preconditions this unit calls and does not build, each read at the run branch's head
`007a2dde4`, and those rev-5 moves re-read at `1cec0bb9d`. The ledger factory is `tools/lib/legacy_ledger.py`, carried byte-identical inside
`tools/memory-tree/legacy_ledger.py`, which this kit's checks import as `LL`
(`tools/memory-tree/ratchet.py` and `tools/memory-tree/check-arms.py` do). From TOOL-dWitnessedBar-13:
`tools/memory-tree/legacy_ledger.py#read_registrations`, `tools/memory-tree/legacy_ledger.py#read_ledger`,
`tools/memory-tree/legacy_ledger.py#read_home_state`, `tools/memory-tree/legacy_ledger.py#compare_counts`,
`tools/memory-tree/legacy_ledger.py#render_header`, `tools/memory-tree/legacy_ledger.py#render_malformed`,
`tools/memory-tree/legacy_ledger.py#carry_renames` and `tools/memory-tree/legacy_ledger.py#write_rows`.
From TOOL-dWitnessedBar-15: the seed verb, `tools/memory-tree/legacy_ledger.py#run_seed_cli` over
`tools/memory-tree/legacy_ledger.py#seed_population`. The kit copy's `__main__` runs `seed` alone, any other verb
printing its usage, as its module docstring says. The `read` and `carry` verbs are gov's own,
`tools/lib/legacy_ledger.py#cmd_read` and `tools/lib/legacy_ledger.py#cmd_carry` under its `main`, and
gov's lib dir ships nothing (that file's docstring), so an adopter's install has neither. From TOOL-dWitnessedBar-16: the `drift-pins`
population, a `[[ledger]]` table of `tools/drift-audit/kit.toml` homed at `memory/project/drift-pins.txt`.
From PLAY-dOrderedCharter-24 S7: `tools/memory-tree/design_lib.py#derive_pin_hash`. From this build,
TOOL-dLinkedLibrary-4, CLOSED at `f0246739a`: the arms and readers the table below gives as landed.

| Symbol | Landed shape |
|---|---|
| `tools/memory-tree/annotations.py#parse_note_line` | `(text)`, one comment line's text with its marker stripped, to a `Note`, a `NoteRefused` or None |
| `tools/memory-tree/annotations.py#scan_annotations` | `(root, rev=None)`, to rows `{path, line, word, tags, definition, target, refs, block_end, rule}` |
| `tools/memory-tree/annotations.py#read_scan` | `(root, rev=None, memroot=None, paths=None)`, to `(rows, comments, unprofiled)`, over `paths` where given, else the files one `git grep` of the head words finds; its `block_end` loop is a run of consecutive comment lines |
| `tools/memory-tree/annotations.py#derive_touched_blocks` | `(root, base)`, to `{path, line, block_end, headed}` per comment block a hunk of `git diff base` touches, its runs built inline |
| `tools/memory-tree/annotations.py#derive_defined_ids` | `(root, memroot=None, tracked=None)`, to `{"ids", "slugs"}`; called by `check_resolve` and printed by the `defined-ids --json` verb of `main` |
| `tools/memory-tree/annotations.py#check_resolve` | `(root, conf)`, to `(exit, lines)`; findings in the `<path>:<line> · <rule>` form, deduplicated per line and target; under `every-comment-ref` it reads `scan_comment_lines`' population, calling `read_scan` with `paths` every tracked path outside the memory root |
| `tools/memory-tree/annotations.py#check_grammar` | `(root, conf)`; under `required` its base is the conf's `ANNOTATIONS_BASE`, else `tools/memory-tree/coverage_join.py#resolve_compare_base`, and no base refuses with exit 2 |
| `tools/memory-tree/annotations.py#ARMS` | the arm dictionary `main` runs, each arm `(root, conf)` to `(exit, lines)`, `--only` admitting its keys and `--base` setting `tools/memory-tree/annotations.py#BASE_KEY` |
| `tools/memory-tree/extract_code.py#extract_comment_spans` | `(src, ext)`, to `[(line, text)]`, string literals excluded and docstring lines included; the kit's copy of `tools/lib/extract_code.py#extract_comment_spans` under the `extract_code` parity row |

From TOOL-dLinkedLibrary-44, CLOSED at `fbd9c860f` and merged at `f61d22393`:
`tools/memory-tree/annotations.py#scan_comment_lines`, `(root)`, yielding `(path, line, text)` for every
comment line of every tracked profiled file outside the memory root, through `read_scan` with `paths`
those files. `check_resolve` reads the same population through `read_scan` directly, and no function
calls `scan_comment_lines` at the head; `derive_long_blocks` (S3) is its first caller.

- **S1** — The budget arm. `check_block_budget(root, conf)` in `tools/memory-tree/annotations.py` is
  the `budget` entry of `ARMS`, with the `(exit, lines)` shape every arm has, so `annotations.py check
  --only budget [--base <rev>]` runs it. Its base comes from `resolve_arm_base(root, conf)`, extracted
  from `check_grammar`'s `required` branch, which calls it too, so the ladder lives once: the conf's
  `ANNOTATIONS_BASE`, else `resolve_compare_base(root)`, and no base is the refusal that branch prints
  today, exit 2. Each block `derive_touched_blocks(root, base)` returns that is longer than
  `BLOCK_MAX_LINES` lines is red, naming its path, its first line and its line count. Each note head
  line, a `scan_annotations` row whose word is `note`, whose text as `extract_comment_spans` yields it
  is longer than `HEAD_MAX_BYTES` UTF-8 bytes is red, naming its byte count. Beside `DEFINITION_MAX`,
  `BLOCK_MAX_LINES = 12` and `HEAD_MAX_BYTES = 160` are module constants PINNED by the Budget bullet.
  A block over the cap that no hunk touches is graded only as a row of `untouched-long-blocks`
  (S4). The summary line is `annotations: budget: <t> touched blocks · <l> long blocks · <k> findings
  · <h> legacy`. Observed by AC1.
- **S2** — The blocks and their anchor. `derive_comment_blocks(spans)` returns `[(first, last)]`, the
  runs of consecutive line numbers in `extract_comment_spans`' output; `derive_touched_blocks` and
  `read_scan` call it in place of the runs each builds inline. `derive_block_anchor(texts, at)` keys
  block `at` of one file, `texts` its blocks' first comment lines in file order: `derive_pin_hash` of
  `texts[at]`, followed by `#<n>` when an earlier block's first line hashes the same, `<n>` its
  ordinal counted from 2. It holds no line number, so a block that moves keeps its key. Observed by
  AC2.
- **S3** — The registrations. Two `[[ledger]]` tables join `tools/memory-tree/kit.toml` under one
  comment naming this unit, in the shape of the landed tables of `tools/drift-audit/kit.toml`:

  ```toml
  [[ledger]]
  population = "annotation-resolve-legacy"
  leg = "annotations"
  seed = ["python", "{prefix}/memory-tree/annotations.py", "check", "--only", "resolve", "--measure"]
  key = "site"
  fields = ["path", "ref"]
  drain = "key"
  direction = "shrink-only"
  home = "memory/project/annotation-resolve-legacy.txt"

  [[ledger]]
  population = "untouched-long-blocks"
  leg = "annotations"
  seed = ["python", "{prefix}/memory-tree/annotations.py", "check", "--only", "budget", "--measure"]
  key = "site"
  fields = ["path", "anchor"]
  verbatim = ["anchor"]
  drain = "hunk"
  direction = "shrink-only"
  home = "memory/project/untouched-long-blocks.txt"
  ```

  `verbatim = ["anchor"]` exempts the anchor from the factory's line-number refusal, which an
  all-digit hash would meet (section 8 F3). `check --only resolve --measure` and `check --only budget
  --measure` print one TAB row per key, its fields then its count, the measured form
  `tools/memory-tree/legacy_ledger.py#read_rows` reads with an empty tail, and exit 0; a refusal exits
  2, which `tools/memory-tree/legacy_ledger.py#run_seed_argv` reads as a failed seed and the home as
  unarmed. `--measure` with any other arm, or with none, prints the usage line and exits 2. Each
  measure prints the population its arm compares, one function each: `derive_resolve_sites(root,
  conf, scope)` holds the arm's findings, and the resolve measure calls it under
  `every-comment-ref` whatever `annotations.resolve-scope` says, so a switch of value never strands a
  row, each site's count the distinct comment lines in the path citing the ref. `derive_long_blocks(root)`
  keys every block of `scan_comment_lines`' lines longer than `BLOCK_MAX_LINES` by its path and
  anchor, its count its lines, touched or not, so the seeding pass's own long blocks are seeded.
  Observed by AC3.
- **S4** — The arms read their populations. `check_ledger_rows(root, population, measured, say)`,
  called by both arms, reads the registration by its population through `read_registrations`, its
  home through `read_ledger`, and runs `compare_counts(measured, declared, "shrink-only")`. A
  measured key whose row holds its count is held: each finding line of it prints `· legacy ·` and
  is not red, and the summary counts it. Each compare finding is red on one line,
  `annotations: <arm>: <population> · <finding> · <key fields> · measured <have>, declared <want>`,
  the wording of `tools/memory-tree/ratchet.py#run_both_ways`: an `undeclared site` (a new dangling
  citation, a new long block), a `count rose`, a `count fell` (lower the row) and an `unmeasured row`
  (clear the row). An absent or unarmed home declares no row, so every finding is red, and one
  line names the seed command, printed only where such a home leaves a finding. A population no
  `[[ledger]]` table registers is graded as before S4 and holds no row. A refused registration or a malformed row exits 2, naming it through
  `render_malformed`. `check_resolve` under `every-comment-ref` compares `derive_resolve_sites`'
  sites; under `notes` it prints `annotation-resolve-legacy · not graded under notes` and grades its
  findings as it does today. `check_block_budget` compares `derive_long_blocks(root)`, and S1's cap
  grades a touched block whether or not it is a row; a row whose block a hunk brought to the cap or
  under reads `unmeasured row` until the pass clears it from the home, the drain by hunk. Neither arm calls
  `compare_to_base` or `carry_renames`: a gained or raised row is graded over every registration by
  `ratchet (never gains)`, `tools/memory-tree/ratchet.py#run_never_gains`; in gov a rename is re-keyed
  by `python tools/lib/legacy_ledger.py carry <population>`, gov's own verb
  (`tools/lib/legacy_ledger.py#cmd_carry`), and in an adopter, whose kit copy has no carry verb, by
  editing the path field of each row `ratchet (rename)` names (section 8 F4); and `ratchet (rename)`, `tools/memory-tree/ratchet.py#run_rename`,
  reds one left uncarried. Observed by AC4 and AC5.
- **S5** — The seed at the pass. Once S1 to S4, S6, S9 and S10 stand in the working tree,
  `python tools/memory-tree/legacy_ledger.py seed --population annotation-resolve-legacy` and
  `--population untouched-long-blocks` write both homes, each opening with the header
  `render_header` renders and each row stamped with HEAD's sha and `seeded`; the row counts are
  DERIVED at the seed and printed in the pass's acceptance ledger. Both home names join check 3's
  case list in `tools/memory-tree/check-memory-hygiene.sh`, in the arm naming the kit-shipped homes
  `row-duplicates.txt` and `unbound-records.txt`, by the rule written beside that list
  (TOOL-dWitnessedBar-17 S7, TOOL-dWitnessedBar-51 S13): a home a kit's `[[ledger]]` table registers
  is named there and never in a project's `PROJECT_REGISTRY_EXTRA`. Each gains a `<home> merge=rows`
  line in `.gitattributes`, in its ledger block. An armed home holding no row is red under
  `ratchet (populated)`, `tools/memory-tree/ratchet.py#run_populated`, unless a seen-red line names its
  leg (`tools/memory-tree/seen_red.py#read_seen_red_records`): where either seed writes no row, the
  pass's log record carries a seen-red line naming the leg `annotations`, its red from AC4's
  `legacy-gained` plant. Observed by AC3 and AC6.
- **S6** — drift's report of the same question retires. `build_source_cited_ids_with_no_record`,
  with its entry in `SIGNALS` and the signal `source_cited_ids_resolving_to_no_record`, is deleted from
  `tools/drift-audit/drift_report.py`, and so are `read_defined_ids` and `_resolve_annotations`, whose
  one caller it is. The signal's row leaves `memory/project/drift-pins.txt`, and its row leaves the
  `## The signals` table of `tools/drift-audit/README.md`. In `tools/drift-audit/selftest.py`,
  `test_source_cited_ids` is deleted, its subject held by the resolve arm's plants;
  `test_report_only_signal_is_judged_against_its_pin` is re-pointed at `shrink_only_lists_not_shrinking`,
  report-only with tolerance 0 (`tools/drift-audit/drift_report.py#signal_shrink_only`),
  which the fixture drives above zero with no plant, its `shrinkme` list seeded and never drained
  (`tools/drift-audit/selftest.py#make_repo`); its premise check is kept, and its dangling-citation
  plant and its call of `seed_definitions_kit` go. `seed_definitions_kit` goes with its last
  caller. The `defined-ids --json` verb of `tools/memory-tree/annotations.py#main` loses its one
  reader and is deleted, charter rule `[yagni]`, with its usage line and the sentences naming it;
  `derive_defined_ids` stays, `check_resolve` its one caller. The paragraph of section `A1 — What this
  is, and what it is not` of `tools/memory-tree/ANNOTATION-STYLE.template.md` that names both
  report-only signals is rewritten to name `open_asks_cited_by_product_source` alone and the resolve
  arm with its legacy, and its render `memory/guides/ANNOTATION-STYLE.md` moves with it. The resolve
  arm's `every-comment-ref` population and `annotation-resolve-legacy` answer "does a source citation
  resolve" once (section 8 F1). Observed by AC7.
  **Readers:** by name: `build_source_cited_ids_with_no_record`, spelled in
  `tools/drift-audit/drift_report.py`, its definition and its SIGNALS entry, and in the map's
  generated symbol index, a render; `source_cited_ids_resolving_to_no_record`, spelled in
  `tools/drift-audit/drift_report.py`, `memory/project/drift-pins.txt`, `tools/drift-audit/README.md`,
  `tools/drift-audit/selftest.py` (its two arms), `tools/memory-tree/ANNOTATION-STYLE.template.md` and
  `memory/guides/ANNOTATION-STYLE.md`; `read_defined_ids` and `_resolve_annotations`, spelled in
  `tools/drift-audit/drift_report.py` alone; `defined-ids`, spelled in
  `tools/memory-tree/annotations.py` (its usage lines, the derive_defined_ids docstring and main),
  `help/annotations.md` and `tools/drift-audit/selftest.py` (the seed_definitions_kit docstring) ·
  by value: the `drift-audit records` leg's `--check` reads each signal's pin from `drift-pins`
  through `tools/drift-audit/drift_report.py#read_drift_populations`;
  `tools/drift-audit/drift_signals.py#read_signal_table_names` compares the README's signal table to
  the engine's names, so the row and the signal go together; the ratchet legs read `drift-pins` as a
  `ceiling` population, where `tools/memory-tree/legacy_ledger.py#compare_to_base` makes no finding
  of a row taken out. No reader outside these compares the signal's value.
- **S7** — The plants, on `annotations.py --fixture --plant <case>`
  (`tools/memory-tree/annotations.py#derive_plants`, each plant's scratch tree holding a `kit.toml`
  with S3's two tables and the homes its case seeds): `budget-touched`, `budget-head`,
  `anchor-moves`, `legacy-held`, `legacy-gained`, `legacy-drained`, `blocks-held`, `blocks-touched`,
  `legacy-renamed`. For `legacy-renamed`, `tools/memory-tree/annotations.py#run_plant` gains a `carry`
  arm, which runs `carry_renames` and `write_rows` as gov's `carry` verb does and then the budget arm,
  and a `then` file whose text is None is unlinked from the scratch tree, so the pair reads as a rename.
  Observed by AC1, AC2, AC4 and AC5.
- **S8** — `help/annotations.md` gains a section on the budget: the two caps, the two populations,
  the seed command an adopter runs, how a row drains, and what follows a rename: in gov,
  `python tools/lib/legacy_ledger.py carry <population>`, named as gov's own verb; in an adopter, whose
  copy `<prefix>/memory-tree/legacy_ledger.py` carries `seed` alone, the path field of each row
  `ratchet (rename)` names edited to the new path (section 8 F4). Observed by AC8.
- **S9** — A registered ledger home is its population's input, never a citation. A home S3 seeds
  holds dangling ids by design, and `memory/project/` is in the present-tense corpus
  (`tools/memory-tree/corpus_ids.py#walk`, its `_present` list). In that function, the homes every
  registration names, `{r.home for r in LL.read_registrations(root)}` with `LL` imported late as the
  module's other ledger readers import it, are read once per walk and join the waiver in the test that
  admits a present-tense file's ids to `cites`, by the rule the comment above that test states for the
  waiver: a check's input is not a citation. A home's path tokens stay check 15's and its `missing:`
  marks stay check 14's stale clause. In `tools/memory-tree/gen_build_index.py#collect`, the call of
  `tools/memory-tree/gen_build_index.py#rosters` passes the tracked list less the same homes, so a
  home's ids join no build's `ids:` roster; `rosters` itself is unchanged. In both modules a refused
  registration raises the module's `Problem`, naming the first line of the factory's refusal as
  `tools/memory-tree/gen_build_index.py#read_typed_derived_paths` spells it. Taking every registered
  home out moves no roster and no orphan id at `9e014c1b2` (DERIVED there over the tracked list less
  those homes). The generated `memory/builds/dUnstalledConvoy/README.md` is not rewritten by this
  pass. Section 8 F6. Observed by AC9.
- **S10** — The comment blocks the pass's own hunks touch stay inside S1's caps at the pass tip. Each
  comment block a hunk of the pass touches, in any file, is at most `BLOCK_MAX_LINES` lines, and each
  note head line in it at most `HEAD_MAX_BYTES` bytes, so the `budget` arm prints no finding over the
  pass's diff. Two touched blocks are over the cap at the builder's tip (DERIVED at `9e014c1b2` with
  its patch applied), and each is cut to the cap before S5's seed. The first is the block of
  `tools/memory-tree/annotations.py` that its shebang and module docstring form, which S6's verb
  deletion edits: it keeps its usage lines, `defined-ids` gone and `check` naming `--measure`, and one
  sentence pointing at `help/annotations.md` and each arm's own docstring; a sentence it cuts that no
  function docstring of that module and no section of `help/annotations.md` states moves to
  `help/annotations.md`, its WHAT IT DOES NOT CHECK sentences among them. The second is the header
  comment above `tools/drift-audit/drift_report.py#build_backlog_stragglers`, beside S6's cut, which
  keeps its `IT DECIDES NOTHING` paragraph, section 4's Alternatives rejected citing it. Section 8 F7.
  Observed by AC10.

## 3. Non-goals (OUT)

- The ledger factory, its grammar, merge class, seed verb, carry verb and copy route:
  TOOL-dWitnessedBar-13's and -15's, a `read` or `carry` verb in the kit copy among them. The `drift-pins` population: TOOL-dWitnessedBar-16's; this unit
  takes one row out of it.
- The ratchet pack's base compare, rename and populated legs over every registration:
  TOOL-dWitnessedBar-14's.
- The resolve arm's own rule, its defined-id set and the touched-block finder: TOOL-dLinkedLibrary-4's,
  with the defined set's source TOOL-dLinkedLibrary-52's.
- The default population every comment line forms, `scan_comment_lines`: TOOL-dLinkedLibrary-44's.
- The `annotations` leg that runs both arms: TOOL-dLinkedLibrary-7's.
- The budget's answer with no compare base, and a banner line in the anchor: TOOL-dLinkedLibrary-52's.
- Draining either population. A pass that touches a long block drains its row by the hunk; nothing
  here shortens a comment its own hunks do not touch (S10).
- Any other reader of the ids a ledger home cites: S9 takes the homes out of check 14's citations and
  the roster read alone.
- Every `KIT_*_VERSION` constant and `gov:kit` marker: the lander mints them at landing.
- A ledger population per waiver word (`gov:conf-allow-*`, `gov:literal-*`): TOOL-dLinkedLibrary-12's
  marker members name their reading checks, and their populations are their checks' builds'.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-4` — `parse_note_line`, with `check_resolve`, `check_grammar`, `derive_defined_ids`, `derive_touched_blocks`, `read_scan` and `extract_comment_spans`, whose findings and blocks the two populations hold, `derive_defined_ids` the defined set S6's deletion leaves `check_resolve` alone calling
- **hands-off** `TOOL-dLinkedLibrary-7` — `annotation-resolve-legacy`, with `untouched-long-blocks` and `check_block_budget`, the populations and the `budget` entry of `ARMS` the `annotations` leg runs and names as its `[[ledger]]` `leg`
- **consumes-from** external — dWitnessedBar's ledger factory, seed verb, ratchet legs and `drift-pins` population (TOOL-dWitnessedBar-13, -14, -15, -16); dOrderedCharter's `derive_pin_hash` (PLAY-dOrderedCharter-24 S7)
- **consumes-from** `TOOL-dLinkedLibrary-44` — `scan_comment_lines`, the non-empty default population the `annotation-resolve-legacy` seed reads and `derive_long_blocks` groups (id 22)
- **hands-off** `TOOL-dLinkedLibrary-52` — `derive_block_anchor` and the budget's compare base, `resolve_arm_base`, which unit 52 settles (ids 69, 70)

## 4. Design

### Evidence

- `memory/project/drift-pins.txt` holds the row `source_cited_ids_resolving_to_no_record`, seeded at
  `ef4d5554`; `tools/drift-audit/drift_signals.py` no longer carries a `PINS` dictionary or a
  `RATCHETS` row for it, its comment `THE PINS` naming the `drift-pins` population instead.
- `tools/drift-audit/drift_report.py#build_source_cited_ids_with_no_record` reads every id in any
  tracked non-memory file, string literals included, against the set
  `tools/drift-audit/drift_report.py#read_defined_ids` reads by running `annotations.py defined-ids
  --json` as a process; it is report-only, `gateable` false.
- No comment-block length measure exists at the head: `git grep -n -i "comment block" -- tools`
  finds `tools/memory-tree/annotations.py#derive_touched_blocks`, which sizes nothing, and
  memory-recall's chunker in `tools/memory-recall/extract.py`.
- The factory refuses a key field that `LINE_NUMBER_RE` fullmatches, a bare digit run or a text
  ending in a colon and digits, except at a `verbatim` position
  (`tools/memory-tree/legacy_ledger.py#_parse_rows`), so a block cannot be keyed by its line, and an
  eight-hex-digit hash with no letter in it is refused unless its field is `verbatim`.
- `tools/memory-tree/legacy_ledger.py#compare_counts` reports `count fell` under `shrink-only`, and
  its landed callers print it red until the row is lowered
  (`tools/memory-tree/check-arms.py#check_pins`, `tools/gate-lint/sh_hygiene.py`).
- Check 14 grades `set(cites) - set(defs)`, where `cites` gains the ids of every file the present-tense
  test admits except the waiver home (`tools/memory-tree/corpus_ids.py#walk`,
  `tools/memory-tree/corpus_ids.py#checks`), and the waiver home holds the unarmed line and no row, so
  every orphan reds. A seeded `annotation-resolve-legacy` row's ref is such an orphan.
- `tools/memory-tree/gen_build_index.py#rosters` adds every id a tracked file outside `ledger/` and
  `LIVE.md` cites to the roster of the slug it spells, `memory/project/` included.
- `tools/memory-tree/annotations.py#derive_touched_blocks` reads `git diff -U0` and counts a hunk that
  only deletes as touching the two lines beside the cut, and `extract_comment_spans` yields a module
  docstring's every line, blank ones included, so a docstring is one block with the shebang above it.

### The two homes

```
# ledger · annotation-resolve-legacy · key site path,ref · direction shrink-only · drain key
tools/x/y.py	TOOL-zGone-3	1	<sha>	seeded

# ledger · untouched-long-blocks · key site path,anchor · direction shrink-only · drain hunk
tools/x/y.py	3f9c2a71	27	<sha>	seeded
tools/x/y.py	3f9c2a71#2	14	<sha>	seeded
```

The counts in this sketch are illustrations, PINNED to nothing.

### What each compare means here

| Factory finding | `annotation-resolve-legacy` | `untouched-long-blocks` |
|---|---|---|
| declared, at its count | `legacy`, printed | `legacy`, printed |
| `undeclared site` | a new dangling citation, red | a block over the cap with no row, red |
| `count rose` | more lines in the path cite the dangling ref, red | the block grew, which only a touch can do, so S1 reds it too |
| `count fell` | fewer lines cite it: lower the row, red until then | the block shrank under a touch: lower or remove the row |
| `unmeasured row` | the ref resolves or is gone: remove the row | the block is at the cap or gone: remove the row |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_block_budget`, `resolve_arm_base`, `derive_comment_blocks`, `derive_block_anchor`, `derive_resolve_sites`, `derive_long_blocks`, `check_ledger_rows` | functions, `tools/memory-tree/annotations.py` | `py.function`, answered OK by `python tools/lexicon/lexicon.py --suggest <name> --as py.function` for each, section 8 F5 |
| `BLOCK_MAX_LINES`, `HEAD_MAX_BYTES` | constants, `tools/memory-tree/annotations.py` | none |
| `budget` | an `ARMS` key | none |
| `--measure` | flag of `annotations.py check` | none |
| `annotation-resolve-legacy`, `untouched-long-blocks` | ledger populations | none |
| `memory/project/annotation-resolve-legacy.txt`, `memory/project/untouched-long-blocks.txt` | ledger homes | none |
| the plants of S7 | fixture cases | none |

Retired: `build_source_cited_ids_with_no_record`, `read_defined_ids` and `_resolve_annotations`
(`tools/drift-audit/drift_report.py`), `test_source_cited_ids` and `seed_definitions_kit`
(`tools/drift-audit/selftest.py`), and the `defined-ids` verb of `tools/memory-tree/annotations.py`.

### Migration

The seed of S5 at the pass. An adopter seeds both homes through this kit's copy of the seed verb,
`python <prefix>/memory-tree/legacy_ledger.py seed --population <name>`, which reads the
registration; until then each home is absent and its arm grades every finding red, naming that
command. The deletion of S6 is reversed by reverting its commit and re-seeding the row with
`seed --population drift-pins --widen <record>`.

### Rollout

Live at landing; the arms gate once TOOL-dLinkedLibrary-7's leg runs them in the same build run.
The codebase map's generated symbol index is not declared below: the pass runs
`python tools/codebase-map/gen_map.py --write` and stages what it rewrites. Every `KIT_*_VERSION`
constant is the lander's, which mints it at landing.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S2, S3's `--measure`, S4, S6's verb, S7's plants
- `tools/memory-tree/kit.toml`: S3's two tables
- `memory/project/annotation-resolve-legacy.txt`, `memory/project/untouched-long-blocks.txt` (new):
  written by the seed verb, S5
- `tools/memory-tree/check-memory-hygiene.sh`: check 3's case list, S5
- `.gitattributes`: two `merge=rows` lines, S5
- `tools/drift-audit/drift_report.py`, `tools/drift-audit/README.md`, `tools/drift-audit/selftest.py`,
  `memory/project/drift-pins.txt`: S6; `tools/drift-audit/drift_report.py` also S10
- `tools/memory-tree/ANNOTATION-STYLE.template.md`, `memory/guides/ANNOTATION-STYLE.md`: S6
- `help/annotations.md`: S6, S8 and S10
- `tools/memory-tree/corpus_ids.py`, `tools/memory-tree/gen_build_index.py`: S9, each with its
  self-test arm
- Not touched: `memory/builds/dUnstalledConvoy/README.md`, whose generated `ids:` line S9 keeps as it
  is, and `memory/project/id-orphan-waiver.txt`, which S9 leaves unarmed with no row

### Alternatives rejected

- **A count of long blocks.** A drained long block would offset a newly grown one, the audit's M4
  finding that replaced the first design's count.
- **Keying a block by its line.** The factory refuses it, and every edit above the block would move it.
- **The base compare and the rename carry inside the arms.** The ratchet pack already runs both over
  every registration; a second caller would be a second answer to one question.
- **Keeping drift's report and pin beside the ledger.** Two readers of one question, each with its own
  tolerance; drift's own straggler signal states the rule in the comment above
  `tools/drift-audit/drift_report.py#build_backlog_stragglers`.

## 5. Production-readiness checklist

- security — the seed and gov's carry write the homes only through the factory's atomic `write_rows`;
  an adopter's hand re-key of a moved row (S4) is read back by the same parser, which refuses a
  malformed row as S4 says; the seed argv runs with no shell, and a home that is absent or unarmed grades every finding red, never green.
- perf / scale — the budget measure lexes each tracked profiled file once through
  `scan_comment_lines`; the resolve measure is the arm's own pass over the same lines.
- error / empty / loading states — a seed that fails leaves an `# unarmed` home, never an empty
  green one (TOOL-dWitnessedBar-15 S2); `legacy` lines print and are counted, never green; an empty
  armed home needs S5's seen-red line.
- observability — every arm's summary counts its findings and its `legacy` lines, and each held
  line names its site.
- risks — the long-block population may hold thousands of rows at the seed, DERIVED there; a row is
  one line, and the merge class resolves concurrent drains row by row. The seeding pass's own long
  blocks are seeded, so the pass that registers the population can grow a block into it unseen.
  S9 narrows check 14: an id a registered home cites that no record defines is no longer its orphan,
  and is graded only by that population's own compare, an `unmeasured row` once its arm stops
  measuring it.
- testing — S7's plants, red and green.
- migration — S5's seed; S6's deletion is reversible by revert and a widened re-seed.
- user docs — `help/annotations.md`, S8.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/annotations.py --fixture --plant budget-touched` runs, its
  variant whose commit touches a block one line over `BLOCK_MAX_LINES` prints `exit 1` and a finding
  naming the block and its line count, and its variant touching a block at the cap prints `exit 0`;
  under `--plant budget-head` a head line one byte over `HEAD_MAX_BYTES` prints `exit 1` naming its
  byte count.
  Red when: a touched block over the cap, or a head line over the cap, passes.
- **AC2** — When `python tools/memory-tree/annotations.py --fixture --plant anchor-moves` runs, a long
  block's anchor is the same before and after lines are inserted above it, and a second block opening
  with the same first line is keyed with `#2`.
  Red when: a moved block changes key, or two identical first lines share one key.
- **AC3** — When `python tools/memory-tree/legacy_ledger.py seed --population annotation-resolve-legacy`
  runs at the pass, the home's first line is `# ledger · annotation-resolve-legacy · key site path,ref ·
  direction shrink-only · drain key` and it holds one row per row `check --only resolve --measure`
  prints; `--population untouched-long-blocks` does the same with `key site path,anchor` and `drain
  hunk`; and gov's own `python tools/lib/legacy_ledger.py read untouched-long-blocks` exits 0, its
  header matching its registration.
  Red when: a measured row has no ledger row, a header disagrees with its registration, or
  `read_registrations` refuses or lacks either population.
  figure: DERIVED at the seed.
- **AC4** — When `python tools/memory-tree/annotations.py --fixture --plant legacy-held` runs, the
  seeded dangling citation prints as `legacy` and the `every-comment-ref` variant exits 0, and its
  `notes` variant prints `not graded under notes`; under `--plant legacy-gained` a second file citing
  the same ref exits 1 naming `undeclared site`; under `--plant legacy-drained` the ref now resolves
  and the arm exits 1 naming `unmeasured row`.
  Red when: a new dangling citation passes, or a drained row stays without a finding.
- **AC5** — When `python tools/memory-tree/annotations.py --fixture --plant blocks-held` runs, an
  untouched block over the cap that is a row prints `legacy` and exits 0; under `--plant
  blocks-touched` a commit touching it exits 1 naming its line count; under `--plant legacy-renamed`
  a `git mv` whose rows are not carried exits 1 naming `undeclared site`, and once
  `carry_renames` and `write_rows` re-key them, as gov's `carry` verb in `tools/lib/legacy_ledger.py` does, the arm exits 0.
  Red when: a touched legacy block passes, or a carried rename reads as a drain and a gain.
- **AC6** — When `grep -n "annotation-resolve-legacy.txt\|untouched-long-blocks.txt"` runs over
  `tools/memory-tree/check-memory-hygiene.sh` and `.gitattributes`, each home is named once in check 3's
  case list and once with `merge=rows`, and `bash tools/memory-tree/check-memory-hygiene.sh --only 3`
  names neither home.
  Red when: hygiene check 3 or the merge driver would not see a home.
- **AC7** — When `python tools/drift-audit/drift_report.py --json` runs after the pass, no record names
  `source_cited_ids_resolving_to_no_record`; `git grep -n "source_cited_ids_resolving_to_no_record\|build_source_cited_ids_with_no_record" -- tools help memory/guides memory/project memory/map`
  prints nothing; and `python tools/memory-tree/annotations.py defined-ids --json` exits 2 printing
  the usage line.
  Red when: the drift signal, its pin row, a reader spelling its name, or the verb survives.
- **AC8** — When `grep -n "untouched-long-blocks" help/annotations.md` runs, it finds the budget
  section naming both populations, the seed command and how a row drains; `grep -n "legacy_ledger.py carry"
  help/annotations.md` finds `python tools/lib/legacy_ledger.py carry <population>` named as gov's own
  verb, beside the adopter's re-key of the path field; and `grep -n "defined-ids" help/annotations.md`
  prints nothing.
  Red when: the page does not describe the budget, hands an adopter a carry verb its install lacks, or
  still names the deleted verb.
- **AC9** — When `python tools/memory-tree/corpus_ids.py --report` runs at the pass with both homes
  seeded and staged, its `orphan ids` line reads zero; and when
  `python tools/memory-tree/gen_build_index.py --write` runs there,
  `git diff --exit-code -- memory/builds/dUnstalledConvoy/README.md` exits 0.
  Red when: a ref the resolve legacy holds is a check 14 orphan, or a home's cited id joins a build's
  roster.
- **AC10** — When `python tools/memory-tree/annotations.py check --only budget --base <the pass's base>`
  runs at the pass tip, it exits 0 and its summary counts no finding; and the shebang and docstring
  block of `tools/memory-tree/annotations.py` and the header comment above
  the function `build_backlog_stragglers` in `tools/drift-audit/drift_report.py` are each at most
  `BLOCK_MAX_LINES` lines.
  Red when: a block the pass touches is over a cap at its tip.

## 7. Gates

`drift-audit selftest` · `recall floor` · `recall floor arms` · `kit/dogfood doc parity` · `transition-audit arms` · `straggler-guard arms` · `policy fixtures` · `memory hygiene` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test` · `corpus-ids selftest` · `build-index selftest` · `tier2-review self-test`

`drift-audit records` runs `drift_report.py --check` unguarded on every bar and reads S6's change;
the ratchet legs read every registration, S3's two among them; `memory hygiene` runs check 14 over
S9's citations; the `annotations` leg is TOOL-dLinkedLibrary-7's and does not exist at this spec's
base, so AC10 is observed by the arm's own command. What S9's arms do not check: an id a registered
home cites that no record defines, and any reader of a home's ids beyond check 14 and the roster.

New arm: tools/memory-tree/annotations.py · covers AC1 AC2 AC4 AC5 · the S7 plants, each failing case staged by deleting the cap or the ledger compare from its arm · none
New arm: tools/drift-audit/selftest.py · covers AC7 · its report-only pin arm re-pointed at `shrink_only_lists_not_shrinking`, staged by the retired signal's name left in the list · none
New arm: tools/memory-tree/corpus_ids.py · covers AC9 · a scratch tree whose `kit.toml` registers a home citing an id no record defines, with the waiver home present, prints no check 14 finding, staged by dropping the homes from the `cites` test in `walk` · none
New arm: tools/memory-tree/gen_build_index.py · covers AC9 · a scratch tree whose registered home cites another build's id renders that build's roster without it, staged by passing `rosters` the unfiltered tracked list in `collect` · none

## 8. Open questions

- **F1 — What happens to drift's `source_cited_ids_resolving_to_no_record` once the legacy is a keyed
  population?** Options: (a) the signal and its pin row retire, the resolve arm and its ledger the one
  reader; (b) the signal stays report-only and pinless; (c) both stay. (c) holds one tolerance in two
  homes, a scalar and a keyed list, and (b) keeps a second answer to "does a source citation resolve"
  over a population the arm reads differently, ids in any text against ids in comment lines, so the
  two disagree on a string literal. (a) narrows what is reported: an id cited only inside a string
  literal is graded by nothing, which section 5's risks would otherwise hide, and the arm gates what
  drift only reported. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich
  survivor, a gate where there was a report, by drift's own rule that two readers of one question are
  two answers to it.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — What keys a block?** Options: (a) `derive_pin_hash` of its first comment line, with an ordinal
  for a repeat; (b) the enclosing definition's qualified name; (c) the block's line number. (c) is
  refused by the factory, and (b) leaves a top-level block and two blocks in one definition without a
  key. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the only option keying every block, and
  the tie-break's reuse of `derive_pin_hash`, the normaliser the chain's pins share.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — What keeps an anchor that is all digits out of the factory's line-number refusal?**
  `derive_pin_hash` returns eight hex digits, and one with no letter fullmatches `LINE_NUMBER_RE`;
  across a population of thousands of blocks some anchors will (DERIVED: ten digits of sixteen at
  each of eight places). Options: (a) `verbatim = ["anchor"]`, the factory's declared exemption for a
  key position the refusal must skip; (b) a letter prefix on every anchor. (b) mints a key grammar
  the factory does not know and makes the anchor stop being `derive_pin_hash`'s value. (a) leaves
  `ratchet (key shape)` blind to a hand-typed line number in the anchor column, which only the seed
  writes. RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, both surviving the vetoes and meeting
  every criterion, by the tie-break's reuse of a seam M5 found, the factory's `verbatim` field as
  `refusal-retirements` and `unarmed-branches` use it in `tools/memory-tree/kit.toml`.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — What does an adopter run after a rename, when its install has no carry verb?** The carry verb
  is `tools/lib/legacy_ledger.py#cmd_carry`, gov's own; the kit copy `tools/memory-tree/legacy_ledger.py`
  carries `seed` alone, and a seed never rewrites an armed home's rows
  (`tools/memory-tree/legacy_ledger.py#seed_population`). Options: (a) S4 and S8 name gov's verb by its
  path as gov's, and an adopter edits the path field of each row `ratchet (rename)` names; (b) the page
  names gov's verb only; (c) a `carry` verb in the kit copy, vetoed as section 3's non-goal. (b) leaves
  an adopter a red `ratchet (rename)` with no remedy. RESOLVED (agent, 2026-12-07, delegated): (a),
  rung 3, the most feature-rich survivor, a remedy for both readers with no code beyond this unit.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — What is S4's shared compare called, when its rev-5 name leads with a verb the lexicon does not
  declare?** `compare` is not in the `VERBS:` table of `.lexicon.conf`, so the rev-5 name adds a verb
  offender over the equality pin `VERB_OFFENDER_PIN` there, a file outside Files touched. Options: (a)
  `check_ledger_rows`, which `python tools/lexicon/lexicon.py --suggest check_ledger_rows --as py.function`
  answers OK and which no tracked file defines (`git grep -n check_ledger_rows` finds only this build's
  records); (b) `.lexicon.conf` joins Files touched and the pin is re-measured with a comment naming
  this unit. (b) raises a declared ceiling the file declaring it does not grant a run to raise, an
  owner's move by `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, and
  leaves one more offender for the lexicon to carry. RESOLVED (agent, 2026-12-07, delegated): (a), the
  most feature-rich survivor, meeting every criterion with no file beyond Files touched and the verb
  every arm of `tools/memory-tree/annotations.py#ARMS` already leads with.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — What keeps the seeded `annotation-resolve-legacy` home out of check 14's orphan ids?** Its rows
  are keyed by dangling ids, and `memory/project/` is present-tense corpus. Options: (a) every
  registered ledger home leaves check 14's citations and the roster read, S9; (b) re-seed
  `memory/project/id-orphan-waiver.txt` with each orphan the home cites; (c) home the population
  outside the present-tense corpus. (b) holds each dangling id in two homes that drain apart, the
  waiver row going stale under check 14's stale clause the day its legacy row drains, and leaves the
  roster symptom: the generated `ids:` line of `memory/builds/dUnstalledConvoy/README.md` read off a
  dangling citation. (c) breaks the one placement every registration shares and S5's check 3 list.
  (a) narrows check 14 by the ids registered homes cite, which each population's own compare grades,
  and moves no roster and no orphan at `9e014c1b2` (DERIVED there). RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich survivor, one rule for the class
  of homes rather than one population's instance, by the tie-break's reuse of the seam the waiver
  test in `tools/memory-tree/corpus_ids.py#walk` already is.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — What does the pass do with the long comment blocks its own hunks touch?** Options: (a) cut
  each to the cap, dropping what a function docstring or `help/annotations.md` already states and
  moving the rest to `help/annotations.md`, S10; (b) split each into runs under the cap separated by
  blank lines; (c) exempt a module docstring from S1; (d) keep the deleted verb's docstring lines
  untouched. (b) keeps every byte the budget exists to bound, which the goal vetoes; (c) relaxes the
  Budget bullet section 1 cites, an owner's move by
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`; (d) leaves a usage
  line for a verb that exits 2, which S6 and AC7 veto. RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the only survivor, the drain by
  hunk section 3 already names, and one fact in one place for each arm's contract.
  options: (a) > (b) > (c) > (d) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 11, systems `[design-annotations]`
  Budget, retrofit `[ledger]` and the audit's M4, TOOL-dWitnessedBar-13 §4, -15 §4, -16 S3,
  TOOL-dLinkedLibrary-4's arms, and scout B's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-44, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard the Files touched path `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-07 · section 1 · section 2 preconditions, S1 to S8 · section 3 Non-goals, Edges ·
  section 4 Evidence, The two homes, What each compare means here, Inventory, Migration, Rollout,
  Files touched, Alternatives rejected · section 5 · section 6 AC1 to AC8 · section 7 · section 8 F1
  and F2 records added, F3 added · section 10 · by the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief. R1: the preconditions and S1 to S4 restated
  to TOOL-dLinkedLibrary-4's arms as landed at `f0246739a`, the budget arm an `ARMS` entry of `(root,
  conf)`. R2: S3's tables restated to the landed `[[ledger]]` shape, with `population` and a `python`
  head, and S4 to the factory as landed, `count fell` a finding and the base compare and rename carry
  left to the ratchet legs. R3: `scan_comment_lines` kept a precondition of TOOL-dLinkedLibrary-44 S1.
  R4: the kit-version notes and rows dropped. R5: each bare line cite re-spelled as a path with a
  section, heading or symbol. R6: the map's symbol index kept out of Files touched, its generator run
  by the pass. R7: S6 restated to drift as landed, its pin a row of `memory/project/drift-pins.txt` and
  its definitions read by process, so `read_defined_ids`, `_resolve_annotations` and the `defined-ids`
  verb go too. R8: the ANNOTATION-STYLE guide and its template, which name the signal since
  TOOL-dLinkedLibrary-25, rewritten by S6. R9: the homes named in check 3's kit-shipped case list and
  not in `PROJECT_REGISTRY_EXTRA`, so `branch-guard self-test` stays for
  `tools/memory-tree/check-memory-hygiene.sh`. R10: the all-digit anchor exempted by `verbatim`, F3.
  R11: each measure prints its arm's own population, the long blocks touched or not, and an empty
  seed owes a seen-red line. R12: `resolve_arm_base`, `derive_comment_blocks` and
  `check_ledger_rows` extracted at their second instance. Hand-offs: TOOL-dLinkedLibrary-7 receives
  `budget` as an `ARMS` entry; TOOL-dLinkedLibrary-52 receives `derive_block_anchor(texts, at)` and the
  base in `resolve_arm_base`, and its S21 finds `derive_defined_ids` with `check_resolve` its one
  caller and no verb; TOOL-dLinkedLibrary-4 and TOOL-dLinkedLibrary-44 receive no change.
- rev-5 · 2026-12-07 · section 2 preconditions, S4, S6, S8 · section 3 Non-goals · section 5 security ·
  section 6 AC3, AC5, AC8 · section 7 New arm · section 8 F4 added · section 10 · by the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-brief, folding its builder's divergence at
  `c125e99c2`. D1: AC3's `read` is gov's `tools/lib/legacy_ledger.py#cmd_read`, the kit copy carrying
  `seed` alone. D2: S4's and S8's carry is gov's `tools/lib/legacy_ledger.py#cmd_carry`, an adopter
  re-keying a row's path by hand, F4. D3: `scan_comment_lines` landed by TOOL-dLinkedLibrary-44, read by
  `check_resolve` through `read_scan`, not called, at `1cec0bb9d`; `read_scan` takes `paths`. S6's
  self-test arm names `shrink_only_lists_not_shrinking`. Hand-offs: none.
- rev-6 · 2026-12-07 · S4 · section 4 Inventory · section 8 F5 added · section 9 the rev-4 line's R12 ·
  by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-2-brief, folding its builder's
  divergence at `518c96e70`. D4: S4's shared compare, which failed the naming lexicon on its `compare`
  verb, is renamed `check_ledger_rows` in S4, the Inventory and R12, F5, and the Inventory's lexicon
  cell for the minted functions reads as answered. Hand-offs: none.
- rev-7 · 2026-12-07 · S4, S5, S7 · S9 and S10 added · section 3 Non-goals · section 4 Evidence, Files
  touched · section 5 risks · section 6 AC9 and AC10 added · section 7 legs, New arm · section 8 F6 and
  F7 added · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-11-divergence-3-brief,
  folding its builder's divergence at `9e014c1b2`. D5: the seeded `annotation-resolve-legacy` home
  redded check 14 and moved a generated roster; S9 takes every registered home out of check 14's
  citations and out of the roster read, `tools/memory-tree/corpus_ids.py` and
  `tools/memory-tree/gen_build_index.py` joining Files touched with a `New arm:` line each, and
  `memory/builds/dUnstalledConvoy/README.md` not rewritten, F6. D6: the two touched blocks over the
  cap, `tools/memory-tree/annotations.py`'s module docstring and the header comment above
  `tools/drift-audit/drift_report.py#build_backlog_stragglers`, are cut to the cap by S10, F7. The
  builder's silent-spec calls adopted in S4 and S7. Hand-offs: none.

## 10. Reuse audit

The seams extended are TOOL-dWitnessedBar-13's ledger factory, registered through `[[ledger]]` tables
and read by `tools/memory-tree/legacy_ledger.py#compare_counts`, with its seed verb
(TOOL-dWitnessedBar-15 S1) and the ratchet legs that already grade every registration's base and
renames (`tools/memory-tree/ratchet.py#run_never_gains`, `tools/memory-tree/ratchet.py#run_rename`);
TOOL-dLinkedLibrary-4's `tools/memory-tree/annotations.py#check_resolve`,
`tools/memory-tree/annotations.py#derive_touched_blocks` and
`tools/memory-tree/extract_code.py#extract_comment_spans`; TOOL-dLinkedLibrary-44's
`tools/memory-tree/annotations.py#scan_comment_lines`; and `tools/memory-tree/design_lib.py#derive_pin_hash` for the block key.
S9 extends the waiver test of `tools/memory-tree/corpus_ids.py#walk`, the seam that already keeps one
ledger home's ids out of `cites`, and filters the list `tools/memory-tree/gen_build_index.py#collect`
hands `rosters`; the home set is one expression over `read_registrations`, as
`tools/memory-tree/coverage_join.py` and `tools/memory-tree/ratchet.py` read it, so no helper is
minted and the factory, a non-goal, is not touched.
`python tools/codebase-map/reuse_lookup.py "shrink-only legacy population of dangling comment citations
and long comment blocks"`, re-run at the run branch's head, ranked `population`
(`tools/govkit/refusal_join.py`), `seed_population` (the factory's three copies),
`extract_comment_spans` and `scan_missing_citations` (`tools/memory-tree/tree_lib.py`). The second
and third are the seams named above; the first and fourth are each one registry's own check, the
class the factory replaces. Scout B's row proposed `key = "record"` for the resolve legacy; S3 keys it
by site, path and ref, so a second file citing a known dangling id is a gain. Scout B's lexer cite in
`map_lib.py` is stale: the lexer is `tools/lib/extract_code.py#extract_comment_spans`. The recall
query returned scout B's row, systems' Budget paragraph and retrofit's ledger line at rev-1; its
re-run at the head did not finish inside its time limit, so that result stands UNVERIFIED there.

Recall terms used: `python tools/memory-recall/query.py "how are dangling comment citations and long comment blocks held as shrink-only legacy" --terms "ledger population annotation-resolve-legacy untouched-long-blocks shrink-only scalar pin touched-block budget 12 lines block anchor"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@81d231aa5465 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@81d231aa5465 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-11 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-9-prompt-writer.md]
