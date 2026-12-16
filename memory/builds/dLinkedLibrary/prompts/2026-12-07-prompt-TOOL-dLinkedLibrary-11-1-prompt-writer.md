**Serves:** log TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-11

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-11 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-1-prompt-writer.md role-sha=05124eca6a8e task-sha=df6cf592b3c6 -->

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
- unit: TOOL-dLinkedLibrary-39 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-39-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-11`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:795efdd6b4f0 class=claimed -->

Frame the rev-4 alignment of TOOL-dLinkedLibrary-11: restate its preconditions and design to unit 4's annotations arms and the legacy ledger factory as landed, keep unit 44's scan_comment_lines as an unbuilt precondition, drop kit-version rows, re-spell bare path:line cites, and re-verify every claim at the run branch's head.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:92f5f40f8513 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-39 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-39-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-11`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at the run branch's head, `TOOL-dLinkedLibrary-4`, `TOOL-dLinkedLibrary-17` and
`TOOL-dLinkedLibrary-39` built and `TOOL-dLinkedLibrary-44` building before it at order 13. Settle any fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and
record it as a section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
- **R1 — unit 4's arms as landed.** `TOOL-dLinkedLibrary-4` is CLOSED at `f0246739a`: re-read `parse_note_line`,
  `check_resolve`, `derive_defined_ids` and `derive_touched_blocks` in `tools/memory-tree/annotations.py` by symbol, and
  `extract_comment_spans` in `tools/lib/extract_code.py` (the canonical copy; four kits carry inline copies under the
  `extract_code` parity row). Restate every precondition and design claim that reads a signature, a return shape or a
  verdict word to what landed, and cite each by full path and symbol.
- **R2 — the ledger factory as landed.** Re-read `compare_counts`, `compare_to_base` and `carry_renames` in
  `tools/lib/legacy_ledger.py`, the seed verb, and one landed `[[ledger]]` table (`tools/drift-audit/kit.toml` holds two)
  by their real keys; restate S3's two tables to the landed table shape. `derive_pin_hash` lives in
  `tools/memory-tree/design_lib.py`.
- **R3 — unit 44's seam.** `scan_comment_lines` does not exist yet: `TOOL-dLinkedLibrary-44` (order 13) mints it, as its
  section 2 S1 states. Keep it as a precondition named by unit 44's spec and S item, not as a landed symbol.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop the Files touched notes and rows that exist only to move one (`tools/memory-tree/check-memory-hygiene.sh`
  among them, with rev-3's `branch-guard self-test` leg if that row was its only reason).
- **R5 — positional cites.** Section 1 cites records as bare `path:line` ranges; re-spell each as a record path with a
  section or heading name, and so every other bare `path:line` in the spec, a fixture or expected-output string included.
- **R6 — `memory/map/generated/symbols.json`.** A generated output is admitted to a pass undeclared: keep it out of Files
  touched, saying the pass runs its generator and stages what it rewrites.
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-4 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
- Unit 11 is at rev-4 with every item folded; its section 9 rev-4 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-alignment-brief.md@e53f6143ce48 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 11.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md@95c64af9b4f7 class=claimed -->

````
# TOOL-dLinkedLibrary-11 — the annotation resolve check's legacy and the untouched long comment blocks registered as ledger populations

**Status:** DEFERRED · rev-3 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 14 · advances TOOL-dLinkedLibrary-26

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
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Comment load is unbudgeted: comments are 41% of code bytes and about 29% of commits add a long block
(gap-mem-18). The systems round set the budget (PINNED), "a block a commit touches is at most 12 lines, and a
head line at most 160 B" (PINNED), with the untouched legacy blocks over 12 lines a ledger population keyed by
path and block anchor, and the resolve check's legacy a second one, never a count a drained block could
offset (`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md:334-337`;
retrofit, `2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md:155-157`). This unit adds the budget arm and
registers both populations through the ledger factory, so the `annotation-resolve-legacy` rows hold
what TOOL-dLinkedLibrary-4's resolve arm finds unresolved at seed, `untouched-long-blocks` holds every
long block no commit has touched, and each shrinks only.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each DEFERRED at base `5fede642` and landed before
this build run: the ledger factory `tools/lib/legacy_ledger.py`, its memory-tree copy
`tools/memory-tree/legacy_ledger.py`, the `[[ledger]]` registration and `read_registrations`,
`read_rows`, `write_rows`, `compare_counts`, `compare_to_base` and `carry_renames`
(TOOL-dWitnessedBar-13 S1 to S5, S8), the seed verb `python legacy_ledger.py seed` (TOOL-dWitnessedBar-15
S1), the ceiling population `drift-pins` that holds drift's pins (TOOL-dWitnessedBar-16), and the pin
hash `derive_pin_hash` (PLAY-dOrderedCharter-24 S7). From this build: `parse_note_line`,
`scan_annotations`, `extract_comment_spans`, `derive_touched_blocks` and `check_resolve`
(TOOL-dLinkedLibrary-4).

- **S1** — The budget arm, `check_block_budget(root, base)` in `tools/memory-tree/annotations.py`,
  behind `annotations.py check --only budget`: each comment block a hunk touches since
  `resolve_compare_base(root)`, from `derive_touched_blocks`, is at most 12 lines (PINNED), and each `gov:note`
  head line `parse_note_line` reads is at most 160 bytes (PINNED); each breach is red with its path, its block's
  first line and its size. An untouched block over 12 lines (PINNED) is admitted only as a row of
  `untouched-long-blocks` (S3). Observed by AC1.
- **S2** — The block anchor, `derive_block_anchor(path, block)`: `derive_pin_hash` of the block's first
  comment line's text, followed by `#<n>` when the same first line opens an earlier block of the file,
  `<n>` its ordinal from 2. It holds no line number, so the factory's line-number refusal admits it,
  and a block that moves keeps its key. Observed by AC2.
- **S3** — Two `[[ledger]]` tables in `tools/memory-tree/kit.toml`, in TOOL-dWitnessedBar-13 §4's field
  names (I15):
  `annotation-resolve-legacy` (`leg = "annotations"`, `seed = ["python3",
  "{prefix}/memory-tree/annotations.py", "check", "--only", "resolve", "--measure"]`, `key = "site"`,
  `fields = ["path", "ref"]`, `drain = "key"`, `direction = "shrink-only"`, `home =
  "memory/project/annotation-resolve-legacy.txt"`), the count a path's comment lines citing the ref;
  and `untouched-long-blocks` (`leg = "annotations"`, `seed` the same argv with `--only budget`,
  `key = "site"`, `fields = ["path", "anchor"]`, `drain = "hunk"`, `direction = "shrink-only"`, `home =
  "memory/project/untouched-long-blocks.txt"`), the count the block's lines. `--measure` prints one row
  per key, its fields then its count, TAB-separated, as TOOL-dWitnessedBar-15 §4 reads a seed; the resolve
  measure reads the `every-comment-ref` population whatever `annotations.resolve-scope` says, so a switch
  of value never strands a row. Observed by AC3.
- **S4** — The arms read their populations. `check_resolve` under `every-comment-ref` passes each
  measured unresolved citation to `compare_counts(measured, declared, "shrink-only")` and
  `compare_to_base`: a declared row at or under its count prints as `legacy`, never green; an
  `undeclared site` (a new dangling citation), a `count rose` and a `gained` row are red; an
  `unmeasured row` (a citation that now resolves or is gone) is red until the row leaves the home.
  Under `notes` the population is not graded and the arm prints `annotation-resolve-legacy · not graded
  under notes`. `check_block_budget` reads `untouched-long-blocks` the same way, and a touched block
  that was a row is graded by S1's cap, its row drained by the hunk. A rename is carried by
  `carry_renames` before either compare. Observed by AC4 and AC5.
- **S5** — The seed at the pass: `python legacy_ledger.py seed --population annotation-resolve-legacy`
  and `--population untouched-long-blocks` write both homes at the pass's base, each opening with the
  header the factory renders; the row counts are DERIVED at the seed and printed in the pass's
  acceptance ledger. The two home names join `PROJECT_REGISTRY_EXTRA` in `.memory-tree.conf`, so
  hygiene check 3 admits them, and each gains a `<home> merge=rows` line in `.gitattributes`.
  Observed by AC3 and AC6.
- **S6** — drift's report of the same question retires with its pin: the signal
  `source_cited_ids_resolving_to_no_record` and its builder `build_source_cited_ids_with_no_record` are
  deleted from `tools/drift-audit/drift_report.py` with its entry in the signal list, its pin row
  leaves the `drift-pins` population (at base the `PINS` key at `tools/drift-audit/drift_signals.py@6d736c56:308`
  and its `RATCHETS` row at `:456-457`), and its README row goes. The resolve arm's
  `every-comment-ref` population and `annotation-resolve-legacy` answer "does a source citation
  resolve" once (§8 F1). The builder's definitions half already lives in `annotations.py` as
  `derive_defined_ids` (TOOL-dLinkedLibrary-4 S7), which the builder imports; the deletion removes that
  import and leaves `check_resolve` the function's one caller, its defined set unchanged. Observed by AC7.
  **Readers:** by name: `build_source_cited_ids_with_no_record` at `tools/drift-audit/drift_report.py@8fb2b38b:2204`
  and `:3531`; `source_cited_ids_resolving_to_no_record` at `tools/drift-audit/drift_report.py@8fb2b38b:2205`,
  `tools/drift-audit/drift_signals.py@6d736c56:308` and `:457`, `tools/drift-audit/README.md:147`, and
  `tools/drift-audit/selftest.py@632a9122:2826` and `:2940`, whose two arms move to the resolve arm's plants and
  to another report-only signal; `memory/map/generated/symbols.json@e9c57b33:2841` is a render, regenerated ·
  by value: the `drift-audit records` leg's `--check`, which grades the pin's status column; no
  reader outside drift-audit compares the signal's value, its name spelled nowhere else in `tools/`
  (`git grep` at base).
- **S7** — The plants, on `annotations.py --fixture --plant <case>` (TOOL-dLinkedLibrary-4 S9):
  `budget-touched`, `budget-head`, `anchor-moves`, `legacy-held`, `legacy-gained`, `legacy-drained`,
  `blocks-held`, `blocks-touched`, `legacy-renamed`. Observed by AC1 to AC5.
- **S8** — `help/annotations.md` (TOOL-dLinkedLibrary-4) gains a section on the budget, the two
  populations and how a row drains. Observed by AC8.

## 3. Non-goals (OUT)

- The ledger factory, its grammar, merge class, seed verb and copy route: TOOL-dWitnessedBar-13's and
  -15's. The conversion of drift's `PINS` into `drift-pins`: TOOL-dWitnessedBar-16's; this unit takes one
  row out of that population.
- The resolve arm's own rule and the touched-block finder: TOOL-dLinkedLibrary-4's.
- The `annotations` leg that runs both arms: TOOL-dLinkedLibrary-7's.
- Draining either population. A pass that touches a long block drains its row by the hunk; nothing here
  shortens a comment.
- A ledger population per waiver word (`gov:conf-allow-*`, `gov:literal-*`): TOOL-dLinkedLibrary-12's
  marker members name their reading checks, and their populations are their checks' builds'.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-4` — `parse_note_line`, with `check_resolve`, `derive_defined_ids`, `derive_touched_blocks` and `extract_comment_spans`, whose findings and blocks the two populations hold, `derive_defined_ids` the defined set S6's deletion leaves `check_resolve` alone calling
- **hands-off** `TOOL-dLinkedLibrary-7` — `annotation-resolve-legacy`, with `untouched-long-blocks` and `check_block_budget`, the populations and the budget arm the `annotations` leg runs and names as its `[[ledger]]` `leg`
- **consumes-from** external — dWitnessedBar's ledger factory, seed verb and `drift-pins` population (TOOL-dWitnessedBar-13, -15, -16); dOrderedCharter's `derive_pin_hash` (PLAY-dOrderedCharter-24 S7)
- **consumes-from** `TOOL-dLinkedLibrary-44` — `scan_comment_lines`, the non-empty default population the `annotation-resolve-legacy` seed reads (id 22)
- **hands-off** `TOOL-dLinkedLibrary-52` — `derive_block_anchor` and the budget's compare base, which unit 52 settles (ids 69, 70)

## 4. Design

### Evidence

- The pin `"source_cited_ids_resolving_to_no_record": 2` sits at `tools/drift-audit/drift_signals.py@6d736c56:308`
  with its RATCHETS row at `:456-457`; its comment says both survivors "belong to one foreign build
  whose records were minted and never written" and every other dangling citation is a fixture dropped
  by slug "with NO waiver list" (`:298-307`).
- TOOL-dWitnessedBar-16 converts `PINS` into the `ceiling` population `drift-pins`
  (`tools/drift-audit/drift-pins.txt`) and retires the six RATCHETS rows naming `drift_signals.py`.
- No comment-block length measure exists at base: `git grep -n "comment block"` finds only
  memory-recall's chunker (scout B, row 11).
- The factory refuses a key field that is a bare integer or ends in `:<digits>` (TOOL-dWitnessedBar-13
  §4 "The ledger file"), so a block cannot be keyed by its line.

### The two homes

```
# ledger · annotation-resolve-legacy · key site path,ref · direction shrink-only · drain key
tools/x/y.py	TOOL-zGone-3	1	5fede642	seeded

# ledger · untouched-long-blocks · key site path,anchor · direction shrink-only · drain hunk
tools/x/y.py	3f9c2a71	27	5fede642	seeded
tools/x/y.py	3f9c2a71#2	14	5fede642	seeded
```

### What each compare means here

| Factory finding | `annotation-resolve-legacy` | `untouched-long-blocks` |
|---|---|---|
| declared, at or under count | `legacy`, printed | `legacy`, printed |
| `undeclared site` | a new dangling citation, red | an untouched block over 12 lines (PINNED) not seeded, red |
| `count rose` | more lines cite the dangling ref, red | the block grew, which only a touch can do, so S1 reds it first |
| `unmeasured row` | the ref resolves or is gone: remove the row | the block was cut or touched: remove the row |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_block_budget`, `derive_block_anchor` | functions, `annotations.py` | `py.function`, asked at the pass |
| `--measure` | flag of `annotations.py check` | none |
| `annotation-resolve-legacy`, `untouched-long-blocks` | ledger populations | none |
| `memory/project/annotation-resolve-legacy.txt`, `memory/project/untouched-long-blocks.txt` | ledger homes | none |
| the plants of S7 | fixture cases | none |

### Migration

The seed of S5 at the pass's base. An adopter seeds both at install through TOOL-dWitnessedBar-15's
seed verb, which reads the registration; its homes hold its own tree's rows.

### Rollout

Live at landing; the arms gate once TOOL-dLinkedLibrary-7's leg runs them in the same build run.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S2, S4, `--measure`, S7's plants
- `tools/memory-tree/kit.toml`: S3's two tables
- `memory/project/annotation-resolve-legacy.txt`, `memory/project/untouched-long-blocks.txt` (new):
  written by the seed verb, S5
- `.memory-tree.conf`: `PROJECT_REGISTRY_EXTRA`, S5
- `.gitattributes`: two `merge=rows` lines, S5
- `tools/drift-audit/drift_report.py`, `tools/drift-audit/drift-pins.txt`, `tools/drift-audit/README.md`,
  `tools/drift-audit/selftest.py`: S6; `KIT_DRIFT_AUDIT_VERSION` moved
- `memory/map/generated/symbols.json`: re-rendered by `gen_map.py --write`, never edited
- `help/annotations.md`: S8
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION` moved

### Alternatives rejected

- **A count of long blocks.** A drained long block would offset a newly grown one, the audit's M4
  finding that replaced the first design's count over blocks of 9 or more.
- **Keying a block by its line.** The factory refuses it, and every edit above the block would move it.
- **Keeping drift's report and pin beside the ledger.** Two readers of one question, each with its own
  tolerance; drift's own straggler signal states the rule (`tools/drift-audit/drift_report.py@8fb2b38b:2300`).

## 5. Production-readiness checklist

- security — the homes are written only by the factory's atomic `write_rows`, and the seed argv runs
  with no shell.
- perf / scale — the budget measure lexes each tracked code file once; the resolve measure reuses
  `scan_annotations`' narrowing for notes and reads comment lines for every id, one pass per file.
- error / empty / loading states — a seed that fails leaves an `# unarmed` home, never an empty green
  one (TOOL-dWitnessedBar-15 S2); `legacy` rows print, never green.
- observability — every arm prints its population's row count and each legacy row it admits.
- risks — the long-block population may hold thousands of rows at seed; a row is one line, and the
  merge class resolves concurrent drains row by row.
- testing — S7's plants, red and green.
- migration — S5's seed.
- user docs — `help/annotations.md`, S8.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py --fixture --plant budget-touched` runs `check --only budget`
  over a commit touching a 13-line comment block, it exits 1 naming the block and `13 lines`; a 12-line
  touched block passes; under `--plant budget-head` a 161-byte `gov:note` head line exits 1 naming
  `161 B`.
  Red when: a touched block over 12 lines or a head line over 160 B passes (PINNED).
- **AC2** — When `python annotations.py --fixture --plant anchor-moves` inserts ten lines above a long
  block and re-derives its anchor, the anchor is unchanged, and a second block opening with the same
  line reads `#2`.
  Red when: a moved block changes key, or two identical first lines share one key.
- **AC3** — When `python legacy_ledger.py seed --population annotation-resolve-legacy` runs at the pass,
  the home opens with the header `# ledger · annotation-resolve-legacy · key site path,ref · direction
  shrink-only · drain key`, holds one row per unresolved comment citation `annotations.py check --only
  resolve --measure` prints, and `read_registrations` lists both populations.
  Red when: a measured citation has no row, a row's header disagrees with its registration, or a
  population is missing from the registrations.
  figure: DERIVED at the seed.
- **AC4** — When `python annotations.py --fixture --plant legacy-held` runs `check --only resolve`, the
  seeded dangling citation prints as `legacy` and the arm exits 0; under `--plant legacy-gained` a
  second file citing the same ref exits 1 naming it; under `--plant legacy-drained` the ref now resolves
  and the arm exits 1 naming the row to remove.
  Red when: a new dangling citation passes, or a drained row stays without a finding.
- **AC5** — When `python annotations.py --fixture --plant blocks-held` runs `check --only budget`, an
  untouched 20-line block that is a row prints `legacy` and exits 0; under `--plant blocks-touched` a
  commit touching it exits 1 naming its size; under `--plant legacy-renamed` a renamed file's rows carry
  to the new path and the arm exits 0.
  Red when: a touched legacy block passes, or a rename reads as a drain and a gain.
- **AC6** — When `grep -n "annotation-resolve-legacy\|untouched-long-blocks"` runs over `.memory-tree.conf`
  and `.gitattributes`, each home is named once in `PROJECT_REGISTRY_EXTRA` and once with `merge=rows`.
  Red when: hygiene check 3 or the merge driver would not see a home.
- **AC7** — When `python tools/drift-audit/drift_report.py --json` runs after the pass, no record names
  `source_cited_ids_resolving_to_no_record`, and `git grep -n "source_cited_ids_resolving_to_no_record"
  -- tools` prints nothing.
  Red when: the drift signal or its pin row survives beside the ledger.
- **AC8** — When `grep -n "untouched-long-blocks" annotations.md` runs over the help page, it finds the
  budget section naming both populations and how a row drains.
  Red when: the page does not describe the budget.

## 7. Gates

`drift-audit selftest` · `recall floor` · `recall floor arms` · `kit/dogfood doc parity` · `transition-audit arms` · `straggler-guard arms` · `policy fixtures` · `memory hygiene` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

`drift-audit records` runs `drift_report.py --check` unguarded on every bar and reads S6's change; the
`annotations` leg is TOOL-dLinkedLibrary-7's and does not exist at this spec's base.

New arm: tools/memory-tree/annotations.py · covers AC1 AC2 AC4 AC5 · the S7 plants, each failing case staged by deleting the cap or the ledger compare from its arm · none
New arm: tools/drift-audit/selftest.py · covers AC7 · its report-only pin arm re-pointed at another report-only signal, staged by the retired signal's name left in the list · none

## 8. Open questions

- **F1 — What happens to drift's `source_cited_ids_resolving_to_no_record` once the legacy is a keyed
  population?** Options: (a) the signal and its pin row retire, the resolve arm and its ledger the one
  reader; (b) the signal stays report-only and pinless; (c) both stay. (c) holds one tolerance in two
  homes, a scalar and a keyed list, and (b) keeps a second answer to "does a source citation resolve"
  over a population the arm reads differently, ids in any text against ids in comment lines, so the
  two disagree on a string literal. (a) narrows what is reported: an id cited only inside a string
  literal is graded by nothing, which §5's risks would otherwise hide, and the arm gates what drift only
  reported. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich survivor, a
  gate where there was a report, by drift's own rule that two readers of one question are two answers
  to it. widens: none · relaxes: none
- **F2 — What keys a block?** Options: (a) `derive_pin_hash` of its first comment line, with an ordinal
  for a repeat; (b) the enclosing definition's qualified name; (c) the block's line number. (c) is
  refused by the factory, and (b) leaves a top-level block and two blocks in one definition without a
  key. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the only option keying every block, and
  the tie-break's reuse of `derive_pin_hash`, the normaliser the chain's pins share. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 11, systems `[design-annotations]`
  Budget, retrofit `[ledger]` and the audit's M4, TOOL-dWitnessedBar-13 §4, -15 §4, -16 S3,
  TOOL-dLinkedLibrary-4's arms, and scout B's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-44, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard the Files touched path `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seams extended are TOOL-dWitnessedBar-13's ledger factory, registered through `[[ledger]]` tables
and read by `compare_counts`, `compare_to_base` and `carry_renames`, with its seed verb
(TOOL-dWitnessedBar-15 S1); TOOL-dLinkedLibrary-4's `check_resolve`, `derive_touched_blocks` and
`extract_comment_spans`; and `derive_pin_hash` (PLAY-dOrderedCharter-24 S7) for the block key.
`python tools/codebase-map/reuse_lookup.py "shrink-only legacy population of dangling comment citations
and long comment blocks"` ranked `population` (`tools/govkit/refusal_join.py`), `scan_missing_citations`
(`tools/memory-tree/tree_lib.py`), `check_shrink_row` (`drift_report.py`) and `check_legacy_homes`
(`tools/policy/policy.py`); each is one registry's own shrink check, the class the factory replaces, so
no existing seam at base fits and the factory is the seam. Scout B's row proposed `key = "record"` for
the resolve legacy; S3 keys it by site, path and ref, so a second file citing a known dangling id is a
gain. Scout B's `tools/codebase-map/map_lib.py@ab4fc2c3:714` for the lexer is stale (`:663` at base). The recall query returned
scout B's row, systems' Budget paragraph and retrofit's ledger line.

Recall terms used: `python tools/memory-recall/query.py "how are dangling comment citations and long comment blocks held as shrink-only legacy" --terms "ledger population annotation-resolve-legacy untouched-long-blocks shrink-only scalar pin touched-block budget 12 lines block anchor"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@13154998d82a class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@13154998d82a class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-39 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-39-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-1-prompt-writer.md]
