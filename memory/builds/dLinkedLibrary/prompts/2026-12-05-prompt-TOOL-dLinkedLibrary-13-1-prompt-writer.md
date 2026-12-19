**Serves:** log TOOL-dLinkedLibrary-13
**Caused-by:** TOOL-dLinkedLibrary-13

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-13

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-13 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-1-prompt-writer.md role-sha=05124eca6a8e task-sha=0862ffc0f526 -->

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
- unit: TOOL-dLinkedLibrary-65 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-13`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:530bbdb053a1 class=claimed -->

How should the spec-writer revise TOOL-dLinkedLibrary-13 to rev-5 so it builds as written at HEAD, folding J1 to J3 of its revision brief?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:6d1d177a11bf class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-65 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-13`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-13.md` (rev-4, base
`5fede642`) so it can be built as written at HEAD. Since its base this run has closed units 25, 18, 12, 43,
45, 22, 48, 55, 24, 62 and 65, several of which edited `tools/memory-tree/gen_build_index.py`,
`tools/memory-tree/tree_lib.py` and `tools/memory-tree/record-kinds.toml`, the seams this spec extends. Fold
each item below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
- **J1 — no kit version bump.** S9 and the Files touched line for
  `tools/memory-tree/check-memory-hygiene.sh` move `KIT_MEMORY_TREE_VERSION`. The lander mints versions
  (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65): drop that clause and that Files touched line,
  touch no `KIT_*_VERSION` constant and no `gov:kit` marker, and re-join §7's leg line to the Files touched
  that remain.
- **J2 — the seams at HEAD.** Re-read S1, S3, S4, S8, §4 and §10 against HEAD: `BIND_RE`,
  `BIND_HEAD_LINES`, `unfenced`, `read_bindings`, `RECORD_KIND_TOKENS` and `record_paths` in
  `tools/memory-tree/tree_lib.py`; `cmd_check`, `plan()` and the `--selftest` arms in
  `tools/memory-tree/gen_build_index.py`; and the rows and columns of `tools/memory-tree/record-kinds.toml`
  with `tools/memory-tree/record_kinds.py#add_record_kind`. Say whether S2's row and F4's answer still hold
  against the registry as it stands, and whether S4's verdict heading still fits how `cmd_check` prints at
  HEAD.
- **J3 — the backfill population at HEAD.** Re-measure the population S6's predicate selects at HEAD with a
  read-only probe, and state whether S5's insertion rule and its `not backfilled` reason still cover every
  selected record. Keep F3's answer unless the measurement moves it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line` or `(:NNN)`: re-cite every one in §2,
  §4 and §10. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. List each
  folded item in the §9 rev-5 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
- The spec is at rev-5, with a §9 line naming J1 to J3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-13` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md@c109be99886a class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-6 included: the research view is its own unit.
- Re-opening a resolved fork beyond what J1 to J3 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-13.md@b02aa165c313 class=claimed -->

````
# TOOL-dLinkedLibrary-13 — the research-return kind: its declared line, its check, and the dated backfill over the existing returns

**Status:** DEFERRED · rev-4 · 2026-11-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 6 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0250@9ea3dfcf whole
**Carries:** node:record-kind.research-return

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-build-TOOL-dLinkedLibrary-13-deviation-131.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-13-deviation-131.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-13-deviation-132.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-13-deviation-132.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-22 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A research return is found across builds only through recall or by its file name, and the
`**Serves:** research` binding also covers design records, scout returns, briefs and instruments
records (gap-mem-15). The library round's fold made the discriminator a declared field,
`kind: research-return`, and owed a dated backfill of the existing returns, 72 at `1b759b620` by
`research_count.py` (layer-library `[research-view]`, :244-256). This unit lands that line, its one
reader, the kind's row and check, and the backfill, so the research view (TOOL-dLinkedLibrary-6)
selects returns by what they declare rather than by what they are named.

## 2. Scope (IN)

- **S1** — The line and its one reader. `KIND_LINE_RE` and `read_declared_kind(text)` in
  `tools/memory-tree/tree_lib.py`, beside `BIND_RE` (:410): a line holding exactly `kind: <name>` at
  column 0, `<name>` matching `[a-z][a-z0-9-]*`, read within the first `BIND_HEAD_LINES` (:401)
  unfenced lines through `unfenced` (:390). It returns `(name, None)`, `(None, None)` when no line is
  present, and `(None, "<why>")` when two kind lines are present. Observed by AC1.
- **S2** — The kind's row. `research-return` appended to `tools/memory-tree/record-kinds.toml`
  with tag `record.research-return`, writer `hand`, check `memory hygiene` and purpose "a research
  record's final return, selected by its declared kind line for the research view", the purpose
  TOOL-dTotalRecall-16 S2 requires, with every column TOOL-dTotalRecall-18 S1 requires, as
  TOOL-dTotalRecall-25 S1 spells its row: layer `layer.memory`, home `memory/builds/*/*/*.md`, id-rule
  `""`, schema `{ form = "header" }` (a grammar its owner grades, TOOL-dTotalRecall-1 §4 "Data model"),
  lifecycle `append-only`, and `readers = []` with `readers-none = "no work-order read key hands a
  return; TOOL-dLinkedLibrary-6's view selects them through S3"`. As built, the factory's one verb
  `tools/memory-tree/record_kinds.py#add_record_kind` writes the forms of `NEW_FORMS` alone (`fields`,
  `fence`, `generated`): it refuses `--form header`, and with no `--form` it demands `--field`, so
  `new` cannot write this row; how it lands is §8 F4, open. The home overlaps the `log` and `research`
  rows' homes; `tools/memory-tree/record_kinds.py#derive_record_kind` picks a record's row by its Serves
  kind, so a record bound `research` is graded by the `research` row and S3's selector, not the home,
  is the kind's reader. Its node is `record-kind.research-return`. `writer` stays `hand`, which
  TOOL-dTotalRecall-2 S9 keeps on a row whose form is not `fields`, until the flow's `plan.research`
  and `design.research` items write the line. Observed by AC7.
- **S3** — The selector, `read_research_returns(root, tracked, conf)` in the new module
  `tools/memory-tree/research_returns.py`: every tracked record that `read_bindings` (`tools/memory-tree/tree_lib.py@30a7280e:471`)
  reads as `bound` with kind `research` and whose `read_declared_kind` is `research-return`, as
  `{path, build, date, question}`. `date` is the date the file name opens with, `question` the text
  of the record's first `# ` heading with its markers stripped, else the file stem; rows sorted by
  build, then date, then path. It is the one selector TOOL-dLinkedLibrary-6's view calls. Observed by
  AC2.
- **S4** — The kind's check, `check_research_returns(root, tracked, conf)`, run as `python
  research_returns.py --check` and called once from `cmd_check` in
  `tools/memory-tree/gen_build_index.py` (:2865) after `plan()` returns, its findings printed under
  their own heading `build-index VERDICT — research-return` and the verb exiting 1, so hygiene check 9
  carries it under the `memory hygiene` leg. Its arms, each one finding naming the path:
  - (a) a declared kind on a record `read_bindings` does not read as bound `research`;
  - (b) `research-return` declared on a record whose name ends `-instruments.md`;
  - (c) a declared kind naming no `name` of a `[[record-kind]]` row of `record-kinds.toml`;
  - (d) the dated arm, live only when `RESEARCH_RETURN_CUTOFF` is set (S7): a research-named record,
    one S6's predicate names before its instruments cut, dated on or after the cutoff and declaring no
    kind; and a record S6's predicate selects, dated before the cutoff and declaring no kind, as `not
    backfilled`.
  Observed by AC3, AC4, AC5 and AC10.
- **S5** — The dated backfill. `python research_returns.py --backfill` inserts a blank line and the
  line `kind: research-return` directly after the `**Serves:**` line of every tracked record S6's
  predicate selects that declares no kind, prints each path it wrote and then `backfilled <n>`, and
  writes nothing on a second run. A record whose Serves line sits within two lines of the last head
  line is listed under `not backfilled` with that reason and left as it is. This unit's pass runs it
  once and writes its date as `RESEARCH_RETURN_CUTOFF` in `.memory-tree.conf` in the same commit.
  Observed by AC6 and AC9.
- **S6** — The predicate and its population probe. `scan_predicate_population(paths, texts)` is the debt
  comparison's `research_count.py` predicate ported, never imported: a tracked `memory/builds/**/*.md`
  whose first `**Serves:**` line binds `research` and whose file name holds `research` in any case,
  less those ending `-instruments.md`. `python research_returns.py --population <rev>` prints
  `research returns at <rev>: <n> files in <b> builds`, reading the tree at `<rev>` through `git
  ls-tree` and `git show`; with `--missing` it then prints each path of that population that is
  tracked at HEAD and declares no kind, and `missing <m>`. Observed by AC8 and AC9.
- **S7** — The cutoff key `RESEARCH_RETURN_CUTOFF`, declared in `.memory-tree.conf` with S5's date and
  blank in `tools/memory-tree/.memory-tree.conf.example`; blank turns arm (d) off and the check prints
  `research-return: dated arm off — RESEARCH_RETURN_CUTOFF is blank`. Observed by AC5.
- **S8** — The fixture, `python research_returns.py --fixture [--plant <case>]`: a throwaway
  repository under the system temp directory with a two-row registry, a conf arming the cutoff and
  four records, its cases `kind-line`, `select`, `design-unmarked`, `instruments-unmarked`,
  `not-backfilled`, `marker-on-journal`, `instruments-marked`, `kind-unregistered`, `cutoff-blank`,
  `backfill` and `host`; no plant is green. `gen_build_index.py --selftest` runs every case.
  Observed by AC1 to AC6 and AC10.
- **S9** — The docs: `tools/memory-tree/HYGIENE.template.md`'s "Record bindings" section names the
  kind line, its position and its check, re-rendered into `memory/HYGIENE.md` by `adopt-memory-tree.sh
  --render`; `tools/memory-tree/README.md` names the module and its verbs; `KIT_MEMORY_TREE_VERSION`
  in `tools/memory-tree/check-memory-hygiene.sh` moves. NOT OBSERVED by a criterion: prose, graded by
  the `kit/dogfood doc parity` and `memory hygiene` legs at the close.

## 3. Non-goals (OUT)

- The research view, its rendering, its file and its byte compare: TOOL-dLinkedLibrary-6.
- The writers of new returns: the flow's `plan.research` and `design.research` items. Until they
  write the line, a new return's author writes it by hand and arm (d) holds them to it. A return
  TOOL-dTotalRecall-2's record door writes takes the line by hand after it too: the door renders only
  the `**Serves:**` line and one `- **<Key>:** ` line per field (its S3), and writes no `header` row's
  grammar.
- Grading under `--staged`: the arm runs in the full `--check`; a return committed without its line
  is red at the bar, not at the pre-commit hook.
- Rewriting a Serves line, renaming a research-named design record, or minting a Serves kind token.
- Counting citations across builds, which the gap's figure carried: the view lists, it does not rank.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-6` — `research-return`, the kind whose records `read_research_returns` selects for the research view
- **consumes-from** external — TOOL-dTotalRecall-1 S9's factory `record_kinds.py new` and its registry `record-kinds.toml`, whose row names arm (c) reads, with the purpose and columns of TOOL-dTotalRecall-16 S2 and -18 S1; landed, its `new` writing no `header` row (§8 F4)
- **hands-off** external — the flow items `plan.research` and `design.research`, which write `kind: research-return` on every return they produce

## 4. Design

### Evidence

- Records carry no front matter: of the 138 research-named records bound `research` at `82a392696`,
  137 open with an H1 and carry the Serves line on line 3, one carries it on line 1, and none carries a
  kind line (measured at writing with a probe over `git ls-files`; PINNED).
- `read_bindings` (`tools/memory-tree/tree_lib.py@30a7280e:471`) scans the first `BIND_HEAD_LINES` = 12 unfenced lines for the
  Serves line and classifies its kind against `RECORD_KIND_TOKENS` (:406), where `research` is one
  token for every research-bound record.
- TOOL-dTotalRecall-42 S5 grades a record's `fields` against the row its Serves kind names, so a
  `research-return` row of form `fields` would grade nothing: the kind's grammar is this unit's.

### The line

```markdown
# Reuse scout A — dLinkedLibrary

**Serves:** research TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2

kind: research-return

The scout's final return, …
```

The line stands in its own paragraph, so a rendered record shows it as one sentence. A design record
or an instruments record named research and written after the cutoff declares its own kind, a
registered name such as `design-record` (TOOL-dTotalRecall-1) or `instrument` (TOOL-dTotalRecall-18),
on the same line.

### The population

| Revision | Research returns by the predicate | Builds |
|---|---|---|
| `1b759b620` | 72 | 10 |
| `82a392696` | 127 | 13 |

Both figures are PINNED from the predicate run at writing (`research_count.py` at `1b759b620` in the
instruments record; the same predicate over `82a392696`, where the instrument's own run printed
`127 files in 13 builds`). The backfill's figure is DERIVED at its pass by `--population HEAD`; the
clause's 72 is a floor, kept by AC9.

### The check's arms

| Arm | Population | Red |
|---|---|---|
| (a) | every record `record_paths` admits that declares a kind | not bound `research` |
| (b) | records declaring `research-return` | name ends `-instruments.md` |
| (c) | records declaring a kind | the name is no registry row |
| (d) on or after the cutoff | research-named records bound `research`, instruments included | no kind line |
| (d) before the cutoff | S6's predicate | no kind line: `not backfilled` |

Arms (a) to (c) find their population with one `git grep -l -E '^kind: '` over the record folders
`record_paths` (`tools/memory-tree/tree_lib.py@30a7280e:421`) admits, each hit then read through `read_declared_kind`, so a spec,
a fenced line or a line past the head is never a finding: four specs carry a `kind: ` line at
`82a392696`, every one outside a record folder. A dated arm keeps adopters with no returns untouched
while `RESEARCH_RETURN_CUTOFF` is blank.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `KIND_LINE_RE`, `read_declared_kind` | constant and function, `tree_lib.py` | `py.function`, asked at the pass |
| `research_returns.py` | module | none |
| `read_research_returns`, `check_research_returns`, `scan_predicate_population` | functions, `research_returns.py` | `py.function`, asked at the pass |
| `--check`, `--backfill`, `--population`, `--missing`, `--fixture` | flags of `research_returns.py` | none |
| `RESEARCH_RETURN_CUTOFF` | conf key | none declared |
| `research-return` | registry row, node `record-kind.research-return` | none |

### Migration

The backfill is the migration: one pass, its paths those `--backfill` prints, each record's bytes
changed by two inserted lines and nothing else. They sit in the record folders of the builds holding
returns, which the unit records with `--dispatch --writes` before its pass.

### Rollout

Live at landing: gov declares the cutoff; an adopter's example conf ships it blank.

### Files touched (estimate)

- `tools/memory-tree/tree_lib.py`: S1
- `tools/memory-tree/research_returns.py`: new, S3 to S6 and S8
- `tools/memory-tree/gen_build_index.py`: S4's call in `cmd_check`, S8's selftest arm
- `tools/memory-tree/record-kinds.toml`: S2's row, landed as §8 F4 picks
- `.memory-tree.conf`: `RESEARCH_RETURN_CUTOFF`
- `tools/memory-tree/.memory-tree.conf.example`: the blank key
- `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S9
- `tools/memory-tree/README.md`: S9
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`
- `memory/builds/*/build/*research*.md` and `memory/builds/dRedressedBar/prompts/2026-10-15-prompt-TOOL-dRedressedBar-1-3-research-check23.md`: the backfilled records, the exact list `--backfill` prints

### Alternatives rejected

- **A bold field line, `**Kind:** research-return`.** §8 F1.
- **A new Serves token.** Every reader of `RECORD_KIND_TOKENS` would see 127 records change kind, and
  the records region, check 21 and the spec-audit join compare that token.
- **Selection by file name.** It took five instruments records in at `3c34b82dc`, the debt round's
  finding, and cannot fire the layer's planted reds.

## 5. Production-readiness checklist

- security — no new surface: the verbs read tracked files and the backfill writes only lines it
  composes into tracked records.
- perf / scale — arm (d) reads the research-named records, 138 at `82a392696`; arms (a) to (c) one
  `git grep`; `--population` reads one revision's research-named files.
- error / empty / loading states — a blank cutoff prints its off line; an unreadable registry is a
  refusal naming the file, never a green.
- observability — each finding names its path and arm; the backfill prints every path it wrote.
- risks — the backfill edits other builds' records, frozen once landed; the edit is two lines in each,
  inside the head the binding reader already owns.
- testing — S8's fixture cases, run by `gen_build_index.py --selftest`.
- migration — the backfill, S5.
- user docs — `HYGIENE.md` "Record bindings" and the memory-tree README; no `help/` page covers
  record kinds (`help/README.md`).

## 6. Acceptance criteria

- **AC1** — When `python research_returns.py --fixture --plant kind-line` runs, `read_declared_kind`
  returns `research-return` for a record whose line sits on line 5, nothing for one whose line sits
  inside a code fence or past `BIND_HEAD_LINES`, and a reason naming both lines for a record holding
  two.
  Red when: a fenced or late line is read, or two lines yield a kind.
- **AC2** — When `python research_returns.py --fixture --plant select` runs over a return declaring
  `kind: research-return`, a research-named design record bound `research` with no kind line and a
  journal record, `read_research_returns` returns the return alone, with its build, date and H1 text.
  Red when: the design record is selected, the selection reading the binding or the name.
- **AC3** — When `python research_returns.py --fixture --plant design-unmarked` and then `--plant
  instruments-unmarked` run, each planting a research-named record bound `research`, dated after the
  fixture's cutoff and carrying no kind line, `--check` exits 1 naming the planted path under arm
  (d); with no plant it exits 0.
  Red when: either planted record passes the check.
  fixture: the fixture conf arms `RESEARCH_RETURN_CUTOFF`.
- **AC4** — When the plants `marker-on-journal`, `instruments-marked` and `kind-unregistered` run, the
  check exits 1 naming arms (a), (b) and (c) in turn, each with its path.
  Red when: a kind line on a journal record, `research-return` on an instruments record or an
  unregistered kind name passes.
- **AC5** — When the plant `not-backfilled` puts a return dated before the cutoff with no kind line,
  `--check` exits 1 naming it `not backfilled`; under `cutoff-blank` the same tree prints
  `dated arm off` and exits 0.
  Red when: a pre-cutoff return escapes the backfill arm, or a blank key grades arm (d).
- **AC6** — When the plant `backfill` runs `--backfill` twice over three unmarked returns and one
  instruments record, the first run prints three paths and `backfilled 3`, `git diff --numstat` shows
  two added lines and none removed per file, the instruments record is unchanged, and the second run
  prints `backfilled 0`.
  Red when: a second run writes, a line is removed, or the instruments record is marked.
- **AC7** — When `python record_kinds.py --check` runs at this unit's tip, it passes with the
  `research-return` row present, carrying S2's purpose and six columns, and `python
  research_returns.py --check` exits 0 over the tree.
  Red when: the row is missing or lacks a column TOOL-dTotalRecall-16 or -18 requires, or the tree
  carries a finding.
  fixture: the registry is TOOL-dTotalRecall-1's, absent at base until it lands.
- **AC8** — When `python research_returns.py --population 1b759b620` runs, it prints `research returns
  at 1b759b620: 72 files in 10 builds`.
  Red when: the ported predicate prints another count than the instrument's.
  figure: PINNED by the clause, from `research_count.py`'s run in the debt comparison's instruments.
- **AC9** — When `python research_returns.py --population 1b759b620 --missing` runs at this unit's
  tip, it prints `missing 0`, and `git grep -c "^kind: research-return$" -- memory/builds/` totals at
  least 72.
  Red when: a return of the clause's dated population, still tracked, carries no line.
  figure: DERIVED at observation.
- **AC10** — When `python research_returns.py --fixture --plant host` runs `gen_build_index.py --check`
  in the fixture tree with the `marker-on-journal` plant applied, it prints `build-index VERDICT —
  research-return` and exits 1, and without the plant prints no such heading.
  Red when: `cmd_check` does not call the kind's check, or its finding leaves the exit at 0.

## 7. Gates

`memory hygiene` · `build-index selftest` · `tier2-review self-test` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `codebase-map gate coverage` · `branch-guard self-test` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC10 · the `--selftest` arm running `research_returns.py --fixture` per case, its failing case the `design-unmarked` plant passing the check · none

## 8. Open questions

- **F1 — What exact line declares the kind?** Options: (a) a bare `kind: research-return` line in its
  own paragraph after the Serves line; (b) a bold field line `**Kind:** research-return`; (c) front
  matter above the Serves line. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: the clause
  spells the line's bytes, `kind: research-return`, and I4 leaves its position to this unit; (b) is a
  second spelling of the clause's token, a departure, and its one gain, TOOL-dTotalRecall-1 S4's field
  grading, does not reach this kind because TOOL-dTotalRecall-42 S5 grades by the Serves kind; (c)
  moves the Serves line in 138 files every head reader reads. widens: none · relaxes: none
- **F2 — Whom does the check hold to the line after the cutoff?** Options: (a) research-named records
  bound `research`, instruments included; (b) every record bound `research`, 959 at `82a392696`; (c)
  nobody, the selector alone. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most
  feature-rich survivor: (c) cannot fire the layer's planted design and instruments reds, the
  `research-kind-selector` finding of the debt comparison, and (b) obliges every scout, brief and
  handoff writer to declare a kind, a write surface no clause names (veto 3).
  widens: none · relaxes: none
- **F3 — May the backfill edit records in other builds' folders?** Options: (a) yes, the returns where
  they are, recorded with `--dispatch --writes`; (b) a sidecar list of returns under this build.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: the clause names "the dated backfill of
  `kind: research-return` over the existing returns", and a sidecar is a second place for a fact the
  record declares, which `[one-fact]` refuses; TOOL-dTotalRecall-47 S1 backfills `**Caused-by:**` the
  same way. widens: none · relaxes: none
- **F4 — How does the `research-return` row land, now that the factory refuses a `header` row?** S2
  assumed `record_kinds.py new` would write the row and TOOL-dTotalRecall-18's verb its other columns.
  As built, `tools/memory-tree/record_kinds.py#add_record_kind` is the one verb and refuses every
  `--form` outside `NEW_FORMS`. Options: (a) the row is appended by hand to
  `tools/memory-tree/record-kinds.toml` in the registry's column order, form `header`, and
  `python record_kinds.py --write` re-renders the view from it; (b) `NEW_FORMS` gains `header` as a
  scope item of this unit, with `tools/memory-tree/record_kinds.py` under Files touched and a plant for
  its arm. Recommendation: (a), the answer TOOL-dLinkedLibrary-1 §8 F5 and TOOL-dLinkedLibrary-8 §8 F6
  recommend for their `rows` rows: every `header` row at HEAD (`spec`, `build-readme`, `run-record`,
  `dossier`, `claim`) was written by hand, and (b) builds a factory arm for one row (`[yagni]`). Under
  either option AC7's observation is unchanged. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 13, layer-library `[research-view]`, the
  debt comparison's `[probes-library]`, TOOL-dTotalRecall-1 S9 and -42 S5, and scout A's row 13.
- rev-2 · 2026-10-28 · §2 S2 · §3 non-goals, Edges · §6 AC7 · re-grounded on the parents at `1a61f21a2` per the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md`, rows 39 and 40: the `research-return` call spells its purpose and every column, and the record door is no longer named a writer of the `kind:` line.
- rev-3 · 2026-11-05 · §2 S2 · the cite of TOOL-dTotalRecall-1's verb taking no flag for the other columns names its section, `TOOL-dTotalRecall-1 S9`, not `:101-102`, which that spec's rev-5 moved onto its S8; cross-check row 17, no design change, by the brief prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md
- rev-4 · 2026-12-03 · §2 S2 · §4 Files touched · §7 · §8 F4 added, open · §10 · the leg line gains the five legs whose guards `tools/memory-tree/tree_lib.py` and `tools/memory-tree/check-memory-hygiene.sh` trip; S2 states the factory as built, which refuses a `header` row, and the row's home overlapping the `log` and `research` homes with the row picked by Serves kind; how the row lands is the open fork F4, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 17.

## 10. Reuse audit

The seams extended are `tree_lib.py`'s head reader, `BIND_RE` (:410), `BIND_HEAD_LINES` (:401),
`unfenced` (:390) and `read_bindings` (:471), which S1 and S3 call rather than re-reading the head;
`gen_build_index.py`'s `cmd_check` (:2865), whose verdict printing the check joins; the registry
`record-kinds.toml`, whose row lands as §8 F4 picks; and the predicate of `research_count.py`, ported because an instrument is a
build record and never imported. `python tools/codebase-map/reuse_lookup.py "mark existing research
return records with a declared kind field line and backfill them"` ranked name stems (`records` in
`gotchas.py`, `field`, `check_line`, `declares`); none reads or writes a record's kind line, so no
existing seam fits the line itself and S1 adds it beside the binding reader. TOOL-dTotalRecall-47 S1's
`record_causes.py --backfill` is the pattern S5 follows, unbuilt at base. Scout A's row cited
`BIND_HEAD_LINES` at :401 and the predicate at the instruments record's :1644-1700, both verified; its
count of 72 is the clause's dated figure, and the predicate counts 127 at `82a392696`.

Recall terms used: `python tools/memory-recall/query.py "how are research returns told apart from design records bound as research" --terms "research-return kind research_count predicate backfill Serves research instruments records design record BIND_HEAD_LINES view"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@7e094f10d69b class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@7e094f10d69b class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-65 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-1-prompt-writer.md]
