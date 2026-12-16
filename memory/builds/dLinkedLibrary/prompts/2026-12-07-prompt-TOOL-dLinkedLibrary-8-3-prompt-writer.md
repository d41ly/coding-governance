**Serves:** log TOOL-dLinkedLibrary-8
**Caused-by:** TOOL-dLinkedLibrary-8

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-8

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-8 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-3-prompt-writer.md role-sha=05124eca6a8e task-sha=fbd3c641f24f -->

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
- unit: TOOL-dLinkedLibrary-8 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-8`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:d28c6efdb2b8 class=claimed -->

Frame the spec-writer's revision of unit 8 from rev-7 to rev-8 per the brief's items R1 to R5, and the checks its acceptance names.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:a9dfb87a4283 class=witnessed -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-8 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-8`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> speed this build up by: Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe. Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md` (rev-7) to rev-8, so its builder
can build it at the run branch's head. The builder, workflow run `wf_c3c37f19-6ca`, checked rev-7 against `8475bfb99`
and stopped before any edit. It found two statements that cannot be built as written and two design points left open.
It also found that every other precondition the spec cites holds at that head.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
- **R1 — the decisions item's probe outcome.** `tools/loop/loop_lib.py#check_probe_outcomes` (TOOL-dPlacedRequest-7
  S8) refuses a role item outside `item.probe.` that lacks the outcome `probe` routed to
  `tools/loop/loop_lib.py#PROBE_STAND_IN`. `item.adopt.decisions` is a role item, so it gains `probe` routed there, in
  section 4 "The items", in S9 and in AC10.
- **R2 — the ruling's closed set.** `tools/memory-tree/build_records.py#read_record` compares a closed value exactly,
  so a parameterised `amend <tag>` can never be a member. The `ruling` row's `closed` holds this unit's own literal
  words alone: `import`, `translate`, `alongside` and `retire`, then `ratified` and `declined`. The
  instruction-paragraph rulings (`unit`, `amend <tag>`, `drop`) are TOOL-dLinkedLibrary-23's to add with the reader
  that holds them. Restate this as a hands-off edge to that unit and drop the set from section 4 "The kinds".
- **R3 — where the below-floor round count lives.** Settle it as section 8 F8, `RESOLVED (agent, 2026-12-07,
  delegated):` (a), with `options: (a) the build's budget > (b) a round flag · pick: (a) the build's budget ·
  admitted-by: principle.p18`. Under (a), each below-floor `--rate` draws one `re-dispatch` on the adoption build's
  budget through `tools/loop/budget.py` `draw`, the cause section 4 already names for `item.adopt.decisions`.
  `tools/loop/budget.py#count_returns` already answers the draws naming an item and whether they passed
  `flow.route-backs`, but no verb of `tools/loop/budget.py#main` prints it. So this unit adds a `count --build <slug>
  --item <tag>` verb over it, printing `<n> converging|non-converging`, and `tools/loop/budget.py` joins Files
  touched. `adopt_program.py` runs both verbs as subprocesses found by `resolve_kit_dir`, since no kit imports a
  sibling. `flow.route-backs` is then read by `count_returns`, not by S6: S10 says so. Against (b): a caller-typed
  `--round` is a count the caller could lie about. S6, S10 and AC4 say this.
- **R4 — the `at-adoption` trace and the dossier landing.** Settle it as section 8 F9, marked as R3's is, with
  `options: (a) a brief record through the door > (b) a marker file`, the pick (a). Under (a), a run under
  `at-adoption` or `on-ask` writes its brief through the door as a `research` record. The record is named
  `<date>-build-<unit id>-reconstruct-brief.md` and caused by the newest `census` record. A second `at-adoption` run
  finds it and exits 2 naming it. `adopt reconstruct --land <dossier file> --reconstructed-from <sha> --source
  <path>…` lands one returned dossier under the map's `features/` with the column-0 `**Origin:**` line S8 names. It
  refuses a dossier whose name already exists. Against (b): a marker file is an untyped record the door never sees.
  S8 and AC7 say this.
- **R5 — the untracked ledger homes.** Two `[[ledger]]` homes are untracked at `8475bfb99`:
  `memory/project/severity-unlabelled.txt` and `memory/project/live-rows.txt` (DERIVED, `git ls-files` at that head).
  The `ledger` sentinel's grade in S1 reads an untracked registered home as `unseeded` and prints it, never a
  refusal. Only a `leg` that names no leg of `tools/gate-legs.json` refuses, which is what AC9's exit 1 observes. S1
  and AC9 say this.
- Every bare `path:line` cite is re-spelled with a symbol or a section. Write no numeric fact without an id, a
  path#symbol, PINNED or DERIVED on its line. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the
  lander. List these items and this brief in the section 9 rev-8 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
- Unit 8 is at rev-8, `INPROGRESS`, and its section 9 rev-8 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-8` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md@fdaf9536c647 class=claimed -->

```
- Code. Nothing is built for unit 8 yet, and this revision builds nothing.
- Any spec but unit 8, TOOL-dLinkedLibrary-23 included: its edge names what it takes over, and its own spec moves
  when that unit is revised.
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@1d71667a1258 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@1d71667a1258 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-8 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-3-prompt-writer.md]
