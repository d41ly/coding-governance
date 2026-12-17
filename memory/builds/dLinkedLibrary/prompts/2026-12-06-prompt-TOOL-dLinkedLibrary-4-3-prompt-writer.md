**Serves:** log TOOL-dLinkedLibrary-4
**Caused-by:** TOOL-dLinkedLibrary-4

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-4

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-4 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-3-prompt-writer.md role-sha=05124eca6a8e task-sha=89f92dfdbab8 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b57424f4c2f0 class=claimed -->

Revise unit 4 to rev-7 from its builder's divergence: add the five paths Files touched omits, re-spell AC15's two greps so each can print nothing, and say the extract_code behaviour section is new, that policy-setting plants commit, and that the bad-note-refs site goes under git; status stays INPROGRESS.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:62c86a6d621b class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md` (rev-6) to rev-7 so its build
pass can build it as written at `7bc5ecf4b`. Its builder (workflow run `wf_dd5956db-c4a`) returned a divergence before
its first edit, nothing written; each item below is one of its findings. The status stays `INPROGRESS`. Settle any fork
under the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18) as an section 8 item RESOLVED (agent) with its options line.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
- **D1 — Files touched omits five paths the change writes.** Re-verify each, and add it with the scope item that
  writes it:
  - `memory/map/generated/symbols.json`: S2, S4 and S9 add Python definitions the SYMBOL tier
    (`tools/codebase-map/map_extractors.py#SYMBOL_EXTRACTORS`) renders, and AC5's `gen_map.py --check` byte-compares
    it; listed as rendered by `gen_map.py --write`, never edited, as `annotations.json` is.
  - `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S5's `record_kinds.py new` re-renders
    the template's `gen:record-kinds` region (`tools/memory-tree/record_kinds.py#add_record_kind`), and
    `tools/memory-tree/kit-dogfood-parity.test.sh`'s `PAIRS` pairs the two.
  - `help/reference/policy.md`: S11's summaries move both keys off that page's unsummarised list, and the
    `help reference pages` leg compares the page with its render; name the command that re-renders it.
  - `tools/codebase-map/selftest.py`: section 7's fourth `New arm:` line names it, and it is not yet there.
- **D2 — AC15's first grep can never print nothing.** `(import|from) annotations\b` matches
  `from __future__ import annotations` in the three kits. Re-spell it so it matches only an import of the
  memory-tree module, for example `^\s*(import annotations|from annotations import)`, and confirm at `7bc5ecf4b` it
  prints nothing today.
- **D3 — AC15's second grep reads landed code out of scope.** `(import|from) tag_index\b` over `tools/memory-tree`
  already prints the call-time imports in `tools/memory-tree/build_records.py`, `record_causes.py`, `record_find.py`
  and `tree_lib.py`. Narrow it to the files this unit writes in that kit, or drop it, and say which in rev-7.
- **N1 — the `extract_code` behaviour section does not exist.** `tools/lib/resolve-python.test.sh` holds no behaviour
  section for `extract_code`; S4, Files touched and the third `New arm:` line say the comment-span cases open a new one.
- **N2 — fixture plants that set a policy value must commit.** The policy read goes through `policy.py get` at the
  landed revision and `tools/memory-tree/annotations.py#build_scratch_tree` only stages; S9 says a plant naming a
  value commits its scratch repository.
- **N3 — the `bad-note-refs` site sits outside any repository.** S10's subprocess read of `annotations.py index`
  needs `tools/playbook/edge_grammar.py`'s fixture to put that site under git; S10 says so.
- The spec is over its size warn ceiling: fold these without growing it, and trim restated text where a pointer
  serves. Name each hand-off change to units 7, 11, 17, 39, 44, 52 and 64 the items force, or none, in the rev-7 line.
- List the items and this brief in the section 9 rev-7 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name or as `§3 (OUT)`, and cite every
  `file#symbol` by its full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
- Unit 4 is at rev-7 with every item folded; its section 9 line names this brief; its status reads `INPROGRESS`.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-4` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-respec-brief.md@e7851da8812d class=claimed -->

```
- Code. The builder runs again after this.
- Any spec but unit 4.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md@6452ce2a9cf9 class=claimed -->

````
# TOOL-dLinkedLibrary-4 — the `gov:note` grammar, the generated annotation index, its resolve check and `gov:feature` anchors joined both ways with reuse entries

**Status:** INPROGRESS · rev-6 · 2026-12-06 · node d · Tier-2 · base 5fede642 · streams tooling · order 12 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0241@0e5185f1 whole
**Carries:** node:policy-key.annotations.grammar
**Carries:** node:policy-key.annotations.resolve-scope
**Carries:** node:record-kind.annotation-index

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-4-deviation-41.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-4-deviation-41.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-4-deviation-42.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-4-deviation-42.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-4-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-4-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-4-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-alignment-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Code annotations have no grammar, tags or index: 0 tag lines among 91,661 comment lines, cited ids
followed to their record within 3 calls 2.5% of the time, and nothing extracting the 6,540 id-bearing
comment lines (gap-mem-08; each figure PINNED at the layer-memory measurement cited below); a comment
can cite a record that never existed and no check sees it (gap-mem-17). This unit lands the
`gov:note` grammar and its one parser, a generated annotation index, a resolve check over notes alone
or every comment reference as `annotations.resolve-scope` says, and `gov:feature` anchors joined both
ways with the reuse entries, presence of a note governed by `annotations.grammar`. Before any of it
lands, drift-audit's shipped-evidence signal is re-checked so a note's `refs=` never reads as "this
unit shipped" (layer-memory `[annotations]`,
`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-memory.md:795-824`;
systems `[design-annotations]`, `2026-10-16-build-PLAY-dClosedLoop-1-systems.md:314-364`).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each landed at `e9788fb2b`: the lexer block
`tools/lib/extract_code.py`, holding `_LEX_PROFILES` and `_identifier_tokens`, and its three kit
copies `tools/lexicon/extract_code.py`, `tools/codebase-map/extract_code.py` and
`tools/playbook/extract_code.py` (TOOL-dTotalRecall-13 S1, S3, S6; -8 S2); the memory-tree kit's one
policy read `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8), which raises
LookupError where no policy kit resolves; the id grammar `tools/memory-tree/id_grammar.py#grammar_for`
(PLAY-dOrderedCharter-18 S1); the join factory `tools/memory-tree/coverage_join.py#compute_coverage`
and its `tools/memory-tree/coverage_join.py#resolve_compare_base` (PLAY-dOrderedCharter-19 S9);
`tools/playbook/tag_index.py#TAG_RE` and `tools/playbook/tag_index.py#TAG_MAX_BYTES`
(PLAY-dOrderedCharter-19 S1); the edge-target form and the code-site adapter
`tools/playbook/edge_grammar.py#read_note_refs` (PLAY-dOrderedCharter-24 S2, -28 S5); and the
record-kind factory `tools/memory-tree/record_kinds.py#add_record_kind` (TOOL-dTotalRecall-1 S9).

From this build, each CLOSED: `tools/memory-tree/annotations.py`, its `check [--only <arm>]` verb, its
`ARMS` table of `(root, conf) -> (exit, lines)` functions, `markers` alone
(`tools/memory-tree/annotations.py#check_marker_words`), and its `--selftest`, with the registry
`tools/memory-tree/marker-words.toml` holding `note` and `feature` rows at their HEAD readers
(TOOL-dLinkedLibrary-12, its F5 (a)); the reuse entries, read by
`tools/memory-tree/reuse_entries.py#read_reuse_entries` as `{path, kind, name, state, unit, reuse}`,
each a part `<feature>.reuse.toml` or `<feature>.<n>.reuse.toml` beside the dossier, every part of one
feature carrying `reuse.tag` `feature.<feature>` (TOOL-dLinkedLibrary-1, -38), a convention part
carrying `convention.<name>` (`tools/memory-tree/reuse_entries.py#render_reuse_part`), and a proposal
record `proposed` or `rejected`; and the feature node, a dossier's header read as `feature.<stem>` by
`tools/codebase-map/map_lib.py#read_feature_nodes` and folded with an anchor of one tag into one
namespace member by `tools/playbook/record_extract.py#extract_feature` through
`tools/playbook/record_extract.py#read_header_rows` (TOOL-dLinkedLibrary-19). The memory-tree kit
holds no lexer copy, so `annotations.py` reaches it by F7 (a).

- **S1** — The shipped-evidence signal re-checked first, in the unit's first commit. Signal 2,
  `tools/drift-audit/drift_report.py#signal_spec_status` (its record
  `non_terminal_specs_cited_by_product_source`), reads a hit only on a line that does not carry a
  `gov:note` head line: its `git grep -l -w -F` over the evidence globs becomes a `git grep -n -w -F`
  whose hits are kept per file when any hit line lacks `gov:note`, so a note's `refs=` is a pointer,
  never evidence that a unit shipped. The signal's `value` and `of` over the tree are read before and
  after the commit and must be equal, since no note exists at `e9788fb2b`. Observed by AC1 and AC2.
- **S2** — The grammar and its one parser, `parse_note_line(text)` in `tools/memory-tree/annotations.py`
  (I9), over the text of one comment line with its comment marker stripped:
  `gov:note <tag>[,<tag>…] — <definition> → <target> [refs=<ref>[,<ref>…]]`,
  `gov:feature feature.<name>` and `gov:end <tag>`. A tag fits `TAG_RE` within `TAG_MAX_BYTES`, carried
  inline, since a kit imports no sibling kit (TOOL-dGroundRules-1 section 4): the two constants move
  from `tools/playbook/tag_index.py` into a canonical block `tag_re` in `tools/lib/tag_re.py`,
  `tag_index.py` keeping them inline under a new `tag_re` `PARITY_ROWS` row of
  `tools/lib/resolve-python.test.sh` and `annotations.py` carrying a copy, as TOOL-dTotalRecall-8 S5
  moved `invocation_segments`. An anchor carries the full tag, `feature.<name>`, the one form
  `tools/playbook/record_extract.py#FEATURE_RE` reads (F8 (a)); `<name>` is a dossier's stem, whose
  header is the node `feature.<name>` (TOOL-dLinkedLibrary-19), and every reuse part of that feature,
  `<name>.reuse.toml` or `<name>.<n>.reuse.toml`, names it in `reuse.tag`; a bare segment is refused.
  The definition is at most 80 characters (systems `[design-annotations]`); `<target>` is a tag, a repo
  path or a backticked command; each `<ref>` is an id or a repo path, no space, comma or bracket inside
  it, the edge-target form itself graded by its own grammar's reader (S10). It returns a
  `Note(word, tags, definition, target, refs)` or a `NoteRefused(rule)` naming the broken rule; no
  other module parses these lines. Observed by AC3.
- **S3** — The scan, `scan_annotations(root, rev=None)`: the candidate files are one `git grep -l -I
  -E "gov:(note|feature|end)\b"` over tracked paths outside the memory root, kept where the lexer has a
  profile for the file's extension or, for an extensionless file, for its shebang; each file's comment
  lines come from `extract_comment_spans(src, ext)` (S4), and each comment line holding `gov:` is parsed
  by S2. A `gov:note` inside a string literal is not a row. Each row is
  `(path, line, word, tags, definition, target, refs, block_end, rule)`, `block_end` the last line of
  the contiguous comment block the line opens and `rule` the refusal of a line S2 refused, else none.
  Observed by AC4.
- **S4** — The lexer's comment half, added to the canonical block in `tools/lib/extract_code.py`, its
  three copies and, by F7 (a), a fourth, `tools/memory-tree/extract_code.py`, under their
  `extract_code` `PARITY_ROWS` row: `extract_comment_spans(src, ext)` yields `(line, text)` per comment
  line, strings excluded by the same single pass `tools/lib/extract_code.py#_identifier_tokens` uses; a
  Python docstring's lines yield as comment text; and `resolve_lex_profile(path, src)` picks the
  profile by extension, else by a first-line shebang naming `sh`, `bash`, `python` or `node`. Observed
  by AC4.
- **S5** — The generated annotation index, record kind `annotation-index` (I3):
  `tools/codebase-map/gen_map.py#_artifacts` gains `generated/annotations.json`, the rows of
  `scan_annotations` rendered by `render_annotation_index(rows)` in `annotations.py`, sorted by path and
  line, one JSON object per row, `[]` when the tree holds none; `gen_map.py --check` byte-compares it as
  it does `symbols.json`. `gen_map.py` takes the bytes from the stdout of `annotations.py index` (S9),
  run as a subprocess found by the inline `tools/codebase-map/map_extractors.py#resolve_kit_dir`, and
  never imports `annotations.py`; no kit found raises `tools/codebase-map/map_lib.py#MapError` naming
  memory-tree. The kind's row lands through `tools/memory-tree/record_kinds.py#add_record_kind`, which
  takes every column of a `generated` row by flag and exits 2 with nothing written when one is
  missing: `python record_kinds.py new annotation-index --tag record.annotation-index --form generated
  --writer generator:{prefix}/codebase-map/gen_map.py --check "codebase-map coverage + freshness" --home
  memory/map/generated/annotations.json --layer layer.memory --lifecycle generated --readers-none
  "<why>" --purpose "gov:note and gov:feature rows of tracked code, queried by tag and never loaded
  whole"`, the `<why>` naming TOOL-dLinkedLibrary-7's lookup. The writer is spelled through the prefix
  token, as the landed `code` row spells its own; the verb writes the id-rule `""` and the purpose's
  source `owner` (F6 (a)); the row homes the one path beside the `view` row's `memory/map/generated/*`
  (F5 (a)). Where the map is not installed there is no index file, and S6 to S8 read
  `scan_annotations` directly. Observed by AC5.
- **S6** — The grammar arm, `check_grammar(root, conf)`, under `annotations.grammar` read once per run
  by `read_policy_value("annotations.grammar", root)`: every row S2 refused is red with its path, line
  and rule; a note whose comment block holds a `MUST` or `NEVER` line carries `refs=`; a note's block
  holds no ISO calendar date (a four-digit year, a two-digit month and a two-digit day, dash-joined),
  since a date moves to the record `refs=` names. Under `voluntary`, the default, and
  `pushed-at-read`, only blocks that carry a note are graded; under `required`, every comment block a
  hunk touches since the base must open with a `gov:note` head line, the touched blocks given by
  `derive_touched_blocks(root, base)`, the base `--base <rev>` where given, else
  `resolve_compare_base(root)`, whose no-revision answer prints its why and exits 2. Observed by AC3
  and AC6.
- **S7** — The resolve arm, `check_resolve(root, conf)`, under `annotations.resolve-scope` read by
  `read_policy_value("annotations.resolve-scope", root)`. The defined set is `derive_defined_ids(root)`,
  the DEFINITIONS half of `tools/drift-audit/drift_report.py#build_source_cited_ids_with_no_record`
  (ids on an anchor line under the memory root plus each spec's own H1, with the slug set
  `tools/drift-audit/drift_report.py#_parse_slug` derives) moved into `annotations.py` over
  `grammar_for(root)`. The drift builder reads it from the stdout of `annotations.py defined-ids --json`
  (S9), found as `tools/drift-audit/drift_report.py#read_asks_projection` finds `gen_build_index.py`
  through `tools/drift-audit/drift_report.py#_resolve_index_generator`, its value and `of` unchanged,
  and no kit found leaving the signal unread with its note, as that reader does. Under `notes`, every
  `refs=` id must be defined and every `refs=` path tracked. Under `every-comment-ref`, the default, so
  must every id the id grammar finds in any comment line of the scanned files whose slug some record
  anchors, and every `memory/` path such a line cites. Each unresolved citation is red with its path
  and line. Observed by AC7 and AC8.
- **S8** — The anchor arm, `check_feature_anchors(root, conf)`, the entries read by
  `read_reuse_entries(root)` with each one's state, joined both ways through `compute_coverage`: every
  `gov:feature feature.<name>` row is named in the `anchors` of an entry, in any state, whose
  `reuse.tag` is `feature.<name>` (LR-6: proposed, accepted, or rejected and kept), several parts of
  one feature all answering one row; every `accepted` or `proposed` entry's `anchors` string opening
  `gov:feature ` is carried by a row of its tag; a second `gov:feature` row for one tag is red; and an
  anchor in a file S3 cannot profile is red. It holds whatever `annotations.grammar` says
  (layer-memory:1087). WHAT IT DOES NOT CHECK: a convention entry's anchors, which name no feature;
  that the node `feature.<name>` has a dossier, which
  `tools/memory-tree/reuse_entries.py#check_reuse_entries` requires of an accepted part. Observed by
  AC9 and AC11.
- **S9** — The CLI. This unit adds three `ARMS` entries, `grammar`, `resolve` and `feature`, the
  functions of S6 to S8 (I10), each `(root, conf) -> (exit, lines)` as
  `tools/memory-tree/annotations.py#check_marker_words` is; `--base <rev>`; and the two verbs other
  kits run by subprocess: `index`, printing `render_annotation_index(scan_annotations(root))`, and
  `defined-ids --json`, printing `derive_defined_ids(root)` as one object, `ids` and `slugs`. Each
  finding prints `annotations: <arm>: <path>:<line> · <rule>`, the prefix TOOL-dLinkedLibrary-12 fixes,
  and each arm one summary line, `annotations: <arm>: <n> rows · <k> findings`, or `annotations: <arm>:
  unarmed: <why>` while its population is empty, which exits 0 for these three arms: the feature arm
  cannot be armed while `reuse_entries.py propose` writes nothing (TOOL-dLinkedLibrary-1 F8). Exit 1 on
  any finding; 2 when a policy read refuses, naming the key; a LookupError reads the key's catalogue
  default, said on stderr, as `tools/memory-tree/reuse_entries.py#read_owed_policy` does.
  `--fixture --plant <case>` builds one plant's scratch repository with
  `tools/memory-tree/annotations.py#build_scratch_tree`, its `.governance/policy.toml` planted where a
  case names a value, and runs the arm; `--selftest` runs every plant beside the `markers` cases.
  Observed by AC3 to AC9.
- **S10** — The code-site adapter `tools/playbook/edge_grammar.py#read_note_refs` reads each note's
  `refs=` from the `refs` field of the rows `annotations.py index` prints, run as a subprocess found
  through `tools/playbook/policy_value.py#resolve_kit_dir`, and still grades each target with
  `tools/playbook/edge_grammar.py#derive_target_fault`; a row carrying a `rule` raises its
  `EdgeRefusal` naming the path, line and rule. `NOTE_RE` and the `git grep` of `gov:note` in
  `tools/playbook/edge_grammar.py#read_tree_edges` are deleted, so `parse_note_line` stays the one
  parser and the playbook kit imports no `annotations.py`; no memory-tree kit found exits 2 naming it.
  Two plants are re-spelled in S2's grammar, their verdicts unchanged: `tools/playbook/tag_bundle.py#NOTE`
  becomes `# gov:note practice.land — a planted note → practice.land refs=practice.land`, and the
  `bad-note-refs` plant becomes `# gov:note layer.memory — x → layer.memory refs=a b`, its expected
  line in `tools/playbook/adopt-playbook.sh` the one the refusal prints. Observed by AC10 and AC15.
  **Readers:** by name: `NOTE_RE` is spelled only in `tools/playbook/edge_grammar.py`, which this item
  edits · by value: `tools/playbook/tag_bundle.py#NOTE` and the `bad-note-refs` plant,
  both re-spelled here, and the `bad-note-refs` row of `tools/playbook/adopt-playbook.sh`.
- **S11** — The two keys. dGroundRules landed both catalogue rows, `annotations.grammar` and
  `annotations.resolve-scope` in `tools/policy/catalogue.toml`, with their allowed values, default and
  owner `dLinkedLibrary`; this unit adds no row: it fills each row's `summary` and a `usage` the row
  admits (`annotations.grammar = "required"`, `annotations.resolve-scope = "notes"`), drains both names
  from `tools/policy/unsummarised-keys.txt` with `python tools/policy/policy.py lists --write`, and
  regenerates `.governance/policy.json` with `policy.py mirror --write` in a second commit. Observed by
  AC12.
- **S12** — The guide. `tools/memory-tree/ANNOTATION-STYLE.template.md` and its render
  `memory/guides/ANNOTATION-STYLE.md`, moved together as `tools/memory-tree/kit-dogfood-parity.test.sh`'s
  `PAIRS` pairs them: A1's "no grammar … no marker … no gate" and A2's "a marker to filter on, a
  grammar … none of which exists" are amended to name the grammar of S2, the `annotations` leg,
  presence voluntary under the default value and required under `required`, and Signal 2's note filter
  of S1, which is what keeps A2's reason true. `help/annotations.md` is new, with a `help/README.md`
  row: how to write a note and an anchor, the two keys and their values, and what each check refuses.
  Observed by AC13.
- **S14** — The registry `tools/memory-tree/marker-words.toml`, as TOOL-dLinkedLibrary-12 hands it:
  its `note` row's `reader` re-pointed from `tools/playbook/edge_grammar.py` to
  `tools/memory-tree/annotations.py`, each spelled through the `{prefix}/` token as the registry's
  head comment says, `reads` naming `parse_note_line` and the grammar arm; its `feature` row's
  `reader` re-pointed from `tools/playbook/record_extract.py` to the same file,
  `reads` naming `parse_note_line` and the feature arm, and that `FEATURE_RE` spells it again; both
  rows' `owner` unchanged. A new `end` row, `kind = "pair"`, the same reader, `reads` naming
  `parse_note_line` and TOOL-dLinkedLibrary-17's span arm, `owner = "TOOL-dLinkedLibrary-4"`, lands
  with S12's help page, the first tracked text outside the memory tree that writes `gov:end`.
  Observed by AC14.
- **S15** — The anchor the dossier move proposes. `tools/codebase-map/dossier_move.py#run_propose_call`
  passes `--anchor "gov:feature <feature>"`, a bare segment, so each proposal it files per seam
  paragraph (`tools/codebase-map/map_lib.py#read_affordance_paragraphs`) as part `<feature>.<n>` would
  carry an anchor no row can, red under S8; it passes `gov:feature feature.<feature>` instead (F9).
  Observed by AC16.

## 3. Non-goals (OUT)

- The `annotations` leg, the lookup and the read hook, `pushed-at-read`'s firing on shell reads among
  them: TOOL-dLinkedLibrary-7's. This unit reads `pushed-at-read` as `voluntary` for the grammar arm.
- The span rule, `gov:end <tag>`'s pairing and its refusals, and the typed edges a note emits:
  TOOL-dLinkedLibrary-17's. S2 parses `gov:end <tag>` as a line and pairs nothing.
- The legacy of the resolve arm, the touched-block budget and the untouched long blocks:
  TOOL-dLinkedLibrary-11's. Until that unit lands, the resolve arm's findings under
  `every-comment-ref` are printed by the CLI and no leg runs it.
- The marker namespace, its registry and the unregistered-word check: TOOL-dLinkedLibrary-12's,
  landed; S14 edits three of its rows.
- The reuse entries, their states and their proposal path: TOOL-dLinkedLibrary-1's and -38's; S8 reads
  their `tag` and `anchors` fields only.
- The feature node and its namespace member: TOOL-dLinkedLibrary-19's; S8 reads no dossier.
- The kit version bump: kit versions are minted at landing (`tools/push-main.sh`'s head comment,
  TOOL-aMendedFleet-65, through `tools/govkit/govkit.py#cmd_mint`), so this unit touches no
  `KIT_*_VERSION` constant and no `gov:kit` marker.
- A 30-block mutation probe and the load the head lines add (the count PINNED in layer-memory, which
  lists both as tests owed by the build): neither is in this clause; they are measured once notes
  exist, by the leg's unit.
- Rewriting the 6,540 id-bearing comment lines (PINNED, layer-memory) into notes. Presence stays
  voluntary under the default.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-12` — `marker`, the registry `marker-words.toml` whose `note` and `feature` rows this unit re-points and whose `end` row it adds, and `annotations.py`'s `ARMS` table its three arms join; without them `check_marker_words` reds the `end` word
- **consumes-from** `TOOL-dLinkedLibrary-1` — `reuse.toml`, the entries whose `tag` and `anchors` fields S8 joins both ways with the `gov:feature` rows, a feature's numbered parts `<feature>.<n>` (TOOL-dLinkedLibrary-38) each naming it
- **consumes-from** `TOOL-dLinkedLibrary-19` — `feature.<name>`, the node a `gov:feature feature.<name>` anchor names, the dossier header `read_feature_nodes` reads, and `dossier_move.py`'s proposal call, whose anchor S15 re-spells
- **hands-off** `TOOL-dLinkedLibrary-17` — `parse_note_line`, with `scan_annotations` and each row's `block_end` and `rule`, over which the span rule pairs `gov:note` and `gov:end <tag>`, and the `end` row S14 registers
- **hands-off** `TOOL-dLinkedLibrary-11` — `parse_note_line`, with `check_resolve`, `derive_defined_ids` and `derive_touched_blocks`, whose findings and touched blocks that unit's legacy populations and budget read, and whose `derive_defined_ids` is left with `check_resolve` its one caller when that unit deletes the drift builder S7 re-points at it
- **hands-off** `TOOL-dLinkedLibrary-15` — `parse_note_line`, the one parser of a `gov:note` line (S2), which that unit's enrichment reads under `in-code-notes`
- **hands-off** `TOOL-dLinkedLibrary-7` — `parse_note_line`, with `check_grammar`, `check_resolve` and `check_feature_anchors` behind `annotations.py check`, the CLI the leg runs, each `(root, conf)` and exiting 0 on `unarmed`, and `annotations.json` for the lookup's map arm; and `pushed-at-read`, whose hook is that unit's
- **consumes-from** external — dTotalRecall's lexer block (TOOL-dTotalRecall-13, -8), the memory-tree policy read `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8), dOrderedCharter's id grammar, join factory, tag grammar and code-site adapter (PLAY-dOrderedCharter-18, -19, -24, -28), and the record-kind factory (TOOL-dTotalRecall-1 S9)
- **hands-off** external — the ask of F3, that PLAY-dOrderedCharter-28 section 3 names this build, not dTotalRecall, as owner of the `gov:note` grammar
- **hands-off** `TOOL-dLinkedLibrary-39` — `check_feature_anchors`, whose entry-to-anchor direction unit 39 narrows to accepted entries, an anchor string spelled `gov:feature feature.<name>` (F8 (a), S15); this unit's ledger answers AC11 AMENDED (id 2)
- **hands-off** `TOOL-dLinkedLibrary-44` — `scan_comment_lines`, the default population unit 44 gives `check_resolve` under `every-comment-ref` (id 22)
- **hands-off** `TOOL-dLinkedLibrary-52` — `check_resolve`, whose defined set and citation cut unit 52 settles (ids 31, 68); and `run_propose_call`'s full-tag anchor (S15), which unit 52's re-run of `dossier_move.py apply` files its proposals with
- **hands-off** `TOOL-dLinkedLibrary-64` — `--fixture --plant <case>` and `help/annotations.md`, the harness unit 64 keeps single and the page it completes (ids 5, 21 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

All read at `e9788fb2b`.

- `git grep -n -E "gov:(note|feature|end)\b" -- tools skills .githooks` finds no note or anchor in a
  comment, only string literals, the two regexes and S15's call.
- Signal 2 (`tools/drift-audit/drift_report.py#signal_spec_status`) reads `git grep -l -w -F <own id>`
  over the evidence globs as "this unit shipped"; aKeyedAnnotation measured one appended SPECCED id
  driving it from `ok` to `OVER PIN`
  (`memory/builds/aKeyedAnnotation/build/2026-09-05-build-TOOL-aKeyedAnnotation-1-design-pass.md:26-29`),
  and its section 6 names "the spec-status oracle could filter marked lines and keep its meaning".
- `tools/drift-audit/drift_report.py#build_source_cited_ids_with_no_record` is report-only (`gateable:
  False`) and holds no pin: its DEFINITIONS loop, its CITATIONS scan over whole tracked non-memory text
  and its slug discriminator are three blocks of the one function. drift-audit's `requires` names
  memory-tree (`tools/drift-audit/kit.toml`) and reaches it by subprocess
  (`tools/drift-audit/drift_report.py#_resolve_index_generator`).
- Kits do import memory-tree modules: at call time (`tools/playbook/tag_index.py#load_memory_tree`,
  `tools/drift-audit/drift_report.py#_resolve_ident`) and at load (`tools/codebase-map/gen_map.py` imports
  `coverage_join`); F10 keeps this unit's three reads by subprocess.
- The lexer `_LEX_PROFILES` lives in `tools/lib/extract_code.py` and its three copies, no longer in
  `tools/codebase-map/map_lib.py`; `DEFINITION_CARRYING_EXTS` is derived from it. codebase-map requires
  memory-tree (`tools/codebase-map/kit.toml`).
- `compute_coverage` lives in `tools/memory-tree/coverage_join.py`, no longer in `map_lib.py`.
- The `annotations.grammar` and `annotations.resolve-scope` rows of `tools/policy/catalogue.toml` hold
  defaults `voluntary` and `every-comment-ref`; both names are on `tools/policy/unsummarised-keys.txt`.
- `tools/memory-tree/annotations.py#main` runs each `ARMS` entry as `arm(root, conf)`, the highest exit
  winning; `check_marker_words` exits 1 on its own `unarmed`.

### The line

```
# gov:note feature.roles — renders each role file into an agent definition → tools/roles/README.md refs=TOOL-aOrientedCast-3,memory/DECISIONS.md
// gov:feature feature.roles
# gov:end feature.roles
```

The em dash and the arrow are the grammar's two separators as systems.md:318 spells them; no ASCII
alternative is admitted, so one line has one spelling.

### The policy values

| Key | Value | What the arm does |
|---|---|---|
| `annotations.grammar` | `voluntary` (default) | grades each block that carries a note |
| | `required` | also: each comment block a hunk touches since the base opens with a note |
| | `pushed-at-read` | as `voluntary` here; TOOL-dLinkedLibrary-7's hook pushes on reads |
| `annotations.resolve-scope` | `notes` | `refs=` ids and paths of notes |
| | `every-comment-ref` (default) | also every id and `memory/` path in any scanned comment line |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `parse_note_line`, `scan_annotations`, `render_annotation_index`, `derive_touched_blocks`, `derive_defined_ids`, `check_grammar`, `check_resolve`, `check_feature_anchors` | functions, `annotations.py` | `py.function`, each answered OK |
| `Note`, `NoteRefused` | classes, `annotations.py` | `py.type`, each answered OK |
| `extract_comment_spans`, `resolve_lex_profile` | functions, the `extract_code` block | `py.function`, each answered OK |
| `--base`, `--fixture`, `--plant`; the `grammar`, `resolve` and `feature` arms; the `index` and `defined-ids` verbs | flags, `ARMS` entries and verbs of `annotations.py` | none |
| `tools/lib/tag_re.py`, the `tag_re` block and `PARITY_ROWS` row | canonical file, marker block, parity row | none |
| `end` | row of `marker-words.toml` | none |
| `memory/map/generated/annotations.json` | generated file, `gen_map.py` | none |
| `annotation-index` | record kind row, `tools/memory-tree/record-kinds.toml` | none |
| the plants of section 6 | fixture cases | none |

### Migration

None. No existing comment is rewritten: the id-bearing lines stay prose, read by the resolve arm under
`every-comment-ref` and held, where they do not resolve, by TOOL-dLinkedLibrary-11's legacy population.

### Rollout

Live at landing as a CLI; no leg runs it until TOOL-dLinkedLibrary-7 adds the `annotations` leg in the
same build run. Under the defaults a repository with no note sees the grammar and anchor arms print
`unarmed` and exit 0, and the resolve arm grade its existing comment citations.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S2, S3, S5's renderer, S6 to S9
- `tools/memory-tree/marker-words.toml`: S14
- `tools/lib/extract_code.py`, `tools/codebase-map/extract_code.py`, `tools/lexicon/extract_code.py`,
  `tools/playbook/extract_code.py`, `tools/memory-tree/extract_code.py` (new, F7 (a)): S4
- `tools/lib/resolve-python.test.sh`: the `extract_code` row gains the memory-tree copy and its
  behaviour section the comment-span cases, and the `tag_re` row is new
- `tools/lib/tag_re.py` (new), `tools/playbook/tag_index.py`: S2's canonical block and its inline copy
- `tools/drift-audit/drift_report.py`: S1, S7's subprocess read
- `tools/drift-audit/selftest.py`: S1's plant
- `tools/codebase-map/gen_map.py`: S5; `tools/codebase-map/dossier_move.py`: S15
- `memory/map/generated/annotations.json`: rendered by `gen_map.py --write`, never edited
- `tools/memory-tree/record-kinds.toml`: S5's row, written by `record_kinds.py new`
- `tools/playbook/edge_grammar.py`, `tools/playbook/tag_bundle.py`, `tools/playbook/adopt-playbook.sh`: S10
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `.governance/policy.json`: S11
- `tools/memory-tree/ANNOTATION-STYLE.template.md`, `memory/guides/ANNOTATION-STYLE.md` (its render):
  S12
- `help/annotations.md` (new), `help/README.md`: S12

### Alternatives rejected

- **The resolve arm in drift-audit.** drift-audit requires memory-tree and an optional kit cannot host
  a core gate; the definitions half moves the other way, so one function answers "is this id defined".
- **A `git grep` scan with no lexer.** A `gov:note` inside a fixture string reads as a note; the
  lexer's single pass already separates strings from comments.
- **The index as the only producer.** The index lives in the optional map (AN-1); the checks read
  the scan its rows are rendered from, so both hold one answer.
- **ASCII separators beside `—` and `→`.** Two spellings of one grammar are two parsers' worth of
  drift for no reader that needs them.

## 5. Production-readiness checklist

- security — no new write path into the tree beyond the generated index; the scan reads tracked blobs
  through `git grep` and the lexer with no shell, and a path is never interpolated into a command line.
- perf / scale — one `git grep -l` narrows the files, so the lexer runs only on files holding `gov:`;
  `derive_defined_ids` reads the memory root once per run, as the drift builder does today.
- error / empty / loading states — an empty population prints `unarmed`, never green; a refused policy
  read exits 2 naming the key; an absent policy kit reads the catalogue default and says so.
- observability — every finding prints its arm, path, line and rule; each arm prints its row count.
- risks — `every-comment-ref` reds existing dangling comment citations until TOOL-dLinkedLibrary-11's
  legacy lands; no leg runs the arm before then.
- testing — the plants of section 6 red and green; Signal 2's plant in drift-audit's selftest.
- migration — none.
- user docs — `help/annotations.md` and the guide, S12.

## 6. Acceptance criteria

- **AC1** — When `python tools/drift-audit/drift_report.py --json` runs over the tree before and after
  S1's commit, `non_terminal_specs_cited_by_product_source` reads the same `value` and `of` both times.
  Red when: the note filter changes the signal's population on a tree holding no note.
  figure: DERIVED at the pass; no note exists at `e9788fb2b`.
- **AC2** — When `python drift_report.py --json` runs in a scratch repository holding one OPEN spec and
  a product file citing its id only on a `# gov:note … refs=<id>` line, Signal 2's
  `non_terminal_specs_cited_by_product_source` reads 0, and with the same id on a plain comment line it
  reads 1.
  Red when: a note's `refs=` reads as shipped evidence, or the filter hides a plain citation.
- **AC3** — When `python annotations.py --fixture --plant note-grammar` runs `check --only grammar`, it
  exits 1 naming exactly the planted bad tag, the missing arrow, the 81-character definition, the bare
  `gov:feature` segment, the `MUST` block with no `refs=` and the dated block, each with its line, and
  none of the valid lines.
  Red when: a malformed note passes, or a well-formed one is named.
- **AC4** — When `python annotations.py --fixture --plant scan-sources` runs, `scan_annotations`
  returns the note in a `.py` comment, the note in a Python docstring and the note in an extensionless
  file whose first line is a bash shebang, and no row for the `gov:note` inside a string literal.
  Red when: a string literal yields a row, or a shebang file is skipped.
- **AC5** — When `python tools/codebase-map/gen_map.py --check` runs after the pass, it exits 0 with
  `annotations.json` among the generated files; after one planted note is added and the file is not
  re-rendered, it exits 1 naming `annotations.json`.
  Red when: a stale index passes the byte compare.
- **AC6** — When `python annotations.py --fixture --plant grammar-values` plants a comment block a
  commit touches with no head line, `check --only grammar` exits 0 under a planted
  `annotations.grammar = "voluntary"` and `"pushed-at-read"`, and exits 1 naming the block under
  `"required"`.
  Red when: `required` admits an unheaded touched block, or `voluntary` demands one.
- **AC7** — When `python annotations.py --fixture --plant refs-dangling-id` and `--plant
  refs-dangling-path` run `check --only resolve`, each exits 1 naming the note's line and the
  dangling `refs=` target; with the target defined, each exits 0.
  Red when: a dangling `refs=` id or path passes.
- **AC8** — When `python annotations.py --fixture --plant scope-values` plants a plain comment citing
  an undefined id of a slug some record anchors, `check --only resolve` exits 0 under a planted
  `annotations.resolve-scope = "notes"` and exits 1 naming it with no policy file, the default
  `every-comment-ref`; a fixture-slug id no record anchors is named under neither.
  Red when: either value grades the other's population, or a fixture slug is named.
- **AC9** — When `python annotations.py --fixture --plant feature-no-entry` runs `check --only feature`,
  it exits 1 naming the anchor's tag; the plants `entry-no-anchor`, `feature-twice` and
  `feature-no-pack` each exit 1 naming the entry, the second line, and the unprofiled file; the plant
  `feature-joined`, one anchor and two accepted parts `<feature>.1` and `<feature>.2` beside a
  convention part whose anchor names no feature, exits 0.
  Red when: an anchor with no entry, an entry with no anchor, a duplicate anchor or an anchor in an
  unreadable file passes, or a numbered part or a convention reds.
- **AC10** — When `python tools/playbook/edge_grammar.py --fixture --plant bad-note-refs` runs after
  S10, it exits 1 as before; `python tools/playbook/tag_bundle.py --selftest`, whose `bundle-fold`
  plant reads `NOTE`, exits 0 as before; and `git grep -n "NOTE_RE" -- tools/playbook` prints nothing.
  Red when: the adapter keeps a second parse of `refs=`, or a plant's verdict moves.
- **AC11** — When `python annotations.py check --only feature` runs over the tree after the pass, it
  exits 0 and prints `unarmed` if neither an anchor line nor an entry exists, else the joined count.
  Red when: an accepted or proposed entry's anchor is carried by no line, or the arm prints a count
  over an empty population.
  figure: DERIVED at the pass from the entries `read_reuse_entries` returns.
- **AC12** — When `python tools/policy/policy.py get annotations.grammar` and `get
  annotations.resolve-scope` run in a repository whose policy file sets neither, they print
  `voluntary` and `every-comment-ref`, and after `policy.py lists --write` the summary list names
  neither key.
  Red when: a row is unsummarised, or a default differs from v2:1195 or v2:1356.
- **AC13** — When `grep -rn "gov:note" tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/`
  runs over the guide template, its render and the help page, each names the grammar of S2 and the
  `annotations` leg, and the template's A1 and A2 no longer read "no grammar defines it" or "none of
  which exists".
  Red when: the guide still says no grammar or gate exists, or its render differs from the template.
- **AC14** — When `python annotations.py check --only markers` runs over a scratch clone holding one
  planted `gov:note`, one `gov:feature` and one `gov:end` line, it names no unregistered word, and
  `grep -n -A1 -E 'word = "(note|feature|end)"' tools/memory-tree/marker-words.toml` shows each reader
  naming `annotations.py`; with the `end` row deleted, it exits 1 naming `end`.
  Red when: a grammar word is missing from the registry, or a row still names the reader S10 retires.
- **AC15** — When `git grep -n -E "(import|from) annotations\b" -- tools/drift-audit tools/codebase-map
  tools/playbook` and `git grep -n -E "(import|from) tag_index\b" -- tools/memory-tree` run after the
  pass, each prints nothing; `python annotations.py index` prints the bytes of the index file S5 renders under
  `memory/map/generated/`, and `python annotations.py defined-ids --json` one object holding `ids` and `slugs`.
  Red when: a kit imports another kit's module for a note, a tag or the defined set.
- **AC16** — When `git grep -n -F "gov:feature {feature}" -- tools/codebase-map/dossier_move.py` runs
  after the pass it prints nothing, and `git grep -n -F "gov:feature feature.{feature}" --
  tools/codebase-map/dossier_move.py` prints the `--anchor` argument of `run_propose_call`.
  Red when: the move still proposes a bare-segment anchor.

## 7. Gates

`drift-audit selftest` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `lexicon selftest` · `lexicon naming predicates` · `python resolver (behaviour + inline parity + idiom ban)` · `playbook render selftest` · `edges (every declared edge parses, is registered and resolves)` · `tags bundle selftest` · `govkit acceptance matrix` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `memory hygiene` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `install-prefix (shipped surface)` · `cleanup posture (a tree removal that swallows its error)` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

dGroundRules' `policy check` reads the two rows' summaries and the mirror's parity; the `annotations`
leg that runs S9's CLI is TOOL-dLinkedLibrary-7's, so neither is graded here as this unit's own.

New arm: tools/memory-tree/annotations.py · covers AC3 AC4 AC6 AC7 AC8 AC9 AC14 · its `--fixture` plants, each failing case staged by deleting the rule's predicate from its arm · none
New arm: tools/drift-audit/selftest.py · covers AC2 · the `note-refs-not-evidence` plant, staged by reverting Signal 2's grep to `-l` · none
New arm: tools/lib/resolve-python.test.sh · covers AC4 AC15 · the `extract_code` behaviour section's comment-span cases, staged by a string literal yielding a comment line, and the `tag_re` row, staged by one byte changed in `annotations.py`'s copy · none
New arm: tools/codebase-map/selftest.py · covers AC5 · a stale `annotations.json` reds `--check` · none

## 8. Open questions

- **F1 — Where does the generated annotation index live, and who writes it?** Options: (a)
  `memory/map/generated/annotations.json`, written by `gen_map.py` from `scan_annotations` and checked by
  the map's byte compare, the checks reading the scan where the map is absent; (b) rows in the one
  index under the git common dir, written by an extractor beside TOOL-dTotalRecall-9's; (c) a committed
  file in the core memory tree. (b) is never committed, so "checked against a re-render" has nothing
  to compare, and (c) puts the map's index in the core, against AN-1's "part of codebase map tool
  index". RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: the owner's AN-1 answer and the
  research's home "under `memory/map/`, queried … never loaded whole"
  (`2026-10-16-build-PLAY-dClosedLoop-1-research-annotations-a.md:153`), with one producer for both
  readers. widens: none · relaxes: none
- **F2 — Where does the resolve arm's id resolution live?** Options: (a) the definitions half of
  `build_source_cited_ids_with_no_record` moves into `annotations.py` and the drift builder imports it;
  (b) the arm calls the drift builder; (c) a second copy in `annotations.py`; (d) as (a), the drift
  builder running `annotations.py defined-ids --json` by subprocess. (b) makes a core check require an
  optional kit that already requires memory-tree, a cycle; (c) is a second answer to "is this id
  defined". RESOLVED (agent, 2026-10-28, delegated): (d), rung 1: TOOL-dGroundRules-1 section 4 and
  PLAY-dOrderedCharter-7 section 4 "The policy reads" ("A kit may not import a sibling kit") rule out
  the import in (a), the rev-1 pick, and (d) keeps its seam, the drift signal's value and
  layer-memory's "built on its function". widens: none · relaxes: none
- **F3 — PLAY-dOrderedCharter-28 section 3 gives the `gov:note` grammar to dTotalRecall.** v2's
  `cl-dClosedLoop-0241` and the packet's owned nodes give it to this build, and TOOL-dTotalRecall-9
  section 3 agrees ("The annotations system … dLinkedLibrary's"). Options: (a) build it here and ask
  dOrderedCharter to correct its non-goal; (b) wait for dTotalRecall. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 1, v2 answers; the ask for the main loop to file: target build dOrderedCharter,
  accept PLAY-dOrderedCharter-28 section 3 names dLinkedLibrary's TOOL-dLinkedLibrary-4 as owner of the
  `gov:note` grammar and its checks beyond `refs=`, and S5's code-site adapter reads `refs=` from the
  rows of `annotations.py index`, which `parse_note_line` parsed. widens: none · relaxes: none
- **F4 — What does `required` require?** Options: (a) a head line on each comment block a hunk touches
  since the compare base, as the retrofit round settled
  (`2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md:155`); (b) a head line on every comment block in
  the tree. (b) reds every existing block on the day an adopter switches the value. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 1, the retrofit round's M25 revision. widens: none · relaxes: none
- **F5 — Which row homes `annotations.json`?** The `view` row's home list holds
  `memory/map/generated/*`, and the registry's `not-records` list declares `memory/map/**` no record,
  both unchanged at `e9788fb2b`. Options: (a) the `annotation-index` row lands with the one path as its
  home, beside the `view` row's glob, so two rows admit the file; (b) as (a), and the `view` row's
  glob is narrowed in the same pass so one row admits it, an edit to a landed row; (c) no new row,
  the `view` row homing the file and the carried node `record-kind.annotation-index` answered under
  a deviation record. Recommendation: (a). This spec carries the node, the landed `code` row already
  stands beside `gov-index` over one file, and (b) moves a row this unit does not own. Kept at rev-6:
  no landed unit moved either row. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — What source does the row's purpose carry?** `new --purpose` always writes `source = "owner"`
  (`tools/memory-tree/record_kinds.py#add_record_kind`, TOOL-dTotalRecall-16 S2), and a path source is
  set by hand or by `record_kinds.py --purpose-review --from <path> --write`. Options: (a) the row
  keeps `owner`, the text being this spec's; (b) the build run sets the path source by a second step,
  hand or `--purpose-review`, named in S5. Recommendation: (a): the landed `code` row carries `owner`,
  and (b) adds a step for one cell no check compares. Kept at rev-6: the verb is unchanged. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — How does `annotations.py` reach the lexer, the memory-tree kit holding no copy?** Options: (a)
  this unit adds `tools/memory-tree/extract_code.py` as a fourth copy under the `extract_code`
  `PARITY_ROWS` row, a scope item of its own; (b) `annotations.py` reads comment spans by subprocess
  from a kit that holds a copy; (c) the scan moves out of the memory-tree kit. Recommendation: (a). The
  memory-tree kit's `requires` is empty, so (b) leaves a core check unarmed wherever the other kit is
  absent, and (c) re-homes `annotations.py`, which TOOL-dLinkedLibrary-12 created in this kit. Kept at
  rev-6: `annotations.py` landed in memory-tree and the kit still holds no copy. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F8 — Does a `gov:feature` anchor carry the bare name or the full tag?** The landed extractor,
  `tools/playbook/record_extract.py#extract_feature` through `#FEATURE_RE`, reads
  `gov:feature feature.<name>` alone. F3's pick stands. Options: (a) the anchor carries the full tag,
  and S2, S8, section 4 "The line", TOOL-dLinkedLibrary-1's `anchors` strings and
  TOOL-dLinkedLibrary-19's criteria follow the landed grammar; (b) this unit re-points `FEATURE_RE` to
  admit a bare segment, with `tools/playbook/record_extract.py` under Files touched and its plants
  re-observed. Recommendation: (a): the landed extractor is the reader that exists, and (b) changes a
  grammar a landed unit's rows are written in. Kept at rev-6: TOOL-dLinkedLibrary-1 rev-8 spells the
  full tag and TOOL-dLinkedLibrary-19's AC2 the landed grammar; its proposal call's bare anchor is F9.
  RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F9 — Who re-spells the bare anchor `dossier_move.py` proposes?** Under F8 (a), the
  `gov:feature <feature>` that `tools/codebase-map/dossier_move.py#run_propose_call` passes names no row
  a parsed line can carry. Options: (a) this unit re-spells it, S15, beside its other codebase-map
  edits; (b) TOOL-dLinkedLibrary-52, whose re-run of `apply` files the proposals, re-spells it; (c) S8
  reads a bare anchor string as the full tag. Recommendation: (a): the arm that reds it lands here, a
  one-argument change, and (c) is a second spelling of one anchor, as rejected for the separators.
  RESOLVED (agent, 2026-12-06, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F10 — Do the cross-kit reads stay subprocess calls, the kits importing memory-tree modules?** F2
  (d) and S5, S7 and S10 rest on "a kit imports no sibling kit"; at `e9788fb2b` drift-audit, codebase-map
  and the playbook kit each import a memory-tree module (section 4 Evidence). Options: (a) keep the
  `index` and `defined-ids` verbs read by subprocess, as F2 (d) resolved; (b) `gen_map.py` and
  `edge_grammar.py` import `annotations.py` as they import `coverage_join` and `tree_lib`, drift-audit
  keeping its subprocess. Recommendation: (a): the rule TOOL-dGroundRules-1 section 4 writes is
  unchanged, a subprocess keeps each kit's version of the parser out of the other's process, and (b)
  re-designs three items for no reader the verbs fail. RESOLVED (agent, 2026-12-06, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 4, layer-memory `[annotations]`, systems
  `[design-annotations]` and `[answers]`, the research-memory-annotations candidate B tests, the
  aKeyedAnnotation design pass, v2:1195 and :1356, and scout B's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-39, TOOL-dLinkedLibrary-44, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 preconditions, S2, S5, S7, S9 and S10 · §4 Evidence, Inventory and Files
  touched · §6 AC15 · §7 New arm · §8 F2 re-resolved, F3's ask text · §10 · re-grounded on
  TOOL-dTotalRecall-1, -16 and -18 and TOOL-dGroundRules-1 §4, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 13, 15 and 16: the
  `annotation-index` row spells every column; `TAG_RE` is carried inline under a `tag_re` parity row;
  drift-audit, codebase-map and the playbook kit reach `annotations.py` through its `defined-ids` and
  `index` verbs by subprocess; the "may import" reasoning is gone.
- rev-5 · 2026-12-03 · §2 preconditions, S2, S5 · §3 Edges · §4 Files touched · §6 AC15 · §7 · §8 F5 to F8 added, open · the leg line gains `branch-guard self-test`, whose guard a Files touched path trips; the `annotation-index` call is spelled with the landed verb's flags and its writer through the prefix token; the policy read is cited as `tools/memory-tree/tree_lib.py#read_policy_value`; the lexer's copies are stated as the three at HEAD; AC15 names the index file without a path not yet tracked; the row that homes the file, the purpose's source, the lexer's reach and the anchor's spelling are the open forks F5 to F8, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 8, 9, 10 and 11.
- rev-6 · 2026-12-06 · section 2 preconditions, S2 to S10, S14, S15 added, S13 dropped · section 3 Non-goals, Edges · section 4 Evidence, The line, Inventory, Files touched, Rollout · section 6 AC3, AC9, AC10, AC13, AC14, AC16 added · section 7 · section 8 F5 to F8 kept, F9 and F10 added · section 10 · re-aligned against `e9788fb2b` by the brief 2026-12-06-prompt-TOOL-dLinkedLibrary-4-alignment-brief. R1: units 1, 12 and 19 landed at rev-8; the preconditions are restated by symbol; S14 adds no `note` or `feature` row, which unit 12 registered (its F5 (a)), and re-points both rows' readers to `annotations.py`; S8 reads `read_reuse_entries`' parts and proposals and grades only anchor strings opening `gov:feature `. R2: an anchor names the header node `feature.<stem>`, several numbered parts `<feature>.<n>` answer one anchor (AC9), and the proposals `dossier_move.py apply` files per seam paragraph carry a bare anchor, so S15 re-spells it (F9). R3: the 17 bare `.py` line cites (DERIVED by `grep -c` on the rev-5 text) and the other bare code-line cites are re-cited by symbol or by path. R4: F5 to F8 kept, their premises re-read. R5, claims that no longer held: kit versions are minted at landing, so S13 and every `KIT_*_VERSION` path are dropped; `_LEX_PROFILES` and `compute_coverage` left `map_lib.py`; the drift builder holds no pin; the landed `ARMS` contract makes each arm `(root, conf)`, its `unarmed` exit 0 where `markers` exits 1; S10's resolver is `policy_value.py`'s, its readers are in the tree, and `tag_bundle.py#NOTE` and the `bad-note-refs` plant are re-spelled in S2's grammar, each refused row carrying `rule`; drift-audit, codebase-map and the playbook kit do import memory-tree modules, so S10 claims only that the playbook kit imports no `annotations.py`, and F10 keeps the subprocess reads; the policy read's LookupError degrades to the default; the class cell is `py.type`; AC13 names `help/annotations.md`. Hand-offs: unit 7, the arms' `(root, conf)` signature and `unarmed` exit 0; unit 11, `check_resolve(root, conf)`; unit 17, the row's `rule` field and the `end` row; unit 39, the full-tag anchor string; unit 52, S15's anchor, which its `apply` re-run follows; units 15, 44 and 64, none.

## 10. Reuse audit

The seams extended are `tools/drift-audit/drift_report.py#build_source_cited_ids_with_no_record`,
whose DEFINITIONS half moves into `annotations.py`; `tools/drift-audit/drift_report.py#signal_spec_status`,
narrowed by S1; the lexer block `tools/lib/extract_code.py`, its `_LEX_PROFILES` and its single-pass
scanner `tools/lib/extract_code.py#_identifier_tokens`, gaining its comment half;
`tools/memory-tree/coverage_join.py#compute_coverage`; `tools/codebase-map/gen_map.py#_artifacts`; the
record-kind factory `tools/memory-tree/record_kinds.py#add_record_kind`; the landed CLI
`tools/memory-tree/annotations.py#ARMS`, which S9 extends rather than beside; the subprocess read
`tools/drift-audit/drift_report.py#read_asks_projection`, the shape S5, S7 and S10's cross-kit reads
take; and the canonical-block move TOOL-dTotalRecall-8 S5 made, which S2's `tag_re` follows.
`python tools/codebase-map/reuse_lookup.py "parse a structured comment annotation line and resolve its
references"` ranked name stems (`parse` in `query.py`, `resolve`, `parse_args`, `resolve_kit_dir`,
`build_reference_index`); none parses a comment grammar, so no existing seam fits the parser and S2
adds it, while the resolution reuses the drift builder above. `tools/playbook/edge_grammar.py#NOTE_RE`
reads only a note's `refs=` segment, so S10 deletes it for the one parser rather than growing it.
Scout B's row agreed on the drift seam and the lexer; its count of a 35-id exemption class
(layer-memory:819-820) disagrees with the code, which drops ids of a slug no record anchors with no
waiver list (`tools/drift-audit/drift_report.py#_parse_slug` and the slug set of
`build_source_cited_ids_with_no_record`), the discriminator S7 keeps. The recall query returned scout
B's row, layer-memory `[annotations]` and the brief's row.

Recall terms used: `python tools/memory-recall/query.py "what grammar does a gov:note annotation line follow and how are its references resolved" --terms "gov:note gov:feature annotation grammar refs resolve check source-cited ids shipped-evidence signal reuse entry anchor"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@8ce6706916ee class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@8ce6706916ee class=claimed -->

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
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-3-prompt-writer.md]
