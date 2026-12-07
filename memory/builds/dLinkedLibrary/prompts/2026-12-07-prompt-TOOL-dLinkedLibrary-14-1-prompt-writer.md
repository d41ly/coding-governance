**Serves:** log TOOL-dLinkedLibrary-14
**Caused-by:** TOOL-dLinkedLibrary-14

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-14

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-14 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md role-sha=05124eca6a8e task-sha=b082853aa002 -->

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
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-14`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:3da62df0020e class=claimed -->

Re-align unit 14's spec to the run branch's head per its alignment brief, items R1 to R7, so its build pass can build it as written.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:4d4650c7a99c class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-14`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md` (rev-4) to rev-5 so its build pass
can build it as written against the tree at the run branch's head. Since its rev-4, `TOOL-dLinkedLibrary-2`,
`TOOL-dLinkedLibrary-4`, `TOOL-dLinkedLibrary-11` and `TOOL-dLinkedLibrary-17` closed, and `TOOL-dLinkedLibrary-21`
(rev-5, building now) fixed the record state this unit reads. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
- **R1 — unit 21's contract.** `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-5)
  S5 appends `none:<ext>` entries to the header's `languages` cell, read back as `code_meta`'s `languages`; there is no
  separate per-language extractor key. Restate this unit's Edges bullet, its S6 and every criterion that reads that
  state to the `none:<ext>` spelling, and cite unit 21's S5 rather than restating its mechanism.
- **R2 — the record as landed.** Re-read `tools/playbook/code_record.py#CodeRecord`, `#parse_code_record`,
  `#derive_code_record` and the `degraded` path, and restate every precondition that reads a row shape, a header
  cell or a function name to what exists, cited by full path and symbol.
- **R3 — positional cites.** Every bare `path:line` in the spec (`tools/drift-audit/drift_report.py`,
  `tools/codebase-map/map_lib.py`, `tools/branch-reconcile/branch_reconcile.py`, the research record, and any
  fixture or expected-output string such as `a.py:4`) is re-spelled as a path with a symbol or a section, or
  blob-pinned; an expected output that must print a line spells it through a formatter. Spell a section sign before
  a digit by name.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop each Files touched note that exists only to move one, and a path left with no other change.
- **R5 — the help page and usage rows.** `help/code.md` is new: a command it shows in a fence or code span needs a
  `[[usage]]` verb row in `tools/govkit/usage.toml` and one anchor with the fingerprint
  `py -3.15 tools/govkit/docs_leg.py --fingerprints` prints; anchor no `policy:` key or `script:` verb another page
  under `help/` already anchors (`tools/govkit/docs_leg.py#read_docs_state` refuses TWICE). Name `tools/govkit/usage.toml`
  in Files touched if a row is owed.
- **R6 — shared primitives.** `tools/lib/grep_words.py` and its `tools/lib/resolve-python.test.sh` row: re-read that
  suite's populations and say whether its scan picks the row up or the file needs editing. Check every Files touched
  path against the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's re-stamp,
  named in Files touched with nothing else.
- **R7 — generated outputs.** `memory/map/generated/symbols.json` is admitted to a pass undeclared: keep it out of
  Files touched, saying the pass runs its generator and stages what it rewrites. Declare no generated index together
  with its generator (`tools/unattended/unattended.sh#verb_dispatch`, check 49).
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Re-derive the section 7 leg line
  from the paths left. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
- Unit 14 is at rev-5 with every item folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-14` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md@c3f160558392 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 14.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md@99377f4a44ff class=claimed -->

````
# TOOL-dLinkedLibrary-14 — the code reader: `gov map code`, and `gov code show`, `callers`, `tests` and `where`, `git grep` its floor

**Status:** DEFERRED · rev-4 · 2026-10-28 · node d · Tier-2 · base 5fede642 · streams tooling · order 17 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0251@23b8b8e1 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-14-deviation-141.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-14-deviation-141.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-14-deviation-142.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-14-deviation-142.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

The core `code` record holds every definition, range, call and test edge, and nothing reads it for
an agent: the research's spec writer made 80 code lookups and its builder 45, each a text search or
a file read (research-code-orientation.md:79-92, night pass point 3). This unit gives the record its
readers: `gov map code`, the level-1 view of the code namespace by kit, and `gov code show`,
`callers`, `tests` and `where`, the level-2 views of one definition, with `git grep` the engine of
`where` and the floor every other verb falls back to for a language with no extractor. No level-0
map exists at HEAD: TOOL-dTotalRecall-14 is DEFERRED on TOOL-dTotalRecall-17's `lose` verdict, so
`gov map code` is carried by `gov_code.py map` alone (§8 F1's `lose` branch).

## 2. Scope (IN)

The record is TOOL-dTotalRecall-8's, landed in the playbook kit:
`tools/playbook/code_record.py#derive_code_record` (`root`, `tree="HEAD"`, a keyword `ceiling`)
returns a `CodeRecord` (`tools/playbook/code_record.py#CodeRecord`), and this unit reads its
attributes: `code_row`, one `(path, key, kind, name, line, end_line, hash)` per definition;
`code_file`, one `(path, blob, lang, kit, test, skipped)` per tracked path; `code_edge`, one
`(src, dst, type, line)` per edge (types `calls`, `tests`, `mention`, `invokes`, `registers`); and
`code_meta`, a dict of `extractors`, `languages`, `ambiguous` and `degraded`. The stored tables are
`code_facts` and `code_tree` (`tools/playbook/code_record.py#TABLES`), opened by that module alone.
The same module's `neighbourhood <path>…` verb (TOOL-dTotalRecall-8 S14,
`tools/playbook/code_record.py#print_neighbourhood`) already prints def, caller, callee, test and
sibling rows seeded by a path; this unit's verbs are seeded by one definition.
`tools/memory-tree/kit.toml` declares `requires = []`, so a memory-tree module reaches the record's
module only under that descriptor's `requires_if` row for `playbook-render`, the kit
`tools/playbook/` ships, found at call time by the inline `resolve_kit_dir` block as
`tools/memory-tree/record_find.py#load_tag_index` reaches `tag_index.py`: the reader's kit is §8 F3,
open. TOOL-dTotalRecall-14 is DEFERRED on
TOOL-dTotalRecall-17's `lose` verdict
(`memory/builds/dTotalRecall/build/2026-11-23-build-TOOL-dTotalRecall-17-map-replay-verdict.md`), so
no `gov_map.py` exists, `tools/playbook/tag_index.py#REGISTRY_FIELDS` holds no `map` field, and
`tools/playbook/namespaces.toml` registers no `code` namespace. This unit re-specs none of them.

- **S1** — The reader, `tools/memory-tree/gov_code.py`, standing in for `gov code` (shared interface
  I17); its kit is the path §8 F3 settles before the unit is dispatched. Every verb reads the record through
  `derive_code_record` at HEAD's tree, never through SQL of its own, and resolves a target as §4
  "Targets" says. Exit 0 when it prints a finding, 1 printing `none — <target>` when the record
  holds nothing for it, 2 on a refusal (no record, a malformed target, an ambiguous target for a verb
  that needs one). Observed by AC1 to AC5.
- **S2** — `gov_code.py show <target>`: one line per definition the target resolves to,
  `<key> · <kind> · <path>:<line>-<end_line> · hash <first 8 hex>`, a file target listing every
  definition of that file in line order. Observed by AC1.
- **S3** — `gov_code.py callers <target>`: one `calls — <src key> · <path>:<line>` line per `calls`
  edge whose `dst` is the target's key, then one `mentions — <path>:<line> · <call text>` line per
  `mention` edge whose call text ends in the target's last name segment, the two kept apart because a
  mention is unresolved. Observed by AC2.
- **S4** — `gov_code.py tests <target>`: one `tests — <test path>:<line> · <src key>` line per
  `tests` edge into the target's key. Observed by AC3.
- **S5** — `gov_code.py where <word> [-- <pathspec>…]`: one `<path> · <n>` line per tracked file
  holding the word as a whole word, `<n>` its matches, from one call of `grep_words` (S7). It reads no
  record, so it answers for every language and for the population hunts no record answers.
  Observed by AC4.
- **S6** — The floor. When `code_meta`'s `degraded` is set, `show`, `callers` and `tests` print
  `degraded — <reason> · gov code where <name>` and then `where`'s lines for the target's last name
  segment; when the target's file is one whose language `code_meta`'s `languages` lists with the
  extractor `none` (TOOL-dLinkedLibrary-21 S5), they print `not extracted for <language> · gov code
  where <name>` and the same lines. The floor exits 0 when `where` finds the word and 1 when it does
  not. Observed by AC5.
- **S7** — The `git grep` primitive, `grep_words(root, words, pathspecs)`, lifted at its second
  instance from `build_open_asks_cited_by_product_source` (`tools/drift-audit/drift_report.py@aae681c7:2119`):
  one `git -C <root> grep -o -z -w -F -f - -- <pathspecs>` call with the words on stdin, returning
  `(hits, None)` with `hits` mapping each matched word to `{path: count}`, `({}, None)` on git's
  exit 1, and `(None, <git's last stderr line>)` on any exit above 1. Its canonical block
  `# >>> grep_words_py` … `# <<< grep_words_py` sits in `tools/lib/grep_words.py`; `gov_code.py`
  and `drift_report.py` each carry it inline under a new `PARITY_ROWS` row `grep_words_py` of
  `tools/lib/resolve-python.test.sh`, and drift's signal calls its copy with its verdict unchanged.
  Observed by AC4 and AC7.
- **S8** — `gov map code`. `render_code_map(record, kit=None)` in `gov_code.py` renders the code
  namespace at level 1: with no kit, one line per kit, `- code.<kit> — <files> files ·
  <definitions> definitions · gov map code.<kit>`; with a kit, one line per definition of that kit,
  `- <key> · <inbound calls> calls, <tests> tests`. It prints through `gov_code.py map [<kit>]` and
  through nothing else: §8 F1's `lose` branch is the fact at HEAD, so this unit builds no
  `gov_map.py code` form, no namespace-row `map` or `render` field and no `code` namespace row, and
  the pass records the `gov map code` spelling carried by `gov_code.py map` alone as a deviation from
  cl-dClosedLoop-0251, as F1 says. Observed by AC6.
- **S9** — The fixture, `python gov_code.py --fixture --plant <case>`, its plants run together by
  `gov_code.py --selftest`: a scratch repository holding
  `a.py` (a function `f`, a class `Base` with a method `g`), `b.py` calling `f` and, through `eval`,
  `h`, `test_a.py` calling `f`, `x.go` defining `Run` under `memory.code-languages: builtin`, and a
  kit directory holding a `kit.toml`, its record derived by `code_record.py`. The plants are §6's.
  Observed by AC1 to AC6.
- **S10** — The page `help/code.md`: the five verbs, their line grammar, the floor and when it fires,
  and `gov_code.py map`; linked from `help/README.md` and from `help/code-languages.md`
  (TOOL-dLinkedLibrary-21 S8). Observed by AC8.

## 3. Non-goals (OUT)

- The `code` record, its derivation, freshness and bounds: TOOL-dTotalRecall-8's.
- The level-0 map, its counted `code` line, its budget and its cache: TOOL-dTotalRecall-14's,
  DEFERRED and unbuilt at HEAD; this unit renders level 1 and level 2 only.
- A purpose on `show`'s line: TOOL-dLinkedLibrary-15 adds it.
- The per-item `code` slot and `memory.code-budget`: dBoundRoles'; TOOL-dLinkedLibrary-16 renders a
  slot for its replay only.
- Ranking `where`'s hits or reading a regular expression: `-F -w` over literal words is the floor
  the research measured (research-code-orientation.md:62), and a pattern search stays the shell's.
- A `gov` command: no `gov` CLI exists at base, and each `gov_*.py` stand-in is the form a later
  front door dispatches to.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-21` — `degraded`, with the per-language extractor `none`: the two record states in which S6 prints the floor and runs `where`
- **hands-off** `TOOL-dLinkedLibrary-15` — `gov_code.py`, whose `show` line gains the definition's purpose and its pending state
- **hands-off** `TOOL-dLinkedLibrary-16` — `gov_code.py`, its `derive_callers`, `derive_callees` and `derive_tests`, from which the replay's slot is rendered
- **hands-off** `TOOL-dLinkedLibrary-2` — `gov_code.py`, whose `callers` verb gives the house index each listed symbol's caller files
- **consumes-from** external — TOOL-dTotalRecall-8 S2 to S7 and S9, the record, landed in the playbook kit as `tools/playbook/code_record.py`; nothing of TOOL-dTotalRecall-14, which is DEFERRED on the `lose` verdict
- **hands-off** `TOOL-dLinkedLibrary-46` — `code record selftest`, the leg that runs `gov_code.py --selftest`; this unit's ledger names it for the arm line (id 49)
- **hands-off** `TOOL-dLinkedLibrary-52` — `grep_words` and `show`, which unit 52 guards (ids 71, 72)

## 4. Design

### Evidence

- No code reader exists at base: `symbols.json` holds id, kind and file only
  (`tools/codebase-map/map_lib.py@ab4fc2c3:1599-1625`), and `python_symbols` (`map_lib.py:318`) reads public
  module-level names; no caller index is committed (scout C, verified at base).
- The batched donor `tools/drift-audit/drift_report.py@aae681c7:2119` runs `git grep -o -z -w -F -f -` with
  the ids on stdin, reads exit 1 as no match and anything above it as git failing (`:2117-2126`),
  verified at base. Two other `git grep` calls, `tools/codebase-map/map_lib.py@ab4fc2c3:878` (an `-E`
  marker scan) and `tools/branch-reconcile/branch_reconcile.py@68954291:488` (`-F -h` over one row at a ref),
  answer other questions and stay as they are.
- The research's verdict on candidate C: it "loses as the caller source" (`main`: 180 files against
  5 resolved callers) and "survives as the floor": 14 of the builder's 56 lookups were searches no
  map answers (research-code-orientation.md:91-92).

### Targets

| Target | Resolves to |
|---|---|
| `<path>::<qualified name>` | that definition key |
| `<path>` | every definition of that file, for `show`; a refusal for `callers` and `tests` |
| a bare name | every key whose last segment equals it; `callers` and `tests` refuse two or more, listing them |

### The lines

```
show       a.py::Base.g · method · a.py:4-6 · hash 3f9c2a71
callers    calls — b.py::main · b.py:7
           mentions — b.py:9 · h
tests      tests — test_a.py:3 · test_a.py::test_f
where      a.py · 2
floor      not extracted for go · gov code where Run
map        - code.memory-tree — 41 files · 612 definitions · gov map code.memory-tree
map <kit>  - tools/memory-tree/gov_code.py::show · 1 calls, 1 tests
```

### Inventory

Minted: `tools/memory-tree/gov_code.py` with `resolve_target`, `derive_callers`, `derive_callees`,
`derive_tests`, `render_code_map` and the verbs `show`, `callers`, `tests`, `where`, `map`;
`tools/lib/grep_words.py`, the block `grep_words_py` and its `PARITY_ROWS` row; `help/code.md`. Naming cells: each function asked of the lexicon's `--suggest` under
`--as py.function` at the pass.

### Migration

None. The reader is new, and drift's signal keeps its output.

### Rollout

Live at landing wherever the `code` record is built; with no record, every verb but `where` refuses
naming `code_record.py`.

### Files touched (estimate)

- `tools/memory-tree/gov_code.py` (new)
- `tools/lib/grep_words.py` (new)
- `tools/lib/resolve-python.test.sh`: the `grep_words_py` row
- `tools/drift-audit/drift_report.py`: the inline copy, the call, `KIT_DRIFT_AUDIT_VERSION` moved
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION` moved
- `tools/memory-tree/README.md`
- `help/code.md` (new)
- `help/README.md`

### Alternatives rejected

- **A SQL reader of the index in `gov_code.py`.** A second reader of TOOL-dTotalRecall-8's tables
  beside `derive_code_record` is the copy the charter's `[reuse]` rule refuses.
- **`where` over `grep -r` or Python's own walk.** `git grep` reads only tracked files, honours the
  index, and is the engine the clause names.
- **`gov map code` rendered only by `gov_map.py`.** TOOL-dTotalRecall-17's verdict is `lose` and
  TOOL-dTotalRecall-14 is DEFERRED on it, so no `gov_map.py` exists and the level-1 view would not
  exist either (§8 F1).

## 5. Production-readiness checklist

- security — read-only: the verbs read the record and run `git grep` with fixed flags, the words on
  stdin and the pathspecs after `--`, so no target reaches git as an option.
- perf / scale — one record read per verb from the cache; `where` is one `git grep`, 97 to 113 ms per
  query on gov's tree (research-code-orientation.md:62, PINNED 2026-10-18).
- error / empty / loading states — `none — <target>` on an empty answer, a refusal naming the
  missing record or the ambiguous candidates, and the floor when the record cannot answer.
- observability — the floor names why it fired; `where` prints counts per file.
- risks — a bare name shared by many definitions makes `callers` refuse; the refusal lists the keys
  to pass instead.
- testing — the plants of S9 and the parity row.
- migration — none.
- user docs — `help/code.md`, S10.

## 6. Acceptance criteria

- **AC1** — When `python gov_code.py --fixture --plant show` runs `show a.py::Base.g`, `show g` and
  `show a.py`, the first two print the one line `a.py::Base.g · method · a.py:<line>-<end> · hash
  <8 hex>` and the third prints `a.py::f` then `a.py::Base` then `a.py::Base.g`.
  Red when: a method is not found by its bare name, or a file target lists out of line order.
- **AC2** — When the plant `callers` runs `callers f`, it prints a `calls — b.py::<caller>` line and
  a `calls — test_a.py::test_f` line, and `callers h` prints only a `mentions —` line.
  Red when: an `eval` call is printed as a `calls —` line, or a resolved call is missing.
- **AC3** — When the plant `tests` runs `tests f` and `tests Base.g`, the first prints one
  `tests — test_a.py:<line>` line and the second prints `none — Base.g` and exits 1.
  Red when: a definition no test calls is reported tested.
- **AC4** — When the plant `where` runs `where f`, it prints `a.py`, `b.py` and `test_a.py` each with
  its count; and when `python drift_report.py --json` runs at the pass tip and at the pass base, the
  `open_asks_cited_by_product_source` signal's `value`, `of` and `detail` are equal in the two.
  Red when: a non-word match is counted, a git failure reads as no match, or drift's signal moves.
- **AC5** — When the plant `floor` runs `show x.go::Run`, it prints `not extracted for go · gov code
  where Run` and `x.go · 1`; with the record's `degraded` set by `code_record.py --ceiling 0.01`,
  `callers f` prints `degraded — time ceiling · gov code where f` and `where`'s lines.
  Red when: an unextracted file or a degraded record answers `none` without running `where`.
- **AC6** — When the plant `map` runs `gov_code.py map` and `gov_code.py map <kit>`, the first prints
  one `- code.<kit> —` line per kit with its file and definition counts and the second one line per
  definition of that kit, the kit's definition count on the first equal to the number of lines the
  second prints.
  Red when: a kit's count differs from its own listing, or a definition is listed under a kit that
  does not hold its file.
- **AC7** — When the `grep_words_py` block, from its opening marker line to its closing one, is cut
  from `grep_words.py`, `gov_code.py` and `drift_report.py` and the three cuts are compared with
  `cmp`, they are byte-identical, and a `grep -n "^grep_words_py|"` over the resolver suite finds the
  block's row in its `PARITY_ROWS` table.
  Red when: a copy differs from the canonical, or no parity row holds the block.
- **AC8** — When `grep -n "gov code where" code.md` runs over the help page, it finds the floor's
  section beside the five verbs, and `grep -n "code.md" README.md` over `help/` finds the link.
  Red when: the page omits a verb or the floor.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit epoch (shipped bytes move, the version moves)` · `drift-audit selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `govkit acceptance matrix` · `playbook render selftest` · `policy fixtures` · `branch-guard self-test`

New arm: tools/memory-tree/gov_code.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · `gov_code.py --selftest`, run under TOOL-dLinkedLibrary-46's `code record selftest` leg by its aggregate `code_record.py --selftest`, its failing case staged by a `callers` that reads `mention` edges as `calls` · none
New arm: tools/lib/resolve-python.test.sh · covers AC7 · the `grep_words_py` `PARITY_ROWS` row, staged by one byte changed in drift's copy · that suite's assertion count, raised by the row

## 8. Open questions

- **F1 — Where does `gov map code`'s render live, when `gov_map.py` is built only on a won replay?**
  TOOL-dTotalRecall-14 S1 holds the map renderer unbuilt on TOOL-dTotalRecall-17's `lose`. Options:
  (a) the level-1 code render in `gov_map.py`, absent on a loss; (b) the render in `gov_code.py` as
  `render_code_map`, printed by `gov_code.py map`, with `gov_map.py code` calling it through the
  namespace row's declared `render` when the map is built; (c) a second renderer in each file. (c)
  is two renders of one view. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the most
  feature-rich survivor: the clause's level-1 view exists under either verdict, and `gov map code`
  prints it wherever `gov map` exists; I17 is refined to name `gov_code.py map` as the render and
  `gov_map.py code` as its map-side form. On a `lose`, the pass records the `gov map code` spelling
  carried by `gov_code.py map` alone as a deviation from cl-dClosedLoop-0251. widens: none · relaxes: none
- **F2 — `grep_words`: extract a primitive, or call `git grep` inline again?** Options: (a) inline in
  `gov_code.py`, a second copy of drift's batched call; (b) extract the canonical block at this, its
  second instance, carried inline by both kits under a parity row; (c) import drift's function across
  kits. (a) is the copy the charter's `[reuse]` rule refuses at a second instance; (c) crosses a kit
  boundary a copy-installed adopter cannot follow. RESOLVED (agent, 2026-10-26, delegated): (b),
  rung 3, the `PARITY_ROWS` pattern of TOOL-dTotalRecall-8 S5. widens: none · relaxes: none
- **F3 — Which kit homes `gov_code.py`, now that the record landed in the playbook kit?** S1 wrote
  the reader into the memory-tree kit beside a memory-tree `code_record.py`. The record's module is
  `tools/playbook/code_record.py`, and `tools/memory-tree/kit.toml` declares `requires = []`, so a
  memory-tree module imports `derive_code_record` only under that descriptor's `requires_if` row for
  `playbook-render` (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 18).
  Options: (a) `tools/playbook/gov_code.py`, importing `code_record` in process, with Files touched,
  the kit version line and the arm's suite re-pointed at the playbook kit; (b) the memory-tree path
  kept, reading `code_record.py --dump` as a process, which carries no call line and so needs a
  second resolver of `code_edge` or a new dump form on the parent; (c) no separate reader, the landed
  `neighbourhood` verb widened to take a definition seed; (d) the memory-tree path kept, importing
  `code_record` in process under the existing `requires_if` row, its `why` widened, as
  `tools/memory-tree/record_find.py#load_tag_index` imports `tag_index`. Recommendation: (a): one
  reader of the record text, the edge direction `tools/playbook/kit.toml` already declares (its
  `requires` names memory-tree), and S3's `mentions —` lines, which `neighbourhood` does not print,
  stay in reach; (d) is the runner-up, one reader too, at the cost of a second in-process read
  against that direction.
  TOOL-dLinkedLibrary-15, TOOL-dLinkedLibrary-16, TOOL-dLinkedLibrary-17 and TOOL-dLinkedLibrary-46
  read the record through the home this fork picks. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (d) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 14, night pass point 3 items 4 and 6,
  research-code-orientation.md:85-112, TOOL-dTotalRecall-8 and TOOL-dTotalRecall-14, and scout C's
  row for cl-0251.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-46, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · §7 arm line · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 43: the arm names
  TOOL-dLinkedLibrary-46's `code record selftest` leg, since TOOL-dTotalRecall-8 S13's `code record` leg
  runs `code_record.py --check` and no selftest.
- rev-4 · 2026-12-03 · §1 · §2 preamble, S1, S6, S8, S10 · §3 Edges · §4 Inventory, Files touched, Alternatives rejected · §6 AC6 · §7 · §8 F3 added, open · §10 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the record is restated as built, `tools/playbook/code_record.py#derive_code_record` returning a `CodeRecord` with its row shapes, and the reader's kit is the open fork F3, its option (d) the in-process read under memory-tree's existing `requires_if` row for `playbook-render`; S8 and AC6 take F1's `lose` route, `gov_code.py map` alone, with `gov_map.py`, the `render` field and the `code` namespace row out of Files touched, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 18 and 19.

## 10. Reuse audit

The seams extended: TOOL-dTotalRecall-8's `tools/playbook/code_record.py#derive_code_record` and the
`CodeRecord` it returns, the one record this reader reads; and drift-audit's batched `git grep` at `tools/drift-audit/drift_report.py@aae681c7:2119`,
extracted as `grep_words` at its second instance. `python tools/codebase-map/reuse_lookup.py "find
callers tests and definition of a symbol with git grep word search fallback"` ranked name stems
(`git`, `search`, `run_git`, `read_git_output`, `python_symbols`, `render_symbols_json`); none reads
callers or tests, so no existing seam fits the verbs themselves, and `python_symbols`
(`tools/codebase-map/map_lib.py@ab4fc2c3:318`) reads public module-level names only. Scout C's lines agreed
with source at base (`drift_report.py:2119`, `map_lib.py:878`, `branch_reconcile.py:488`); its
"`gov map code` is `gov_map.py code`, not a new script" is refined by §8 F1, since `gov_map.py` is
unbuilt on the `lose` verdict. The recall query returned scout C's rows and the walk record, nothing that reads the
record's edges.

Recall terms used: `python tools/memory-recall/query.py "how does an agent find the callers tests and definition of a code symbol" --terms "gov code show callers tests where git grep floor code record definition key degraded night pass"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@978eb0bcec15 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@978eb0bcec15 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md]
