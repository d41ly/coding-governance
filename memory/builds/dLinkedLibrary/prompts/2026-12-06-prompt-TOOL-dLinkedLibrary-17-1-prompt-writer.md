**Serves:** log TOOL-dLinkedLibrary-17
**Caused-by:** TOOL-dLinkedLibrary-17

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-17

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-17 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-1-prompt-writer.md role-sha=05124eca6a8e task-sha=0e32d4848f07 -->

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
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-17`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f020fb65817f class=claimed -->

Revise unit 17 to rev-6 against the tree and unit 4 rev-7: re-verify its preconditions on the landed units 18 and 22 and on unit 4's parser, rows and arms contract, fold unit 4's hand-offs of the row's rule field and the end row, and re-cite its positional code cites by symbol.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:09dd83089ad5 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-17`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-17.md` (rev-5) to rev-6 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
- **R1 — its producers landed or moved after rev-5.** TOOL-dLinkedLibrary-18 (rev-6) and -22 (rev-7) are CLOSED,
  and TOOL-dLinkedLibrary-4 is at rev-7 (`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md`).
  Re-verify the section 2 preconditions and every scope item that consumes from them by symbol: unit 18's
  `read_region` and `iter_family`, unit 22's `derive_decision_rows`, and unit 4's `parse_note_line`,
  `scan_annotations` and each row's `block_end` and `rule` fields, its `ARMS` contract `(root, conf) -> (exit, lines)`
  with `unarmed` exiting 0 (S9), and its kit rule that a kit imports no sibling kit (F2, F10). A precondition that
  diverges is an R item of its own.
- **R2 — unit 4's hand-offs.** Unit 4 rev-6 hands this unit the row's `rule` field and the `end` row of
  `tools/memory-tree/marker-words.toml`, which unit 4's S14 registers with `owner = "TOOL-dLinkedLibrary-4"`
  and `reads` naming this unit's span arm. Fold both: the span arm skips or reports a refused row by its `rule`,
  and this spec adds no `end` row of its own.
- **R3 — positional cites.** The spec cites code as a bare `path:line` (12 hits DERIVED by
  `grep -c -E '[.](py|sh|js|toml|md):[0-9]'` on the spec at `88e32930e`); re-cite each as `path#symbol`, or
  blob-pinned where no symbol fits.
- **R4 — the section 8 forks F1 to F5.** Keep each resolution unless R1 or R2 voids its premise; one that changes is
  re-resolved with its options line.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-6 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
- Unit 17 is at rev-6 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-17` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-alignment-brief.md@ff7682fb1b5a class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 17.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-17.md@f1bc284f379f class=claimed -->

````
# TOOL-dLinkedLibrary-17 — typed edges from annotations, front matter, dossiers and decision rows, and the span rule with `gov:end <tag>`

**Status:** DEFERRED · rev-5 · 2026-11-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 13 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0254@e703feac whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-17-deviation-171.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-17-deviation-171.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-17-deviation-172.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-17-deviation-172.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-17-deviation-173.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-17-deviation-173.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-22 |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A `gov:note` has no code extent: nothing says where an annotated block ends, and 68% of a feature's
outside spans sit in no derivable definition (gap-mem-31). The decision-to-feature join runs one way:
the `roles` dossier lists 11 spec ids and omits both decision rows that name the feature (gap-mem-32).
Decision rows and bug classes relate to nothing they decide or came from (gap-mem-39). This unit adds
the extractors that emit typed edges from annotations, bug-class front matter, dossiers and decision
rows into PLAY-dOrderedCharter-28 S5's site-adapter table, reads the `decides` TOOL-dLinkedLibrary-22
writes on decision rows, and lands the span rule: a note's span is its definition's extent where one
derives and runs to `gov:end <tag>` only where none does, each malformed pairing refused and seen red
on a planted file, and the span share re-measured with the map's own extractors (night pass, point 4,
`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md:249-262`).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each DEFERRED at base `5fede642` and landed before
this build run: the edge registry `tools/playbook/edges.toml` with `part-of`, `implements`, `decides`
and `caused-by` (PLAY-dOrderedCharter-24 S1, -28 S1), the parser, its record shape and
`parse_edge_target` (PLAY-dOrderedCharter-24 S3), the site-adapter table in
`tools/playbook/edge_grammar.py` (PLAY-dOrderedCharter-28 S5), the definition extents, which
TOOL-dTotalRecall-8 S2's `extract_ranges` adds on TOOL-dTotalRecall-13's lexer block, landed in the
playbook-render kit as `tools/playbook/code_record.py`: S7 stores the tables `code_facts` and
`code_tree` (`tools/playbook/code_record.py#TABLES`), and the `CodeRecord` that
`tools/playbook/code_record.py#derive_code_record` returns derives `code_row` as the seven cells
`(path, key, kind, name, line, end_line, hash)`, keyed `<path>::<qualified name>` (I18), with no
`blob` and no `text` cell. Every row carries an `end_line`: a ctags tag with no `end` takes its own
line (`tools/playbook/code_record.py#read_ctags_defs`). A definition's text, where a reader wants it,
is read from its file at that range. How `annotations.py spans`, a memory-tree module, reads
`code_row` across the kit boundary is §8 F5, open. The last parent precondition is the bug-class
`class` namespace (TOOL-dTotalRecall-9 S1). From this build: `parse_note_line` and
`scan_annotations` (TOOL-dLinkedLibrary-4), `read_region` and `iter_family` in `tools/lib/region.py`
and its memory-tree copy (TOOL-dLinkedLibrary-18 S2), `derive_decision_rows` with each log row's
`decides` and the `from:` field on bug classes (TOOL-dLinkedLibrary-22 S1, S5, S6). A kit imports no
sibling kit (TOOL-dGroundRules-1 §4), so `edge_grammar.py`, a playbook-kit module, reads each
memory-tree and codebase-map reader as JSON rows from a verb run as a subprocess, found through its
inline `resolve_kit_dir`, as TOOL-dBoundRoles-14 S2 reads the roles kit: `annotations.py spans --json`
(S4), `row_grammar.py --decisions --json` (TOOL-dLinkedLibrary-22 S5), and the two verbs this unit
mints by §8 F4, `gotchas.py --front-matter` and `gen_map.py --dossiers`; no kit found exits 2 naming it.

- **S1** — The annotation adapter, `extract_annotation_edges(root, rows)` in
  `tools/playbook/edge_grammar.py`'s adapter table, over the rows `annotations.py spans --json` prints:
  each `gov:note` row yields one `part-of` edge per tag, from the note's span (S4) to the tag; each
  `gov:feature <tag>` row yields one `implements` edge from the definition its line heads, or from its
  file where none derives, to `feature.<name>`. Each edge is a record in PLAY-dOrderedCharter-24 S3's shape with its path, `line`,
  the span's `end_line`, type and target, so `--check`, the resolver and the bundle read it as they read
  every other site. Observed by AC1.
- **S2** — The front-matter adapter: each `memory/gotchas/*.md` class record whose front matter, parsed
  by `gotchas.parse_front_matter` (`tools/memory-tree/gotchas.py:233`) and printed one JSON object per
  record by `gotchas.py --front-matter` (§8 F4), carries
  `from:`, a comma list of `<review record stem>#<finding id>` (TOOL-dLinkedLibrary-22 S1), yields one
  `caused-by` edge per item from the class's `class.<name>` tag to the section target
  `<review record stem>#<finding id>`; a class whose `from:` reads `none — <reason>`, or has none, yields
  none. Observed by AC2.
- **S3** — The dossier adapter: each dossier under `memory/map/features/`, parsed by `parse_dossier`
  (`tools/codebase-map/map_lib.py:1022`) and printed one JSON object per dossier by `gen_map.py
  --dossiers` (§8 F4), yields one `part-of` edge to `feature.<feature>` from each
  claimed key of its `claims` table and from each tracked path its `[paths] globs` match. The decision-row
  adapter: each row `python row_grammar.py --decisions --json` prints from `derive_decision_rows`
  (`tools/memory-tree/row_grammar.py`, TOOL-dLinkedLibrary-22 S5) with `source = "log"` yields one `decides` edge per member of its
  `decides` list, from the row's id: its `decides=<target>[,<target>]` segments, each already parsed by
  `parse_edge_target`, and the commit that first added the row (TOOL-dLinkedLibrary-22 S6). A `trailer`
  row yields none here, since PLAY-dOrderedCharter-28 S5's commit adapter types `Decided:` already. The dossier's `decisions` list yields no edge, since
  `decided-by` is a derived inverse and a declared inverse is red (PLAY-dOrderedCharter-24 S4).
  Observed by AC2 and AC3.
- **S4** — The span rule, `derive_note_span(row, code_rows)` in `tools/memory-tree/annotations.py`:
  a note whose comment block (`block_end`, TOOL-dLinkedLibrary-4 S3) is followed on its next
  non-blank line by a definition's head line spans that definition's `line` to `end_line`; a note
  inside a definition's body, with no `gov:end`, spans to that definition's `end_line`; any other note
  spans to the first later `gov:end <tag>` in its file naming one of its tags. Every `code_row`
  carries an `end_line` (§2 preconditions), so every definition derives an extent. The verb `annotations.py spans --json` prints one
  object per `scan_annotations` row with its span's `line` and `end_line`, and for a `gov:feature` row
  the key of the definition its line heads, or none, the rows S1 reads. Observed by AC4 and AC7.
- **S5** — The span arm, `check_note_spans(rows, code_rows)` (I10), a `span` entry in `annotations.py`'s
  `ARMS` table behind `annotations.py check --only span`. Per file it builds the pairing text: the
  comment text of each note whose span S4 does not derive from a definition, its marker stripped so the
  line opens `gov:note <first tag>`, and of each `gov:end <tag>` line, in line order; and reads it with
  `iter_family(text, [("gov:note", "gov:end", None)])`, the factory's family walk. Its refusals are the
  span verdicts, each printed with the original path and line: an unclosed open is `unterminated`, an
  orphan close `orphan`, a crossed pair `crossed`, a close naming another name `mismatched`; and a span
  the walk returns at depth 1 or more is refused here as `nested`, since the factory admits nesting and
  the clause does not. A `gov:end` naming a note whose span derives from a definition never meets an
  open and reads as `orphan`. Each closed pair's body is read through `read_region`; a `gov:end` names
  its note's first tag. Observed by AC5.
- **S6** — The span share re-measured with the map's own extractors, the clause's losing test, run once
  at the pass: `python tools/memory-tree/annotations.py span-share --feature <name> --pattern <regex>`
  takes the feature's outside files, the tracked files outside its dossier's `[paths] globs` whose text
  matches the pattern; a span is a run of matching lines, two matches at most 3 lines apart joining one
  run; a span is inside a derivable definition when one `code_row` with an `end_line` encloses it. It
  prints `span-share · feature <name> · <n> spans · <k> inside a derivable definition (<p>%) · hybrid
  holds` and exits 0, or `· hybrid loses` and exits 1 when `<p>` is 80 or more. The pass runs it for
  `roles` with the research's pattern
  `roles_lib|roles\.json|handoff\.py|render_agents|loadRoleIndex|role index|roles kit` and records the
  line in its acceptance ledger. A `hybrid loses` verdict is a departure from the clause: the pass
  writes deviation record 171 beside this spec and builds no `gov:end` half of S4 and S5. Observed by AC6.
- **S7** — The plants, on `annotations.py --fixture --plant <case>` (TOOL-dLinkedLibrary-4 S9):
  `span-definition`, `span-inside`, `span-end`, `span-unterminated`, `span-orphan`, `span-mismatched`,
  `span-nested`, `span-crossed`, `span-share-loses`; and on PLAY-dOrderedCharter-19 S13's
  `gov_tag.py --fixture --plant <case>`: `edges-annotation`, `edges-class-from`, `edges-dossier`,
  `edges-decision-row`. Observed by AC1 to AC6.

## 3. Non-goals (OUT)

- Writing `decides` on decision rows and `from:` on bug classes: TOOL-dLinkedLibrary-22's backfill. This
  unit reads both.
- The `refs=` segment of a `gov:note` and the `Decided:` trailer: PLAY-dOrderedCharter-28 S5's code and
  commit adapters, the first re-pointed at `annotations.py index`'s rows by TOOL-dLinkedLibrary-4, the second
  re-pointed at `commit_trailers.decided` by TOOL-dLinkedLibrary-22.
- Definition extents: TOOL-dTotalRecall-8 S2 adds `end_line` through `extract_ranges`, on the lexer
  block TOOL-dTotalRecall-13 moves into `tools/lib`. Scout B named TOOL-dTotalRecall-13 alone; the
  extent itself is TOOL-dTotalRecall-8's.
- The bundle that renders a span: PLAY-dOrderedCharter-25's. Explicit regions everywhere, NP-12's
  option, is not built.
- The `annotations` leg that runs the span arm: TOOL-dLinkedLibrary-7's.
- The note grammar, its parser and the scan: TOOL-dLinkedLibrary-4's; the region factory:
  TOOL-dLinkedLibrary-18's.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `read_region`, with `iter_family`, whose orphan, unclosed, crossed and mismatched verdicts are the span arm's refusals, `read_region` reading each closed pair's body
- **consumes-from** `TOOL-dLinkedLibrary-22` — `decides`, with `derive_decision_rows`, the log rows and their targets the decision-row adapter emits as typed edges, and `from:`, the bug-class field the front-matter adapter reads
- **consumes-from** `TOOL-dLinkedLibrary-4` — `parse_note_line`, with `scan_annotations` and each row's `block_end`, over which the annotation adapter and the span rule run
- **hands-off** `TOOL-dLinkedLibrary-7` — `check_note_spans`, the span arm behind `annotations.py check --only span` that the `annotations` leg runs
- **consumes-from** external — dOrderedCharter's edge registry, parser and adapter table (PLAY-dOrderedCharter-24 S1, S3; -28 S1, S5); dTotalRecall's `code_row` extents (TOOL-dTotalRecall-8 S2, S7) and `class` namespace (TOOL-dTotalRecall-9 S1)
- **hands-off** `TOOL-dLinkedLibrary-41` — `check_note_spans`, whose depth rule and leads unit 41 corrects; this unit's ledger answers AC5 citing it (id 4)
- **hands-off** `TOOL-dLinkedLibrary-52` — the `ARMS` table's `span` entry on a `hybrid loses` verdict, which unit 52 states (id 15)

## 4. Design

### Evidence

- No extractor emits edges at base; `git grep -n end_line -- tools/codebase-map tools/lexicon` finds
  no definition extent, so "a definition's extent where one derives" has no producer until
  TOOL-dTotalRecall-8 S2 (scout B, row 17).
- `parse_dossier` (`tools/codebase-map/map_lib.py:1022`) returns a `Dossier` with `feature`,
  `decisions`, `claims` and `globs` (`:1005-1013`); `memory/map/features/roles.md` lists 13 ids under
  `decisions`, none a row of the log (gap-mem-32's measure, 11 at the research's base).
- `derive_row_re` is at `tools/memory-tree/row_grammar.py:204`, the grammar TOOL-dLinkedLibrary-22's
  `derive_decision_rows` reads the log by; `gotchas.parse_front_matter` is at `gotchas.py:233`.
- The research's losing test: "≥80% of a feature's spans sit in a derivable symbol" loses the hybrid;
  its result, "18 of 57 spans (32%) sit in a symbol under 400 lines", was measured with a brace
  heuristic, and "the build must re-run this test with the map's own extractors and must red if the
  share is ≥80%" (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-relational-syntax.md:87-99`).

### The span, by case

```
# gov:note feature.roles — renders one role → tools/roles/README.md     ← spans the def below
def render_role(path):                                                    ← line .. end_line
    ...
    # gov:note feature.roles — reads the overlay → tools/roles/README.md  ← inside a def: to its end_line
    ...
# gov:note feature.roles — the shell glue → tools/roles/README.md         ← no def follows: to gov:end
roles_dir="$1"
# gov:end feature.roles
```

### The pairing walk

| In the pairing text | `iter_family` says | Span verdict |
|---|---|---|
| a note whose span derives from a definition | never enters the text | none |
| an open with no later close for its first tag | unclosed open | `unterminated` |
| a close with no open | orphan close | `orphan` |
| two pairs closing in the opposite order to their opens | crossed pair | `crossed` |
| a close naming another tag than the open above it | close naming another name | `mismatched` |
| a pair inside another pair | a span at depth 1 | `nested`, refused here |
| an open, then a close naming its first tag | one span at depth 0 | none; its body read by `read_region` |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `extract_annotation_edges`, `extract_class_edges`, `extract_dossier_edges`, `extract_decision_edges` | adapter functions, `edge_grammar.py` | `py.function`, asked at the pass |
| `derive_note_span`, `check_note_spans`, `derive_span_share` | functions, `annotations.py` | `py.function`, asked at the pass |
| `span-share`, `spans`, `--feature`, `--pattern` | verbs and flags of `annotations.py` | none |
| `--front-matter`, `--dossiers` | modes of `gotchas.py` and `gen_map.py`, §8 F4's (a) | none |
| `unterminated`, `orphan`, `mismatched`, `nested`, `crossed` | verdict words | none |
| the plants of S7 | fixture cases | none |

### Migration

None. No note or `gov:end` exists at base; existing decision rows and classes gain edges as
TOOL-dLinkedLibrary-22 writes their segments and fields, and dossiers' claims become edges by reading,
with no file changed.

### Rollout

Live at landing. The adapters feed the index on its next build; the span arm runs under the
`annotations` leg once TOOL-dLinkedLibrary-7 lands it in the same build run.

### Files touched (estimate)

- `tools/playbook/edge_grammar.py`: S1 to S3's four adapters in the site table
- `tools/playbook/gov_tag.py`: the four `edges-*` plants of S7
- `tools/memory-tree/annotations.py`: S4 and its `spans` verb, S5, S6, the `span-*` plants
- `tools/memory-tree/gotchas.py`, `tools/codebase-map/gen_map.py`: §8 F4's two verbs

### Alternatives rejected

- **A pairing parser of its own for `gov:note` and `gov:end`.** The region factory already refuses a
  second open, a second close and a close before its open; S5 adds only what the factory cannot know,
  the tag match and whether a definition derives the span.
- **`gov:end` everywhere.** The research's wrap-everything candidate lost: 114 marker lines around 212
  lines of code for `roles`, 32 of whose 57 spans are single-line uses the map derives.
- **The dossier's `decisions` list as `decides` edges.** It declares the inverse; the rows declare
  `decides` and the inverse is derived, which is what closes gap-mem-32's one-way join.

## 5. Production-readiness checklist

- security — no new write path: the adapters read tracked files and emit records into the index the
  parent's writer owns.
- perf / scale — the annotation adapter reads `scan_annotations`' rows, already narrowed by one
  `git grep -l`; the span rule reads one file's `code_row` rows at a time.
- error / empty / loading states — a class with no `from:` and a row with no `decides=` each yield
  nothing, never a guessed edge; a ctags definition with no `end` spans its own line, as the record
  stores it.
- observability — every span refusal prints its verdict word, path and line; `span-share` prints its
  counts and verdict.
- risks — a note just above a decorator or a blank-separated definition; S4 reads the next non-blank
  line, and the `span-definition` plant includes a decorated definition.
- testing — S7's plants, red and green.
- migration — none.
- user docs — `help/annotations.md` (TOOL-dLinkedLibrary-4) gains a section on spans and `gov:end`
  with its five refusals.

## 6. Acceptance criteria

- **AC1** — When `python gov_tag.py --fixture --plant edges-annotation` runs, the index holds one
  `part-of` edge from the planted note's span to `feature.alpha` with that span's `line` and `end_line`,
  and one `implements` edge from the definition under `gov:feature alpha` to `feature.alpha`.
  Red when: a note's tag yields no edge, or the edge carries the head line alone as its span.
- **AC2** — When `python gov_tag.py --fixture --plant edges-class-from` runs, a class record whose
  front matter reads `from: <review>#F3` yields one `caused-by` edge to that section, and a class with
  no `from:` yields none; under `--plant edges-dossier`, each claimed key and each globbed path of the
  planted dossier yields one `part-of` edge to its feature, and its `decisions` list yields none.
  Red when: a front-matter field or a claim yields no edge, or a declared inverse appears.
- **AC3** — When `python gov_tag.py --fixture --plant edges-decision-row` runs over a planted log
  whose row carries `decides=feature.alpha,TOOL-tFix-1`, the index holds two `decides` edges from the
  row's id, and `gov_tag.py bundle feature.alpha` lists the row under its inbound edges.
  Red when: the row's segment yields no edge, or the feature's bundle omits the decision.
- **AC4** — When `python annotations.py --fixture --plant span-definition`, `--plant span-inside` and
  `--plant span-end` run `derive_note_span`, the three notes span the following decorated definition's
  `line` to `end_line`, the enclosing definition's remaining lines, and the lines up to `gov:end
  feature.alpha`.
  Red when: a derivable span is taken from `gov:end`, or a `gov:end` span stops short of its line.
- **AC5** — When `python annotations.py --fixture --plant span-unterminated` runs `check --only span`,
  and likewise `span-orphan`, `span-mismatched`, `span-nested` and `span-crossed`, each exits 1 naming
  its verdict word with the planted line; the `span-end` plant exits 0.
  Red when: any of the five planted files passes, or a well-formed pair is refused.
- **AC6** — When `python annotations.py span-share --feature roles --pattern "<the research's pattern>"`
  runs over the tree at the pass, it prints the span count, the count inside a derivable definition and
  its share with a verdict, and exits 0 under 80%; under `--plant span-share-loses`, a fixture whose
  every span sits in a definition, it prints `hybrid loses` and exits 1.
  Red when: a share of 80% or more prints `hybrid holds`, or the measure counts spans with no extent.
  figure: DERIVED at the pass; 18 of 57 (32%) at the research's base by a brace heuristic, the figure
  this re-measure replaces.
- **AC7** — When `git grep -n -E "(import|from) (gotchas|row_grammar|annotations|map_lib)\b" --
  tools/playbook/edge_grammar.py` runs at the pass tip, it prints nothing, and in the `span-definition`
  plant's scratch repository `python annotations.py spans --json` prints the note's row with the
  decorated definition's `line` and `end_line`.
  Red when: an adapter imports another kit's module, or the verb's span differs from S4's.

## 7. Gates

`playbook render selftest` · `govkit acceptance matrix` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `policy fixtures` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e`

The `annotations` leg that runs S5's arm and the `tags` leg that reads the adapters' edges are
TOOL-dLinkedLibrary-7's and PLAY-dOrderedCharter-19's, and neither exists at this spec's base.

New arm: tools/memory-tree/annotations.py · covers AC4 AC5 AC6 AC7 · the `span-*` plants, each failing case staged by deleting one verdict's branch from `check_note_spans` · none
New arm: tools/playbook/adopt-playbook.sh · covers AC1 AC2 AC3 · the playbook-render selftest runs `gov_tag.py --fixture` under the four `edges-*` plants, staged by an adapter dropped from the site table · none

## 8. Open questions

- **F1 — What is a span in the re-measure?** The research's `spans.py` is not in the tree and its
  record gives sizes, not the run rule. Options: (a) runs of matching lines, matches at most 3 lines
  apart joining one run; (b) contiguous matching lines only; (c) each matching line alone. (c) cannot
  produce the research's "2-8 lines 19, 9+ lines 6" sizes, and (b) splits a block whose matches sit a
  line apart, so both under-state the spans a `gov:end` would close. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, the most feature-rich survivor, the only one reproducing multi-line spans
  around single interleaved lines; the gap is printed with the verdict so a later re-run can vary it.
  widens: none · relaxes: none
- **F2 — Who adds the definition extents the span rule reads?** The brief named TOOL-dTotalRecall-13.
  FACT-QUESTION · probe: read TOOL-dTotalRecall-13 §2 and TOOL-dTotalRecall-8 §2 for `end_line`;
  observation: -13 S1 moves the lexer and extractors verbatim and names no extent, while -8 S2 adds
  `extract_ranges` with `line`, `end_line` and a body hash, stored by S7; liveness: a spec adding
  `end_line` would show it, and -8 does. RESOLVED (agent, 2026-10-26, delegated): TOOL-dTotalRecall-8
  S2 and S7, on TOOL-dTotalRecall-13's block; §3 and the return say so. widens: none · relaxes: none
- **F3 — What does a `hybrid loses` verdict do to the span rule?** Options: (a) the pass records a
  deviation and spans derive from definitions alone, `gov:end` building no half; (b) the pass parks
  the unit. The chain's fork rule parks nothing (the execution plan, lines 900-946), and the research
  names definitions alone as the survivor when the share is that high. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 1, the research's loss rule as v2's `[owed]` line states it. widens: none · relaxes: none
- **F4 — How does `edge_grammar.py` reach the two readers no verb prints, `gotchas.parse_front_matter`
  and `parse_dossier`?** A kit imports no sibling kit (TOOL-dGroundRules-1 §4), and
  `tools/playbook/kit.toml:16` requires `playbook` alone; `gotchas.py`'s modes (`:1332-1371`) and
  `gen_map.py`'s mode group (`:213`) print neither. Options: (a) this unit mints `gotchas.py
  --front-matter`, one JSON object per `memory/gotchas/*.md` record with its path and front-matter keys,
  and `gen_map.py --dossiers`, one per dossier with its path, `feature`, `decisions`, `claims` and
  `globs`, each run by subprocess, the shape TOOL-dBoundRoles-14 §8 F5 settled on rung 1 for the roles
  kit; (b) `requires_if` rows on `tools/playbook/kit.toml` for `memory-tree` and `codebase-map`, as
  `tools/memory-tree/kit.toml:8` declares its in-process reads, keeping the two imports; (c) a parser
  of each copied into `edge_grammar.py`. (b) makes the playbook kit the one in-process consumer of
  kits its siblings reach by subprocess, as br14 F5 found, and (c) is a second grammar of each. No
  other build owns either module's verbs; this build already edits both kits (TOOL-dLinkedLibrary-22,
  TOOL-dLinkedLibrary-2), so (a) needs no ask. Recommendation (a). RESOLVED (owner, 2026-11-05): (a)
  this unit mints the two subprocess verbs; no ask.
- **F5 — How does `annotations.py`, in the memory-tree kit, read `code_row` for S4 and S6?** Rev-4
  read the rows as a stored table. They are the derived attribute of the `CodeRecord` that the
  playbook-render kit's `tools/playbook/code_record.py#derive_code_record` returns (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 24). Options: (a) in process, the
  module found by the inline `resolve_kit_dir` block under `tools/memory-tree/kit.toml`'s existing
  `requires_if` row for `playbook-render`, its `why` gaining this read, the shape
  `tools/memory-tree/record_find.py#load_tag_index` already takes for `tag_index.py`; (b) a
  subprocess read of `code_record.py --dump`, whose `d` lines carry each definition's depth, name,
  `line-end_line` range and hash, parsed by a second reader of the record text; (c) the span rule
  moved into the playbook-render kit beside the record. Recommendation: (a): one reader of the record,
  a declared edge that already exists, and the read TOOL-dLinkedLibrary-14 §8 F3 and
  TOOL-dLinkedLibrary-15 §8 F4 settle for their own modules decided with it. Under (a) or (b), no kit
  found makes `spans` exit 2 naming it. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 17, the night pass point 4, the
  relational-syntax research, memory-plan `[edges]` and `[migration]`, PLAY-dOrderedCharter-24 S1 to
  S4, -28 S1 and S5, TOOL-dTotalRecall-8 S2 and S7, and scout B's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-41, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · §2 preconditions, S1 to S4 · §3 non-goals · §4 Inventory and Files touched ·
  §6 AC7 · §7 New arm · §8 F4 added, open for the owner · §10 · re-grounded on TOOL-dGroundRules-1 §4,
  by the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 52: the
  four adapters read memory-tree's and codebase-map's readers as JSON rows from subprocess verbs,
  `annotations.py spans` and `row_grammar.py --decisions` among them, the two verbs no kit prints yet
  being F4's, and AC7 reds an import.
- rev-4 · 2026-11-05 · §2 preconditions · §4 Files touched · §8 F4 · the owner resolved F4 to (a), by `2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks`: this unit mints `gotchas.py --front-matter` and `gen_map.py --dossiers`, read by subprocess; no ask is filed.
- rev-5 · 2026-12-03 · §2 preconditions, S4 · §5 error states · §7 · §8 F5 added, open · the leg line gains `policy fixtures`, `codebase-map kit selftest`, `codebase-map gate coverage` and `codebase-map adopter e2e`, whose guards `tools/playbook/edge_grammar.py` and `tools/codebase-map/gen_map.py` trip; `code_row` is restated as the record's seven-cell derived tuple with no `blob` or `text` and an `end_line` on every row, the dead no-extent branch removed, and how `annotations.py spans` reads it across the kit boundary is the open fork F5, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 24.

## 10. Reuse audit

The seams extended are PLAY-dOrderedCharter-28 S5's site-adapter table in `edge_grammar.py`, which gains
four adapters beside its code, commit and header sites; `parse_dossier` (`tools/codebase-map/map_lib.py:1022`),
TOOL-dLinkedLibrary-22's `derive_decision_rows` over `derive_row_re` (`tools/memory-tree/row_grammar.py:204`)
and `gotchas.parse_front_matter` (`tools/memory-tree/gotchas.py:233`), each the one reader of its site,
reached by a subprocess verb as TOOL-dBoundRoles-14 S2 reaches the roles kit;
TOOL-dLinkedLibrary-18's `iter_family` for the pairing and `read_region` for each pair's body; and TOOL-dTotalRecall-8's `code_row` for extents.
`python tools/codebase-map/reuse_lookup.py "pair open and close markers in source comments into spans"`
ranked `pair` (`merge-rows.test.sh`), `opened`, `check_pair` (`tools/runlog/prose.py`) and
`marker_pair` (`tools/govkit/govkit.py`); none pairs tagged markers with a tag check, so the pairing
reuses TOOL-dLinkedLibrary-18's family walk rather than any of them. Scout B's row named TOOL-dTotalRecall-13 for extents, which §8 F2's probe
corrects to TOOL-dTotalRecall-8. The recall query returned the brief's row, scout B's row and the shape
audit's finding that nothing defines the four refusals.

Recall terms used: `python tools/memory-recall/query.py "how does a gov:note block's span end and which edges do annotations emit" --terms "gov:end span rule definition extent typed edges part-of decides adapters crossed nested orphan span share"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d0fd5776490d class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d0fd5776490d class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-17-1-prompt-writer.md]
