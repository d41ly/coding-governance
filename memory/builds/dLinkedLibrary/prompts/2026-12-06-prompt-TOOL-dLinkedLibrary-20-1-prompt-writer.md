**Serves:** log TOOL-dLinkedLibrary-20
**Caused-by:** TOOL-dLinkedLibrary-20

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-20

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-20 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-1-prompt-writer.md role-sha=05124eca6a8e task-sha=6b509033f44d -->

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
- unit: TOOL-dLinkedLibrary-19 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-20`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:6e9c719870b1 class=claimed -->

Revise unit 20 to rev-4 against the tree: restate its selector scope over the feature members unit 19 now derives from dossier headers, decide whether the feature row's stale source text is corrected beside its role, and re-verify each precondition by symbol.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:a2ffb9c0a21b class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-19 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-20`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-20.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at `2412059c1`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
§8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
- **R1 — the members now exist.** TOOL-dLinkedLibrary-19 is CLOSED: `tools/playbook/record_extract.py#extract_feature`
  reads each dossier header under `memory/map/features/` as the member `feature.<stem>`, beside the `gov:feature`
  anchors, so the `feature` namespace holds one member per dossier plus the fixture anchor `feature.uploader`
  (unit 19's AC3). Re-state S2 to S4 and the acceptance criteria against those members as they now are, and say
  what the fixture's dossier-header plant reads through, now that a header becomes a member.
- **R2 — the row's `source` text.** The `feature` row of `tools/playbook/namespaces.toml` still reads "each
  feature-tag anchor of tracked code outside Markdown", which unit 19's second source makes untrue (its builder's
  return named it, outside unit 19's Files touched). S1 already edits that row: decide whether this unit corrects
  `source` beside `role`, and if so add it to S1 and Files touched.
- **R3 — the preconditions.** Re-verify that each precondition §2 names (the registry, `gov_tag.py`'s fixture, the
  `selects` class, the joins, unit selection, the site adapters, the bundle) has landed, by symbol; one that has
  not is a divergence to state, not to build around.
- Re-verify every other claim the spec makes about current code at `2412059c1` and cite it as `path#symbol`, or
  blob-pinned where no symbol fits; a claim that no longer holds is an R item of its own, named in §9.
- List the items and this brief in the §9 rev-4 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
- Unit 20 is at rev-4 with every item folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-20` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md@e78509f8da15 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 20.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-20.md@cbe153fcaa11 class=claimed -->

````
# TOOL-dLinkedLibrary-20 — the `feature` namespace armed as an instruction selector

**Status:** DEFERRED · rev-3 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 11 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0257@ac01a5f8 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-20-deviation-201.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-20-deviation-201.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-alignment-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

An instruction cannot be scoped to a feature today: the night pass asked "Can an instruction be
scoped to a feature?" and the owner answered "Yes, a selector (Recommended)" (NP-13,
`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md:533`, `:661`), so
"pulling a feature's tag brings its instructions with its regions" (the same record, point 4 item 5).
This unit arms the `feature` namespace as an instruction selector when it registers: its registry
row carries `role = "selects"`, so an instruction unit scoped to `feature.<name>` is selected, typed
as an `instructs` edge and listed in that feature's bundle, and a feature no unit selects stays legal.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each DEFERRED at base `5fede642` and landed before
this build run: the registry `tools/playbook/namespaces.toml` and its row shape
(PLAY-dOrderedCharter-19 S2), the resolver and fixture `tools/playbook/gov_tag.py`
(PLAY-dOrderedCharter-19 S6, S13), the edge registry's `selects` class (PLAY-dOrderedCharter-24 S4,
S6), the joins (PLAY-dOrderedCharter-10 S4), unit selection (PLAY-dOrderedCharter-9 S4), the site
adapters (PLAY-dOrderedCharter-28 S5), the bundle (PLAY-dOrderedCharter-25 S1, S7) and the `feature`
row with `extract_feature` (TOOL-dTotalRecall-9 S1). The members are the `feature.<name>` tags
TOOL-dLinkedLibrary-19 derives from each dossier header.

- **S1** — The row's role. The `feature` row of `tools/playbook/namespaces.toml`, which
  TOOL-dTotalRecall-9 S1 registers, carries `role = "selects"`. Where the landed row already reads
  `selects`, the pass leaves the row unchanged and says so in its commit's `Decided:` trailer; where
  it reads `describes`, the pass sets `selects` and changes no other field. No second `feature` row is
  written. Observed by AC1 and AC2.
- **S2** — The selection reaches every existing reader with no edit to any of them. An instruction
  unit whose scope names `feature.<name>` is: a legal `instructs=feature.<name>` edge, since
  PLAY-dOrderedCharter-24 S6 opens `instructs` to every `selects` row; read into that edge by the
  instruction-unit site adapter of PLAY-dOrderedCharter-28 S5; returned by
  `derive_unit_selection(units, "feature.<name>")` (PLAY-dOrderedCharter-9 S4); and listed under
  instructions by `gov_tag.py bundle feature.<name>` (PLAY-dOrderedCharter-25 S1). The pass edits none
  of `edges.toml`, `edge_grammar.py`, `instruction_units.py` or the bundle. Observed by AC2 and AC3.
- **S3** — A feature no unit selects stays legal. The dead-selector arm of PLAY-dOrderedCharter-10
  S4 stays named to `reader` and `practice`, as TOOL-dDeclaredLoop-18 §4 keeps it for `step` and
  `item`: a declared `feature` member no unit selects is printed among the unused members, never red,
  and a `feature.<name>` a unit's scope names that no extractor declares stays red through that join's
  cited-but-undeclared half (§8 F2). Observed by AC4.
- **S4** — The plants, on PLAY-dOrderedCharter-19 S13's `gov_tag.py --fixture --plant <case>`, each
  a scratch registry holding a `feature` row, a dossier header or `gov:feature` anchor declaring
  `feature.alpha`, and one instruction unit:
  `feature-selects` (the row `selects`, the unit scoped to `feature.alpha`),
  `feature-describes` (the same with the row flipped to `describes`),
  `feature-unselected` (a second declared member `feature.beta` no unit selects) and
  `feature-undeclared` (the unit scoped to `feature.gamma`, which nothing declares).
  Observed by AC2 to AC5.
- **S5** — `tools/playbook/README.md`'s line naming the build that arms each later namespace
  (PLAY-dOrderedCharter-10 S5) names dTotalRecall as registering `feature` and dLinkedLibrary as
  arming it as a selector, with this unit's id. Observed by AC6.

## 3. Non-goals (OUT)

- The `feature` row itself, its `source` and `extractor`, and `extract_feature`: TOOL-dTotalRecall-9
  S1's. This unit sets one field of that row.
- The feature members: the dossier header as the node is TOOL-dLinkedLibrary-19's, and `gov:feature`
  anchors are TOOL-dLinkedLibrary-4's.
- Writing any instruction unit scoped to a feature. A reuse entry is a level-3 instruction unit
  (TOOL-dLinkedLibrary-1); whether its scope names `feature.<name>` is that unit's to say, and every
  unit written later is data this arming admits.
- The edge registry, the grammar, the join factory, the selection, the bundle and the resolver: their
  units' (S2's preconditions), called and never re-specced.
- A feature binding join beside `check_role_bindings` (TOOL-dBoundRoles-14 S5): that join binds a
  role's `rules:` to the units naming it, and a feature carries no field a unit's scope must agree with,
  so a third join would grade nothing the cited-but-undeclared half does not.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-19` — `feature.<name>`, the members derived from each dossier header that a unit scoped to a feature selects; without them `feature-selects` has no real member to name
- **consumes-from** external — dTotalRecall's `feature` row and `extract_feature` (TOOL-dTotalRecall-9 S1); dOrderedCharter's registry, resolver, fixture, `selects` class, joins, selection, site adapters and bundle (PLAY-dOrderedCharter-19, -24, -10, -9, -28, -25)
- **hands-off** external — the ask of §8 F1, that TOOL-dTotalRecall-9 S1 spells `role = "selects"` on the row it registers

## 4. Design

### Evidence

- No `tools/playbook/namespaces.toml`, `gov_tag.py`, `edge_grammar.py` or `edges.toml` exists at base
  (`ls tools/playbook/` lists `README.md`, `adopt-playbook.sh`, `fleet.toml`, `kit.toml`,
  `render_playbook.py`); every reader this unit relies on is specced and unbuilt.
- PLAY-dOrderedCharter-19 S2's row shape names `role` (`selects` or `describes`); its own `doc` row
  reads `describes`.
- PLAY-dOrderedCharter-24 S6 and AC6 already plant `feature` with `role = "selects"` admitting
  `instructs=feature.x` with `edges.toml` unchanged, and `describes` refusing it.
- PLAY-dOrderedCharter-25 §3 says "`feature` as a selector and its namespace: dTotalRecall registers
  it (NP-13)", and the night pass point 4 item 5 says "armed by dTotalRecall when it registers the
  namespace"; v2's chain row moved the arming clause to this build (`cl-dClosedLoop-0257`).
- TOOL-dTotalRecall-9 S1 registers the `feature` row and names no `role` value: scout C's
  disagreement at `memory/builds/dLinkedLibrary/build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md:36`.
- Five later selectors already exist in specs beside `reader` and `practice`: `role`
  (TOOL-dBoundRoles-14), `step` and `item` (TOOL-dDeclaredLoop-18), `leg` and `pack`
  (TOOL-dWitnessedBar-12). None widens the dead-selector arm, and TOOL-dDeclaredLoop-18 §4 states why
  for its two: "a step or item no unit selects is printed, never red".

### The row after this unit

```toml
# tools/playbook/namespaces.toml — the row TOOL-dTotalRecall-9 S1 writes; this unit owns `role` only
[[namespace]]
ns = "feature"
owner = "dTotalRecall"
extractor = "record_extract:extract_feature"
role = "selects"
```

The other fields, `source` among them, are dTotalRecall's as it lands them; the block shows only the
row's key, its owner and extractor as TOOL-dTotalRecall-9 S1 spells them, and the one field this unit
writes.

### What each reader does with it

| Reader | With `selects` | With `describes` |
|---|---|---|
| `edge_grammar.py`, the `instructs` row's `to = ["selects"]` | `instructs=feature.alpha` parses | refused, the target outside `to` |
| the instruction-unit site adapter | a scope tag `feature.alpha` becomes `instructs` | the same edge, then refused as above |
| `derive_unit_selection(units, "feature.alpha")` | returns the unit | returns the unit (it reads scope, not role) |
| `gov_tag.py bundle feature.alpha` | the unit under instructions | instructions read `searched-empty` |
| the cited-but-undeclared arm of PLAY-dOrderedCharter-10 S4 | `feature.gamma` red | the same |
| the dead-selector arm of PLAY-dOrderedCharter-10 S4 | `feature.beta` printed, exit 0 | printed, exit 0 |

The arming is therefore observable at two readers, the edge parser and the bundle; selection by scope
does not read `role`, which is why AC3 observes the bundle rather than the selection alone.

### Inventory

Minted: the four plant names of S4. No function, flag, file or key. Naming cells: none; the plant
names are fixture case names, which no lexicon cell grades.

### Migration

None. The row's other fields, every member and every instruction unit are unchanged; a unit written
before this pass that names `feature.<name>` was red as an `instructs` target and turns legal.

### Rollout

Live at landing. A repository with no instruction unit scoped to a feature sees no change in any
check's verdict.

### Files touched (estimate)

- `tools/playbook/namespaces.toml`: the `feature` row's `role` (S1)
- `tools/playbook/gov_tag.py`: the four plants of S4 in its fixture
- `tools/playbook/README.md`: S5's line

### Alternatives rejected

- **The dead-selector arm reading `role = "selects"` rows.** It would red every declared feature no
  unit selects, which at landing is every one of them (§8 F2).
- **A new `[[namespace]]` field naming whether unused members are red.** No reader asks for it beyond
  this arm, and it changes PLAY-dOrderedCharter-19 S2's row shape, a parent's contract.
- **Leaving the role to dTotalRecall alone.** The clause gives the arming to this build, and
  TOOL-dTotalRecall-9 names no value, so nothing would make the row `selects`.

## 5. Production-readiness checklist

- security — no new write path: one field of a tracked registry row, edited by the pass.
- perf / scale — none: the registry gains no row and the index no extractor.
- error / empty / loading states — a feature no unit selects is printed, never red; a scope naming an
  undeclared feature is red with its path and line, through the existing join.
- observability — `gov_tag.py check` names every unused selector member it prints.
- risks — a later build reading `role` to red unused members would red every feature; S3 and §8 F2
  record why the arm stays literal.
- testing — S4's four plants, red and green, on the parent's fixture.
- migration — none.
- user docs — N/A — the tag verbs' reference pages are rendered from their rows by
  PLAY-dOrderedCharter-37, and S5 updates the playbook kit's README line that names each namespace's
  arming build.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys, tomllib; print([r['role'] for r in tomllib.load(open(sys.argv[1], 'rb'))['namespace'] if r['ns'] == 'feature'])" namespaces.toml`
  runs in `tools/playbook` after the pass, it prints `['selects']`.
  Red when: the row reads `describes`, or a second `feature` row exists and two values print.
- **AC2** — When `python gov_tag.py --fixture --plant feature-selects` runs, `edge_grammar.py --parse`
  over the plant's instruction unit prints one `instructs` edge to `feature.alpha` and exits 0; under
  `--plant feature-describes` the same parse exits 1 naming `feature.alpha` and the `instructs` row's
  `to`.
  Red when: a descriptor `feature` row admits `instructs=feature.alpha`, or a selector row refuses it.
- **AC3** — When `python gov_tag.py --fixture --plant feature-selects` runs `gov_tag.py bundle
  feature.alpha`, the bundle lists the planted unit under instructions; under `--plant
  feature-describes` its instructions section reads `searched-empty`.
  Red when: the selector's unit is missing from its feature's bundle.
- **AC4** — When `python gov_tag.py --fixture --plant feature-unselected` runs `gov_tag.py check`, it
  exits 0 and prints `feature.beta` among the unused selector members.
  Red when: a declared feature no unit selects turns the check red.
- **AC5** — When `python gov_tag.py --fixture --plant feature-undeclared` runs `gov_tag.py check`, it
  exits 1 naming `feature.gamma` with the instruction unit's path and line.
  Red when: a unit scoped to a feature nothing declares passes.
- **AC6** — When `grep -n "feature" README.md` runs in `tools/playbook`, the line naming each later
  namespace's arming build names dTotalRecall for `feature` and `TOOL-dLinkedLibrary-20` for its
  selector.
  Red when: the README still names no build arming the `feature` selector.

## 7. Gates

The pass adds no leg: PLAY-dOrderedCharter-19's `tags` leg runs `gov_tag.py check` over the tree once
its build lands, and this unit's row value joins it as data. It is named here rather than on the leg
line because it does not exist at this spec's base.

`playbook render selftest` · `govkit acceptance matrix` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `policy fixtures`

New arm: tools/playbook/adopt-playbook.sh · covers AC2 AC3 AC4 AC5 · the playbook-render selftest runs `gov_tag.py --fixture` under each plant of S4, its failing case staged by `feature-describes` admitting the edge and `feature-undeclared` passing · none

## 8. Open questions

- **F1 — Who writes `role = "selects"` on the `feature` row?** Options: (a) this unit sets the field
  at its build pass where the landed row lacks it, and asks dTotalRecall to spell it in
  TOOL-dTotalRecall-9 S1 so the row is armed the moment it registers; (b) an ask alone, building
  nothing here; (c) this unit writes its own `feature` row. (b) leaves the clause unbuilt whenever
  dTotalRecall lands the row as `describes`, and (c) is a second row for one namespace, which
  PLAY-dOrderedCharter-19's registry refuses. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1:
  v2's chain row gives this build the arming (`cl-dClosedLoop-0257`), NP-13 settles the value, and
  PLAY-dOrderedCharter-24 S6 and -25 §3 already read the row as a selector; the parent spec is never
  edited here, so the ask goes to dTotalRecall for the main loop to file: target build dTotalRecall,
  accept TOOL-dTotalRecall-9 S1's `feature` row is written with `role = "selects"`, seen as
  `edge_grammar.py --parse` admitting `instructs=feature.<name>` over the landed registry with no
  edit by a later build. widens: none · relaxes: none
- **F2 — Does a declared feature no unit selects red, as an unused `reader` or `practice` does?**
  Options: (a) no: the dead-selector arm stays named to `reader` and `practice`, and an unused feature
  is printed; (b) yes: the arm reads every `role = "selects"` row, through a selector-set function this
  unit extracts into `tag_index.py`, the brief's "factory at the third instance"; (c) an ask to
  dOrderedCharter for (b) in PLAY-dOrderedCharter-10 S4. (b) and (c) red every feature at landing,
  since no instruction unit selects one yet, and red the `role`, `step`, `item`, `leg` and `pack`
  members their own specs keep printed, so both fail AC4 and contradict TOOL-dDeclaredLoop-18 §4.
  The literal pair is not a second spelling of the selector set: it names the narrower set whose
  members exist only to select, which `role` does not say, so no factory is owed. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3, the only option satisfying AC4; the brief's count was wrong, as
  `feature` is the sixth later selector, not the third, and the return says so. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 20, NP-13, the night pass point 4,
  PLAY-dOrderedCharter-19 S2, -24 S6, -10 S4, -9 S4, -25 S1, -28 S5, TOOL-dTotalRecall-9 S1,
  TOOL-dDeclaredLoop-18 §4, TOOL-dBoundRoles-14 S5, and scout C's row for this unit.
- rev-2 · 2026-10-27 · §4 · the two PLAY-dOrderedCharter-10 S4 rows of "What each reader does with it"
  cite the id after their opening words, so hygiene check 13 no longer reads it as defined here;
  nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `policy fixtures`, whose guard `tools/playbook/gov_tag.py` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seam extended is the namespace registry's `role` field (PLAY-dOrderedCharter-19 S2) on the row
TOOL-dTotalRecall-9 S1 registers, read by the edge registry's `selects` class (PLAY-dOrderedCharter-24
S6) and the bundle (PLAY-dOrderedCharter-25 S1); the fixture extended is PLAY-dOrderedCharter-19 S13's
`gov_tag.py --fixture`, as TOOL-dBoundRoles-14 S8 extends it. `python tools/codebase-map/reuse_lookup.py
"register a tag namespace as an instruction selector"` ranked name-stem neighbours (`check_rule_tags`,
`resolve_landing_tag`, `check_selected`, `selectable` in `tools/memory-tree/gotchas.py`); none
registers a namespace or reads a selector role, since the registry is unbuilt at base, so no existing
seam at base fits and the specced registry is the seam. Scout C's row named a feature binding join
beside `check_role_bindings` in `gov_tag.py`; §3 (OUT) records why it is not built. Scout C's line for the
dead-selector join was verified against PLAY-dOrderedCharter-10 S4 (line 56 of its spec, "the two
selector namespaces `reader` and `practice`"), and its "third selector" count disagrees with the
five later selector rows found in TOOL-dBoundRoles-14, TOOL-dDeclaredLoop-18 and TOOL-dWitnessedBar-12.
The recall query returned scout C's row, the brief's row and PLAY-dOrderedCharter-24 S6.

Recall terms used: `python tools/memory-recall/query.py "how does the feature namespace become an instruction selector" --terms "feature namespace selector role selects instructs NP-13 namespaces.toml dead-selector unarmed binding join"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@1e3a5e57cda1 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@1e3a5e57cda1 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-19 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-1-prompt-writer.md]
