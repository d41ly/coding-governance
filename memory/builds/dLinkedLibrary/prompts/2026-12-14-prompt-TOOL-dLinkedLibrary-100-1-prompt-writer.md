**Serves:** log TOOL-dLinkedLibrary-100
**Caused-by:** TOOL-dLinkedLibrary-100

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-100

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-100 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-1-prompt-writer.md role-sha=05124eca6a8e task-sha=42c9127d01ba -->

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
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-100`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:9041a6f17f5d class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-100`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-100.md` (rev-1) to rev-2 at the run
branch's head `4b5a63a17`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds, or whose subject no unit builds, carries no row, and if none is left
to build, retire the unit instead, as units 92 and 99 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
- **R1 — unit 96 is at rev-4, committed at `aa5f5875c`.** Its rev-4 keeps only its S15 and holds no row for its S5,
  S6 or S8, nor for its AC6 or AC8: unit 90 at rev-4 built no `ci_lines`, no decode walk exists, and
  `tools/memory-tree/tree_lib.py#read_blobs_at` has no `raw` keyword, nor does the census read through it. Read at
  the head how `tools/memory-tree/adopt_program.py#read_ci_jobs` and its callers get a CI file's text, and re-decide
  S1 to S4 of this unit on what the tree holds. A row that only extends the helper table and the walk it extends of unit 96 has no subject.
- **R2 — the finding.** If the defect this unit's finding names still reaches the census by the route the tree does
  build, say so in section 8 as a fork, resolved under the delegated mandate: keep a row that closes it against the
  built route, or retire it with the reason. Probe with `python -I` over scratch trees under `%TEMP%/<short>` where
  a reading decides it.
- **R3 — the mirrors.** Say whether its consumes-from edge to unit 96 still read true of what this revision keeps, and name every moved
  mirror in the return, unit 102's among them.

- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
- Unit 100 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-100` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md@457de27d2905 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 100; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-100.md@be25a7e50216 class=claimed -->

```
# TOOL-dLinkedLibrary-100 — the census's decode walk classifies every helper it calls from another module

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-100-deviation-1001.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-100-deviation-1001.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 27 at HIGH**, report item **H4**. No other id shares the item.

`TOOL-dLinkedLibrary-96` S6 walks 96 S5's readers "and every function they call inside
`adopt_program.py`", and counts a decode only by its spelling. `read_blobs_at`
(`tools/memory-tree/tree_lib.py@dc878549:328`), which 96 S8 makes the kit's blob reader, decodes strict UTF-8, folds
CR LF and keeps U+FEFF unless called with `raw`, and returns None for a blob that is not UTF-8. A reader
that calls it without `raw` decodes in `tree_lib`, where the walk never looks: AC6 prints "no decode
outside ci_lines" over it, while that reader keeps the BOM that hides a first-line `include:` and drops the
jobs of an `FF` file.

This unit makes the walk treat a call into any other module as what that module's helper does: every
name the walked functions call that `adopt_program.py` imports from outside the standard library must be
classified, `read_blobs_at` without `raw=True` and `read_text` are decodes, and an unclassified helper is
named, deny by default. It repairs `TOOL-dLinkedLibrary-96` and builds one step after it (order 38).

## 2. Scope (IN)

- **S1** — The helper table. `tools/memory-tree/adopt_program.py` holds one table, `IMPORTED_HELPER_KINDS`,
  mapping each name it imports from a module outside the standard library to one kind: `decodes`, a
  helper that turns bytes into text; `bytes`, one that returns bytes undecoded; or `text-only`, one that
  takes text and reads no bytes. `read_text` (`tree_lib.py:383`) is `decodes`; `read_git_output`
  (`tree_lib.py:278`) is `bytes`; `read_blobs_at` is `decodes`, and `bytes` only at a call passing
  `raw=True` as a constant. Observed by AC1 and AC2.
- **S2** — The walk reads the table. Inside 96 S6's walked functions, a call whose target resolves,
  through `adopt_program.py`'s import statements, to a name bound from a module outside the standard
  library is a decode when its kind is `decodes`, and is named `unclassified <name>` when the table holds
  no row for it, whether called by its bare name or as `<module>.<name>`. Both make the structural check
  exit non-zero naming the walked function that makes the call. Observed by AC1 to AC3.
- **S3** — The plants. The structural check 96 AC6 runs holds four planted readers, each a source text
  defining a function named as 96 S5's GitLab reader, walked under `adopt_program.py`'s own imports and
  never a `def` of the module: one calling `read_blobs_at` without `raw`, one calling it with `raw=False`,
  and one calling `read_text`, each named by the walk; and a fourth whose source adds its own `from
  tree_lib import unfenced` line and calls `unfenced`, a name absent from the table, named
  `unclassified`. Observed by AC1.
- **S4** — The record. 96's acceptance ledger carries an amendment line citing this unit, naming the
  table and its kinds as the walk's reach outside `adopt_program.py`. Observed by AC4.

## 3. Non-goals (OUT)

- The standard-library spellings: id 9, `TOOL-dLinkedLibrary-97`'s decode table.
- Walking into another module's source: the table states each helper's kind once, and a helper's own
  behaviour is its own module's to keep.
- A bug-class checklist entry that a walk bounded to one module lists the decoding helpers of the others:
  the report's left-shift, a separate record this unit does not write.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S6's walk, S8's `raw` keyword and AC6's structural check, which S1 to S3 extend to every helper the walked readers import (id 27)

## 4. Design

### Evidence

- `tools/memory-tree/tree_lib.py@dc878549:328-367` is `read_blobs_at`: at `:364` it decodes `utf-8`, keeping a
  leading U+FEFF, folds `\r\n`, and at `:365-366` stores None on `UnicodeDecodeError`.
- `tree_lib.py:383-387` is `read_text`, which opens a path in binary, decodes `utf-8` and folds `\r\n`.
- `tree_lib.py:278-299` is `read_git_output`, which returns `done.stdout` as bytes.
- 96 S6 (`2026-10-27-spec-TOOL-dLinkedLibrary-96.md`, S6) bounds the walk to `adopt_program.py` and
  lists no call into another module; 96 S8 seats `ci_lines` on `read_blobs_at` with `raw`.
- `tools/memory-tree/adopt_program.py` is absent at base, so its imports are the builder's; S2's deny
  by default is what keeps the table complete.

### Rollout

Order 38, one step after `TOOL-dLinkedLibrary-96`. This unit and `TOOL-dLinkedLibrary-97` both write the
walk in `adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences those passes. If the pass adds a
function, it re-renders the generated map with `python tools/codebase-map/gen_map.py --write` where its
`--check` exits 1, then runs `python tools/lexicon/lexicon.py`, in the pass commit; a function it adds is
named after `python3 tools/lexicon/lexicon.py --suggest <name>`.

### Inventory

S1 mints the module constant `IMPORTED_HELPER_KINDS` and its three kind values `decodes`, `bytes` and
`text-only`.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S3
- `memory/builds/dLinkedLibrary/build/`: S4's amendment line
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`: the Rollout re-render

### Alternatives rejected

- **Adding `read_blobs_at` and `read_text` to the spelling list.** It fixes two instances and leaves the
  next imported decoder unseen; S2's unclassified name closes the class.
- **Following each call into `tree_lib.py`'s source.** The walk would need a second module's import graph
  and would still miss a helper reached through a variable; one stated kind per helper is checkable.

## 5. Production-readiness checklist

- security — closes a reader decoding through a shared helper, which keeps a BOM or drops a non-UTF-8
  file's jobs while the walk reads clean; deny by default on an unclassified helper.
- perf / scale — one table lookup per call in the walked functions.
- error / empty / loading states — an unclassified helper exits non-zero naming it and its caller.
- observability — the walk names the helper, its kind and the calling reader.
- risks — a helper whose kind is misstated passes; the table is one reviewed constant beside the walk.
- testing — AC1 to AC4 by the fixture, a scratch copy and a ledger grep.
- migration — none: the walk runs at fixture time.
- user docs — none under `help/`: the fixture is a developer surface.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs its structural check, it
  names each of S3's first three planted readers as a decode and the fourth as `unclassified unfenced`,
  and over the real module prints no decode outside `ci_lines` and no unclassified name.
  Red when: a `read_blobs_at` call without `raw=True` or a `read_text` call passes the walk.
- **AC2** — When a scratch copy of `adopt_program.py` whose GitLab reader takes its text from
  `read_blobs_at` without `raw` runs the same check by `python -I`, it exits non-zero naming that reader.
  Red when: the walk prints no decode over a reader decoding in `tree_lib`.
- **AC3** — When a scratch copy that imports a new helper from `tree_lib` and calls it inside a walked
  reader, with no row in `IMPORTED_HELPER_KINDS`, runs the check, it exits non-zero printing
  `unclassified` and the helper's name.
  Red when: an imported helper the table does not classify passes as no decode.
- **AC4** — When `grep 'TOOL-dLinkedLibrary-100'` runs over 96's acceptance ledger, it prints the line
  naming `IMPORTED_HELPER_KINDS` as the walk's reach outside `adopt_program.py`.
  Red when: 96's ledger certifies a walk bounded to one module.

## 7. Gates

`codebase-map coverage + freshness` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 · the structural check's three `tree_lib` decoding plants and its unclassified-helper plant, the failing case staged by a reader calling `read_blobs_at` without `raw` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 27 (HIGH, item
  H4).

## 10. Reuse audit

The seam extended is 96 S6's walk in `tools/memory-tree/adopt_program.py`, with `tree_lib.py`'s own
helpers classified rather than re-implemented. `python tools/codebase-map/reuse_lookup.py "classify an
imported helper as a decoding reader"` ranked `read`, `read_text`, `read_conf` and `read_journal`; each is
a reader, none a classifier of readers, so no existing seam fits beyond the walk being extended.

Recall terms used: `python tools/memory-recall/query.py "how does the census walk prove no decode outside ci_lines" --terms "census ci_lines decode walk read_blobs_at raw tree_lib helper imported deny-by-default structural"`
```

### task:reuse

<!-- gov:fact key=cmd:cdbbb95b2dd4:e407e2ab6c58 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-100

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@a0fd1eec32b7 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:c7b17cad8723:e407e2ab6c58 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-100

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-1-prompt-writer.md]
