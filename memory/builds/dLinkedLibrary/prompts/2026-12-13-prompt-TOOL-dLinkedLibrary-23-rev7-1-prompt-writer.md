**Serves:** log TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-23

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-23 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-1-prompt-writer.md role-sha=05124eca6a8e task-sha=1547bf2e731b -->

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
- unit: TOOL-dLinkedLibrary-23 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-23`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f76d7553b28e class=claimed -->

What does the spec-writer need to revise unit 23 to rev-7 so its rebuilt pass may write the record-kinds region in tools/memory-tree/HYGIENE.template.md and memory/HYGIENE.md and the adopt items table in help/loop.md?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:e2ad57cda1ef class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-23 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-23`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md` (rev-6) to rev-7 at the run branch's head `410f0c786`, so its rebuilt pass may write every path the change needs. The builder of workflow run `wf_2cc37dd4-1bf` returned a DIVERGENCE with no commit: every other spec claim it probed held. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
- **B1 — the record-kinds region.** S8's item row returns `record-kind.ruling@1`, and `tools/memory-tree/record_kinds.py#derive_written_by` joins every item whose `returns` names a kind into that kind's `Written by` cell, in the generated `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md` and its dogfooded copy `memory/HYGIENE.md`. With S8 the `ruling` row gains `item.adopt.instructions`, so `tools/memory-tree/record_kinds.py#check_record_kinds` reds until `python tools/memory-tree/record_kinds.py --write` re-renders it. TOOL-dLinkedLibrary-8 (`a57b575f2`) touched both files for `item.adopt.practices`. Add both paths to Files touched, and name the re-render in S8 or S10.
- **B2 — the loop help page.** `help/loop.md`, section "The adopt program and its `end` target", counts the adopt program's items and lists them in a table; S8 adds one. Add `help/loop.md` to S10 and Files touched, its table row and count moved.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-7 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
- Unit 23 is at rev-7; its section 9 rev-7 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-23` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md@6b8ea08b2b79 class=claimed -->

```
- Code. A builder runs after this.
- Any spec but unit 23.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md@7068a1f4da39 class=claimed -->

````
# TOOL-dLinkedLibrary-23 — `adopt.instructions`: an adopter's own instruction files kept verbatim as a legacy block, every harness file wired at once, each paragraph ruled once

**Status:** INPROGRESS · rev-6 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0260@c677f704 whole
**Carries:** node:item.adopt.instructions

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-23-deviation-231.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-23-deviation-231.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-23-deviation-232.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-23-deviation-232.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-23-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-23-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

An adopter's own `CLAUDE.md`, `GEMINI.md` and Copilot instructions stay unwired at install until a forced
overwrite (gap-deploy-26, `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md:416`).
PLAY-dOrderedCharter-31 (`5e98256fe`) retired the agent-instructions kit into the renderer, and the gap moved
with it. DERIVED at `ec2c4c4a4`, over a fixture under `%TEMP%/ai23` holding `AGENTS.md` and its own three
files: `render_playbook.py --render-scope entry-files --aliases "claude gemini copilot"` refuses each file and
keeps its bytes (`tools/playbook/render_playbook.py#write_entry_file`); under `--force` it replaces `CLAUDE.md`
with an `@AGENTS.md` pointer and the Copilot file with a copy of the charter, losing both, and writes
`.gemini/settings.json` beside the untouched `GEMINI.md`, which `--check-render --scope entry-files` then reds
as a stale copy (`tools/playbook/render_playbook.py#check_entry_files`). The charter holds no legacy block, the
legacy list keys whole instruction files (`tools/playbook/instruction_units.py#check_legacy`), and
`tools/playbook/core.py#run_adopt` refuses `adopt instructions` as unbuilt. The gap is open, so the unit is
restated against the renderer, not retired: install keeps every such file's bytes as a legacy block after the
project block, wires every harness file at once, holds the block on the shrink-only legacy list from install
on, and proposes each paragraph as a repository unit, an amendment of a gov unit or a drop for the owner to
rule once (IA-5, the adopter-instructions record item 15,
`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-adopter-instructions.md:180-184`).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at `ec2c4c4a4`: the renderer's `entry-files`
scope (`tools/playbook/render_playbook.py#run_entry_files`, `#write_entry_file`, its alias set
`#ALIAS_PATHS`), its charter scope (`#run_charter_scope`, whose `#build_region` keeps the authored tail) and
its render gate (`#run_check_render`); the list `memory/project/instructions-legacy.txt`, population
`instructions-legacy`, registered in `tools/govkit/registry.toml` (TOOL-dWitnessedBar-18), read by
`tools/playbook/instruction_units.py#read_legacy` and graded by `#check_legacy` under the policy key
`instructions.legacy` (PLAY-dOrderedCharter-20 S8); the factory's `write_rows`
(`tools/memory-tree/legacy_ledger.py#write_rows`) and its `ratchet (never gains)` leg
(`tools/memory-tree/ratchet.py#run_never_gains`), which reds a `gained` or `raised` row of every registered
population against the compare base and admits one new at the base (`#check_new_at_base`); the region
block's `set_region` and `scan_regions`, inline in `render_playbook.py` (TOOL-dLinkedLibrary-18 renamed
`splice_region`); the overlay writer `tools/playbook/overlay.py#write_overlay_units` behind
`instructions_edit.py add --manifest overlay` (PLAY-dOrderedCharter-15 S2, -32 S8); the marker registry
`tools/memory-tree/marker-words.toml` (TOOL-dLinkedLibrary-12); and TOOL-dLinkedLibrary-8's adopt program:
`run_adopt` with its owner proof `tools/playbook/instructions_edit.py#check_terminal_proof`, the `ruling`
kind and its closed `Ruling` set (`tools/memory-tree/build_records.py#KINDS`), the door's `--imported-from`
(`tools/memory-tree/gov_record.py`), and the `item.adopt.` rows of `tools/loop/loop.toml` that
`tools/loop/loop_lib.py#check_program` grades.

- **S1** — The capture, `python tools/playbook/core.py adopt instructions --build <slug> --unit <id>`.
  `run_adopt` adds `instructions` to `ADOPT_VERBS` and, after the owner-proof test it already runs for
  `--rule`, dispatches it as a subprocess of `tools/playbook/adopt_instructions.py` beside it, in place of
  memory-tree's `adopt_program.py`; the refusal naming the verb unbuilt goes. For each harness file
  `ALIAS_PATHS` names that exists and is not wiring (the predicates `write_entry_file` reads:
  `check_link_target`, `check_import_line`, `check_same_bytes`), it appends one legacy pair (§4) to the
  charter after the `gov:playbook` region, its body the file's bytes verbatim, in `ALIAS_PATHS` order, reads
  the pair back byte-equal, then removes the file. Observed by AC1 and AC6.
  **Readers:** by name: the refusal is spelled in `tools/playbook/core.py` (`run_adopt`'s docstring and
  the `ADOPT_VERBS` comment, both rewritten here) and `help/adopt.md`'s sentence naming the verb reserved,
  rewritten by S10 · by value: NO VALUE READERS, since no caller matches the refusal's text.
- **S2** — Wired at once, none overwritten. After every capture, `adopt instructions` runs
  `render_playbook.py --render-scope entry-files` with no `--force`: each captured file is gone, so the
  scope writes its wiring fresh, and a file it did not capture is refused as today. `write_entry_file`'s
  refusal names `core.py adopt instructions` beside `--force`. Observed by AC1 and AC2.
- **S3** — The legacy list. Each pair is one row of `instructions-legacy`: path `<charter>#legacy:<src>`,
  count the pair's paragraphs (§4 "Paragraphs"), the install's sha, disposition `seeded`, written by
  `write_rows`. Observed by AC1.
- **S4** — The registration ships. The `instructions-legacy` `[[ledger]]` row moves, its fields unchanged,
  from `tools/govkit/registry.toml` to `tools/playbook/kit.toml` beside `positional-refs`, whose comment
  there gives the rule: a list this kit writes into a target registers in the kit. A list holding a row no
  registration names is refused (`tools/playbook/positional.py#read_list`). The home stays under the memory
  root, outside the kit, so `update` never writes it, and an absent list reads as none (F4). Observed by AC7.
- **S5** — The pair join, `check_legacy_pairs` in `tools/playbook/instruction_units.py`: each legacy pair
  of the charter beside its row; a pair with no row, a row with no pair, or a paragraph count unequal to
  the row's is red, and an unparseable pair is red naming its line. `check_legacy` reads a `#legacy:` key
  as a pair's row, never as a stale instruction file. `run_charter_scope`'s check calls the join, so the
  `playbook render wiring` leg every install carries runs it; the shrink-only half stays the `ratchet
  (never gains)` leg's (F4). Observed by AC3.
- **S6** — Under `refuse`. `instructions.legacy = refuse` reds every listed row (`check_legacy`) and the
  join reds each pair alike, so a strict install carrying an existing `CLAUDE.md` captures it and cannot
  land until every paragraph is ruled and the pair is gone; `adopt instructions` prints `legacy — refuse:
  <n> paragraph(s) to rule before the first landing`. Observed by AC4.
- **S7** — The proposals. With no flag, `adopt instructions` prints each unruled paragraph: its key
  `<src>#p<sha8>`, its first 80 characters (PINNED) and three options, `import`, `translate <gov tag>` (the
  gov unit sharing most words with it, over `instructions_edit.py list`) and `retire`, the `ruling` kind's
  own values (F5). `--rule <key> import|translate <tag>|retire --reason <text>` writes one `ruling` record
  through `gov_record.py new ruling --imported-from <src>` (Subject the key, Ruling the choice), then
  applies it: `import` adds a `repo.legacy.<src-stem>.<n>` unit with the paragraph's text and `translate`
  the same with `amends=<tag>@<hash8>`, each by `instructions_edit.py add --manifest overlay`; `retire`
  adds nothing. The paragraph leaves its pair through `set_region` and the row's count falls by one; at
  zero the pair and the row go. A second ruling for one key is refused naming the first. Observed by AC5.
  **Readers:** by name: READER NOT IN TREE, since S7 retires no name: `retire` is a `Ruling` value
  `tools/memory-tree/build_records.py#KINDS` already admits · by value: `tools/memory-tree/adopt_program.py`
  reads `ruling` records by their Subject, which a paragraph key never matches.
- **S8** — The item, `item.adopt.instructions`, one `[[item]]` row of `tools/loop/loop.toml` after
  `item.adopt.reconstruct`, in the shape `item.adopt.practices` takes (§4 "The item"), graded by
  `check_program`. Observed by AC8.
- **S9** — The marker: one `[[marker]]` row of `tools/memory-tree/marker-words.toml`, `word = "legacy"`,
  `reader = "{prefix}/playbook/instruction_units.py"`, `reads` the pair beside its row, `kind = "pair"`,
  `owner = "TOOL-dLinkedLibrary-23"`, in the commit that first writes the word (F6). Observed by AC8.
- **S10** — The docs. `help/adopt.md` gains a section `adopt instructions` (what install does with an
  existing harness file, the block, the list, ruling a paragraph, the strict case) in place of its sentence
  naming the verb reserved, and its line in `help/README.md` names it; `WIRE-INTO-PROJECT.md`'s "One
  canonical instruction file" bullet says an existing harness file is captured by `adopt instructions`,
  never overwritten. Observed by AC9.
- **S11** — The leg `adopt instructions selftest`, argv `python {prefix}/playbook/adopt_instructions.py
  --selftest`, chunk `selftests`, subject `kit`, declared once by `python tools/run-gates/leg_factory.py
  new` as a `[[gate_leg]]` row of `tools/playbook/kit.toml` and rendered into `tools/gate-legs.json` by its
  `--write` (TOOL-dWitnessedBar-11 S1 to S3), with every manifest key the factory grades, a `ceiling`
  measured at its first clean run, a `purpose`, and `enforces = ["practice.verify"]`, the tag
  TOOL-dWitnessedBar-51 S12 gives a self-test leg, since PLAY-dOrderedCharter-7 S3's meta-check reds a leg
  with no `enforces`. Observed by AC10.

## 3. Non-goals (OUT)

- The renderer, its scopes and the render gate: dOrderedCharter's (PLAY-dOrderedCharter-20, -31). A copy
  alias going stale at a charter change, gap-deploy-26's other half, is closed there
  (`tools/playbook/render_playbook.py#write_alias_copies`).
- The `ruling` kind, the door and the `adopt` dispatcher: TOOL-dLinkedLibrary-8's; this unit adds no
  `Ruling` value (F5).
- A whole-file ruling: `adopt census` already records each harness file as an `instruction-file` practice
  (`tools/memory-tree/adopt_program.py#CLASSES`), ruled by `adopt practices`.
- The overlay and its writer: PLAY-dOrderedCharter-32's; this unit calls the instruction command.
- Judging whether a paragraph contradicts a gov unit: the record's item 11 (PINNED) calls that semantic, and
  the owner's ruling is the judge.
- A `.gemini/settings.json` merge: the renderer's scope owns how GEMINI.md is wired.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `set_region`, with `scan_regions`, the one region contract each legacy pair is read and rewritten through
- **consumes-from** `TOOL-dLinkedLibrary-12` — `marker`, the registry the `legacy` word joins, so the `gov:legacy` word is registered and not refused as unregistered
- **consumes-from** `TOOL-dLinkedLibrary-8` — `origin`, the `imported:<path>` value each ruling record carries through the door's `--imported-from`, beside the `adopt` dispatcher's reserved `instructions` verb, the `ruling` kind and the census class `instruction-file`
- **consumes-from** external — dOrderedCharter, built before this build run: `render_playbook.py`'s `entry-files` and charter scopes, `instruction_units.py`'s `check_legacy`, `instructions_edit.py`, the overlay (PLAY-dOrderedCharter-20 S5, S8, -15 S2, -31, -32 S8)
- **consumes-from** external — dWitnessedBar: the `instructions-legacy` population and the factory (TOOL-dWitnessedBar-18 S1, -13 §4)
- **consumes-from** `TOOL-dLinkedLibrary-37` — `imported:<path>`, graded on provenance by `derive_origin` from that unit on, so each ruling record `--rule` writes in the adoption build's own folder reads green (id 58)
- **hands-off** `TOOL-dLinkedLibrary-40` — `marker-words.toml`, whose `legacy` row S9 now writes in this unit's own commit (F6), so unit 40's row lands here and no namespace edit is left for it to restore (id 3)
- **hands-off** `TOOL-dLinkedLibrary-52` — `adopt_instructions.py`, its capture, paragraph key, ruling value (`retire` since rev-6, F5) and leg, which unit 52 hardens (ids 9, 40, 63, 21, 60, 62, 61, 36, 47)
- **hands-off** `TOOL-dLinkedLibrary-64` — AC8's namespace half: S9 writes no namespace row, so unit 64's check holds at this pass (id 8 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- The fixture probe of §1, DERIVED at `ec2c4c4a4`: without `--force` the scope refuses all three files;
  with it, two files' bytes are lost and `GEMINI.md` is left beside a settings file that reads past it.
- `tools/playbook/render_playbook.py#build_region` keeps every authored byte before and after the
  `gov:playbook` region and replaces only its contents, so the charter's tail survives every render.
- `instructions.legacy` allows `shrink-only` and `refuse`, default `shrink-only`, owner dOrderedCharter
  (`tools/policy/catalogue.toml`); `check_legacy` reds every listed path under `refuse`, and under either
  value a listed path no instruction file holds as stale.
- The registration sits in gov's registry and the kit's own seed is retired (the `[[retired]]` row
  `playbook/instructions-legacy-seed`, `tools/govkit/registry.toml`); `positional-refs`, the list this kit
  writes into a target, registers in `tools/playbook/kit.toml`.
- The `ruling` kind's `Ruling` is closed to `import`, `translate`, `alongside`, `retire`, `ratified` and
  `declined` (`tools/memory-tree/build_records.py#KINDS`).

### The legacy pair (I23, refined)

```
<!-- gov:playbook -->
…the rendered charter, the project block among it…
<!-- /gov:playbook -->
<!-- gov:legacy src=CLAUDE.md -->
…CLAUDE.md's bytes, verbatim…
<!-- /gov:legacy src=CLAUDE.md -->
<!-- gov:legacy src=GEMINI.md -->
…
<!-- /gov:legacy src=GEMINI.md -->
```

The close marker carries `src=` so each pair has its own open and close line, the one-open-one-close
contract of I14 (§8 F3). A file whose bytes lack a final newline gains one before the close line;
nothing else changes.

### Paragraphs

A paragraph is a run of lines between blank lines, a fenced block kept whole. Its key is
`<src>#p<sha8>`, the first eight hex of the SHA-256 of its text with whitespace runs folded to one
space, so a key survives a re-wrap and two identical paragraphs share one ruling.

### The item

```toml
# tools/loop/loop.toml, after item.adopt.reconstruct
[[item]]
tag = "item.adopt.instructions"
step = "none"
actor = "command:adopt.instructions"
needs = []
inputs = ["layer.instruction:the harness files ALIAS_PATHS names", "layer.instruction:the instructions-legacy list"]
allowance = "the charter's tail, the harness files it captures, the list's legacy rows and the ruling records"
returns = "record-kind.ruling@1"
outcomes = ["captured", "ruled", "kept", "none"]
witness = { class = "history", by = "record-kind.ruling@1" }
owner = "dLinkedLibrary"
routes = { captured = "item.adopt.instructions", ruled = "end", kept = "end", none = "end" }
waits = ["captured"]
deadline = "policy.run.owner-deadline"
on-deadline = "kept"
```

`captured` leaves paragraphs for the owner's `--rule`; `ruled` is every pair drained, `kept` a pair left
past the deadline and held shrink-only, `none` no harness file to capture. The wait, deadline and route
words are `item.adopt.practices`'s own.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `adopt_instructions.py` | file, `tools/playbook/` | none |
| `write_legacy_pairs`, `derive_paragraphs`, `set_ruling`, `check_legacy_pairs` | functions | `py.function`, each OK by `lexicon.py --suggest` |
| `adopt instructions` | verb of `core.py adopt` | `cli.flag`, asked at the pass |
| `<!-- gov:legacy src=… -->`, `<!-- /gov:legacy src=… -->` | markers | none |
| `legacy` | `[[marker]]` row | none |
| `item.adopt.instructions` | item row | none |
| `adopt instructions selftest` | leg | none |

### Migration

None in gov, which carries no legacy pair. The registration's move is additive for an adopter, whose
`update` receives the kit's row; gov's registry row leaves in the same commit, so gov's own list is read
through one registration. An adopter whose file a `--force` replaced has lost those bytes already; one
that declined `--force` still holds its file unwired, and `adopt instructions` captures it on its first run.

### Rollout

Live at landing. The `refuse` path is the strict preset's and lands with it; the default
`shrink-only` admits the block at install and only lets it shrink.

### Files touched (estimate)

- `tools/playbook/adopt_instructions.py` (new): S1 to S3, S6, S7, its plants
- `tools/playbook/core.py`: `ADOPT_VERBS` and `run_adopt`'s dispatch of `instructions`
- `tools/playbook/instruction_units.py`: S5's `check_legacy_pairs` and `check_legacy`'s pair keys
- `tools/playbook/render_playbook.py`: `run_charter_scope`'s call of the join; `write_entry_file`'s refusal text
- `tools/playbook/kit.toml`: S4's `[[ledger]]` row and S11's `[[gate_leg]]`
- `tools/govkit/registry.toml`: S4's `[[ledger]]` row removed
- `tools/memory-tree/marker-words.toml`: S9's row
- `tools/loop/loop.toml`: S8's row
- `tools/gate-legs.json`: rendered by `leg_factory.py --write`
- `help/adopt.md`, `help/README.md`, `WIRE-INTO-PROJECT.md`: S10

### Alternatives rejected

- **The block inside the region, re-emitted from a store.** A second copy of the bytes beside the
  charter; the authored tail already survives every render.
- **`--force` with a backup file.** Leaves the adopter's rules unrendered and unwired, the gap itself.
- **One proposal record per paragraph written at install.** The pair already holds each paragraph
  and its key derives from the text; a record is written when the owner rules, the fact that changes.
- **The pair join in the render gate alone.** That leg, `instruction render (one renderer of record)`,
  is gov's (`tools/govkit/registry.toml`), so no adopter would grade its own pairs.

## 5. Production-readiness checklist

- security — install writes only the charter's tail, the list and the harness files the scope owns, and
  removes a harness file only after its pair reads back byte-equal; captured bytes are data between
  markers, never executed or rendered as gov rules; `--rule` passes the owner proof, so no automated
  caller rules a paragraph.
- perf / scale — one read per harness file at install; one region rewrite and one row write per ruling.
- error / empty / loading states — no harness file: nothing captured, `legacy — none`, success; an
  unparseable pair: refused naming its line; an absent list: an empty population.
- observability — `adopt instructions` prints each paragraph's key and the count left.
- risks — a harness file past a harness's size limit stays captured whole, and the renderer's limit
  refusal (PLAY-dOrderedCharter-34) names the legacy block's contribution; `adopt_program.py` reads
  `ruling` records and a paragraph key names no census record, which the pass confirms.
- testing — the plants below, red and green, and the renderer's refusal before capture.
- migration — §4.
- user docs — `help/adopt.md`, S10.

## 6. Acceptance criteria

- **AC1** — When `python adopt_instructions.py --fixture --plant three-harness`, run in `tools/playbook/`,
  captures into a scratch repository under `%TEMP%/ai3` holding its own `CLAUDE.md`, `GEMINI.md` and Copilot file,
  the charter holds one legacy pair per file after the region, each body byte-equal to its file's bytes,
  `render_playbook.py --check-render --scope entry-files` over it succeeds, and the list holds one row per
  pair whose count equals its paragraphs.
  Red when: a file's bytes are lost or altered, a harness file is left unwired, or a row is missing.
- **AC2** — When `--plant today` runs `render_playbook.py --render-scope entry-files --aliases "claude
  gemini copilot"` over that fixture before capture, it fails naming each of the three files, their bytes
  kept; after capture the same command with no `--force` succeeds.
  Red when: the scope is not seen to refuse, or the wiring after capture needs `--force`.
- **AC3** — When `--plant pair-join` adds a row with no pair, then a pair whose paragraph count differs
  from its row, `bash tools/playbook/adopt-playbook.sh --target <fixture> --check` fails naming each key
  and succeeds without the plant; and when `--plant gained-row` adds a row after the install commit,
  `python tools/memory-tree/ratchet.py never-gains` in the fixture fails naming it `gained`.
  Red when: a pair and its row disagree, or a row is added after install, and the check passes.
- **AC4** — When `--plant strict` captures over a fixture whose `.governance/policy.toml` sets
  `instructions.legacy = "refuse"`, the charter scope's check fails naming `AGENTS.md#legacy:CLAUDE.md`;
  after `--rule` on every paragraph the pair and the row are gone and it succeeds.
  Red when: a strict install lands with an unruled paragraph.
- **AC5** — When `--plant rule` runs `core.py adopt instructions --rule <key> import --reason r`, a
  `ruling` record carrying `- **Origin:** imported:CLAUDE.md` and the ruling `import` is written, the
  overlay gains a `repo.legacy.claude.1` unit with the paragraph's text, the pair loses that paragraph and
  the row's count falls by one; a second `--rule` on the key is refused naming the first.
  Red when: a ruling leaves the paragraph in the block, or one key is ruled twice.
- **AC6** — When `--plant rerun` runs the capture again after AC1, nothing is appended, and a harness
  file that is already a copy of the charter is never captured.
  Red when: a re-run duplicates a pair.
- **AC7** — When `git grep -n 'population = "instructions-legacy"' -- tools/playbook/kit.toml
  tools/govkit/registry.toml` runs at the pass tip, it prints one line, in `tools/playbook/kit.toml`.
  Red when: the row stays in the registry alone, or sits in both.
- **AC8** — When `python tools/loop/loop_lib.py --check` runs at the pass tip it succeeds with
  `item.adopt.instructions` in the adopt program, and over a scratch copy of `loop.toml` whose row drops
  its `none` route it fails naming the item and the outcome; and `git grep -n 'word = "legacy"'
  tools/memory-tree/marker-words.toml` finds the row while `python tools/memory-tree/annotations.py check`
  names no unregistered `legacy` word.
  Red when: the item row is missing or outside the program check, or the word is unregistered.
- **AC9** — When `grep -n "adopt instructions" help/adopt.md` runs, it finds the section on the block,
  the list, ruling and the strict case, and no sentence naming the verb reserved.
  Red when: the section is absent or omits one.
- **AC10** — When a probe reads `tools/gate-legs.json` at the pass tip, the row named `adopt instructions
  selftest` carries `enforces` holding `practice.verify` and an argv naming `adopt_instructions.py
  --selftest`, and `python tools/run-gates/leg_factory.py --list` names its declaring file
  `tools/playbook/kit.toml`.
  Red when: the leg is hand-written into the manifest or carries no `enforces`.

## 7. Gates

`agent-instructions wiring` · `govkit acceptance matrix` · `playbook render wiring` · `playbook render selftest` · `playbook validity gate` · `instruction render (one renderer of record)` · `govkit selftest` · `govkit refusal join` · `recall floor arms` · `ratchet (never gains)` · `loop definition` · `annotations` · `policy check` · `policy fixtures` · `memory hygiene` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

The `adopt instructions selftest` leg S11 adds is named by the arm line below, since the leg join
resolves names against the manifest at base.

New arm: tools/playbook/adopt_instructions.py --selftest (the `adopt instructions selftest` leg) · covers AC1 AC2 AC3 AC4 AC5 AC6 · the plants over scratch repositories under `%TEMP%`, the failing case a row whose count is planted one above its pair's paragraphs, staged by removing S5's count compare · none

## 8. Open questions

- **F1 — Where do an adopter's legacy rows live, when an update overwrites gov's list?** Options:
  (a) the same file, `project-owned` in the playbook kit, so gov never ships it and an adopter
  authors it at install; (b) a second population in the overlay `.governance/instructions.toml`;
  (c) gov's engine file, rewritten at every update. (b) splits one population into two homes and two
  readers; (c) loses every adopter row at its first update. RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, by the tie-break: reuse of govkit's `project-owned` carve-out, one population, one home,
  one reader. widens: none · relaxes: none. At rev-6 the list sits under the memory root, outside the kit
  (TOOL-dWitnessedBar-18 §8 F7), which keeps (a)'s one home with no `[[files]]` rule; F4 places its
  registration.
- **F2 — Where does the legacy block sit?** Options: (a) in the charter's authored tail, after the
  `gov:playbook` region; (b) inside the region, re-emitted at each render from a stored copy. (b) is a
  second copy of the adopter's bytes. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3:
  `tools/playbook/render_playbook.py#build_region` keeps the tail byte for byte, and the tail follows the
  whole region, the project block included, which is the clause's "after the project block".
  widens: none · relaxes: none
- **F3 — The close marker's spelling.** I23 proposed `<!-- /gov:legacy -->`, one close shared by
  every pair, which the region factory's one-open-one-close contract (I14) refuses. Options: (a) the
  close carries `src=<path>`; (b) one pair holding every file. (b) loses the per-file row the list
  keys. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3; I23's owner refines its spelling, said
  in this unit's return. widens: none · relaxes: none
- **F4 — Where is an adopter's legacy row registered, and which leg grades its pair?** Options: (a) the
  `[[ledger]]` row moves to `tools/playbook/kit.toml`, the pair join runs in the charter scope's check,
  which every install's `playbook render wiring` leg runs, and the shrink-only half stays the `ratchet
  (never gains)` leg's; (b) the row stays gov-only and the join runs in the render gate, so an adopter
  grades nothing. RESOLVED (agent, 2026-12-08, delegated): options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18 — (b) leaves an adopter's list refused by `read_list` and its pairs ungraded, the gap
  again; (a) follows `positional-refs`, the kit's other list written into a target.
- **F5 — Which `Ruling` values does a paragraph take?** Options: (a) the kind's own `import`, `translate`
  and `retire`, as a practice ruled by `adopt practices` takes them; (b) new values `unit`, `amend` and
  `discard`, added to the closed set. RESOLVED (agent, 2026-12-08, delegated): options: (a) > (b) · pick:
  (a) · admitted-by: principle.p18 — one vocabulary for the owner across the adopt program and no change
  to `build_records.py`; rev-4's note that the values sit on unit 8's row does not hold at the head.
- **F6 — Who writes the `legacy` marker row?** Options: (a) this unit, in the commit that first writes
  the word, as `marker-words.toml`'s own header requires; (b) TOOL-dLinkedLibrary-40, one step after,
  leaving this unit's landing red on the `annotations` markers arm. RESOLVED (agent, 2026-12-08,
  delegated): options: (a) > (b) · pick: (a) · admitted-by: principle.p18 — no landing is red by plan,
  and unit 40's row lands here unchanged.

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 23, the adopter-instructions record
  items 15 and IA-5 and its folds' item 15, flow-steps.md:718, PLAY-dOrderedCharter-15, -20, -32,
  TOOL-dWitnessedBar-18, TOOL-dLinkedLibrary-8's `adopt` dispatcher and `ruling` kind, I14, I23 and
  scout D's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-37, TOOL-dLinkedLibrary-40, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 S8, S11 · §4 The item, Files touched · §6 AC8, AC10 · §7 · re-grounded by the
  cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 67 and 68: the
  leg is declared through `leg_factory.py new` in `tools/playbook/kit.toml` with `enforces`, and the
  item row is spelled whole in TOOL-dDeclaredLoop-12's schema, graded by `check_program`; Files touched
  drops the `ruling` row's values, since TOOL-dTotalRecall-1's row has no value column and the paragraph
  values sit on TOOL-dLinkedLibrary-8's `ruling` row of the factory's per-kind table.
- rev-5 · 2026-12-03 · §7 · the leg line drops `agent-instructions self-test`, a leg PLAY-dOrderedCharter-31 deleted with the agent-instructions kit it retired into the renderer, no leg carrying that suite now; `agent-instructions wiring`, which the renderer now runs, stays, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-6 · 2026-12-08 · §1 · §2 preamble, S1 to S11 · §3 and its Edges · §4 Evidence, The item, Inventory,
  Migration, Files touched, Alternatives · §5 · §6 AC1 to AC10 · §7 · §8 F1, F2, F4 to F6 · §10 ·
  re-grounded at `ec2c4c4a4` by the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief. B1:
  PLAY-dOrderedCharter-31 (`5e98256fe`) retired the agent-instructions kit into the renderer, so every
  precondition, item and path is restated against `render_playbook.py`, `instruction_units.py` and the
  ledger: the three untracked paths drop, `splice_region` reads as `set_region`, the marker row moves to
  `marker-words.toml`, the item row takes unit 8's landed shape, and `WIRE-INTO-PROJECT.md`, re-read after
  `b4199ec1c`, gains a sentence while `help/adopt.md` is extended in place of a new page. B2: the
  renderer's `entry-files` scope, probed over a fixture (DERIVED, §1), refuses or under `--force`
  overwrites, so the gap is open and the unit is restated, not retired; no `--rescope`. Edges mirror
  moved: the bullets to TOOL-dLinkedLibrary-12, -18, -40, -52 and -64; their specs are unedited. Rows none.

## 10. Reuse audit

The seams extended, each read at `ec2c4c4a4`: the renderer's `entry-files` scope and its wiring
predicates (`tools/playbook/render_playbook.py#write_entry_file`), the charter scope over `#build_region`,
whose authored tail holds the block, and its check (`#run_charter_scope`); the list's reader and grade
(`tools/playbook/instruction_units.py#read_legacy`, `#check_legacy`); the factory's `write_rows` and the
`ratchet (never gains)` leg, which already grades shrink-only and a list new at the base; the kit's
`positional-refs` registration, the pattern S4 follows; the inline region block's `set_region`;
`tools/playbook/core.py#run_adopt` and its owner proof; the `ruling` kind's closed values; and the
instruction command `instructions_edit.py add --manifest overlay`. Scout D's row for this unit
(`memory/builds/dLinkedLibrary/build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md`) placed the
refusal and the overwrite in the retired installer; both now sit in `write_entry_file`. No existing seam
captures a file before wiring it, so S1 adds the capture in the playbook kit. At rev-1 `python
tools/codebase-map/reuse_lookup.py "wire an existing harness instruction file into the charter without
overwriting its bytes"` ranked `wired`, `parse_charter`, `resolve_charter_path` and
`resolve_harness_path`, none a capture. At rev-6 the recall probe below exited with a traceback in
`tools/playbook/tag_index.py#load_extractors`, so no recall result stands for this revision.

Recall terms used: `python tools/memory-recall/query.py "what happens to an adopter's existing CLAUDE.md at install" --terms "legacy block adopt.instructions CLAUDE.md GEMINI.md copilot wiring force overwrite instructions.legacy shrink-only"`
````

### task:reuse

<!-- gov:fact key=cmd:6084c9ca97e0:78e6b7217a7e class=witnessed -->

```
not searched — the record has no Matches section · memory/builds/dLinkedLibrary/build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@eab4ee3d197f class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-23 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````

### task:reuse

<!-- gov:fact key=cmd:48008bec2ab8:78e6b7217a7e class=witnessed -->

```
not searched — the record has no Matches section · memory/builds/dLinkedLibrary/build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-1-prompt-writer.md]
