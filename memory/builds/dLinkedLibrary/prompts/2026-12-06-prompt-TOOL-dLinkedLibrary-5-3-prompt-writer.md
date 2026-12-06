**Serves:** log TOOL-dLinkedLibrary-5
**Caused-by:** TOOL-dLinkedLibrary-5

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-5

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-5 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-3-prompt-writer.md role-sha=05124eca6a8e task-sha=2fd31cc242de -->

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
- unit: TOOL-dLinkedLibrary-5 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c1a2d78ee0fe class=claimed -->

Frame the gov-spec-writer task that revises TOOL-dLinkedLibrary-5 to rev-5 (fold unit 52's S25: the holds-now build cell links only a tracked README, else the bare slug) and TOOL-dLinkedLibrary-52 to rev-5 (retire S25 as moved), per the divergence brief.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:55968b831f74 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-5 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md` (rev-4) to rev-5 so its
build pass can build it as written, and revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md`
(rev-4) to rev-5 so it no longer owns what moves. The pass, workflow run `wf_a5f8afe0-045` at base `b0627f850`,
committed nothing and returned a divergence; it saved its draft as a patch in the run's scratch directory.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent) with its fork record. Unit 5's status stays `INPROGRESS`; unit 52's stays
`DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
- **D1 — the `<build>` cell links a README that is not there.** §4 Evidence says `memory/builds/<slug>/README.md`
  exists for each build the log's ids name; at `b0627f850` the live log names three builds with no tracked
  README (`git ls-files memory/builds/<slug>/README.md` prints nothing for `aTaperedSluice`, `aWarmedTether`
  and `bQuiltedLantern`). Built as S3 states, `memory/views/holds-now.md` carries broken relative links and
  the pre-commit hook's hygiene check 2 refuses the commit. Fold unit 52's S25 (id 23, R27) into unit 5's S3:
  the cell links only where `memory/builds/<slug>/README.md` is tracked, else prints the bare slug. Correct
  §4 Evidence, give AC1 (or a new fixture case under S6) a row whose build has no README, and re-point
  unit 5's §3 Edges bullet that hands the cell off to unit 52.
- **D2 — unit 52 gives S25 up.** Retire unit 52's S25 as moved to TOOL-dLinkedLibrary-5, drop it from
  every criterion that observes it (AC13 names it) without renumbering the other items, and re-point
  unit 52's `consumes-from TOOL-dLinkedLibrary-5` edge and Files touched line so neither claims the cell.
- List the items and this brief in each spec's §9 rev-5 line. Cite code as `path#symbol` or blob-pinned,
  never a bare `path:line`. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
- Unit 5 is at rev-5 with D1 folded; unit 52 is at rev-5 with D2 folded; each §9 line names this brief.
- `python tools/check-spec-tokens.py` resolves both specs' names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-52`
  admits both.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py`, `python tools/playbook/positional.py check` and
`python tools/playbook/writing_practice.py check pinned-facts`. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md@9cc4916c60ae class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any spec but units 5 and 52, and any item of unit 52 but S25.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md@3bd578232657 class=claimed -->

````
# TOOL-dLinkedLibrary-5 — the generated views: the decision log's holds-now view and the reuse view

**Status:** INPROGRESS · rev-4 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 9 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0242@866cebbc whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-5-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-5-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-5-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-5-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Which decisions hold today is found only by walking supersession chains by hand, though 47 log rows
chain a supersession or narrowing (gap-mem-02) and memory-recall's supersession map already tags
superseded hits; and no view lists the reuse entries an owner has accepted. Layer-memory `[views]`
names both among the owner's generated views: the decision log's "holds now" view, which renders
that map, and the reuse view, "features and conventions by area, with their directives". This unit
renders the two through TOOL-dLinkedLibrary-6's library-view seam, beside dTotalRecall's README routing
and relation graph, which it reads by linking to them and never renders again.

## 2. Scope (IN)

- **S1** — Two rows of `VIEWS` in `tools/memory-tree/library_views.py`: `holds-now` at
  `views/holds-now.md` with its renderer `render_holds_now`, an empty render red; and `reuse` at
  `views/reuse.md` with `render_reuse`, an empty render the line `No reuse entry yet.` and no finding.
  `LIBRARY_VIEWS` in `.memory-tree.conf` reads `research holds-now reuse`. Observed by AC3, AC4 and AC6.
- **S2** — The holds-now population. The log's rows are the id-anchored records
  `id_grammar.extract_records` (PLAY-dOrderedCharter-18 S1) returns for `memory/DECISIONS.md`; the
  supersession edges are those `id_grammar.extract_supersessions` returns over the log, its rotated
  archives under `memory/archive/` and every spec the build index lists; the map is
  `id_grammar.derive_supersession_map(edges, defined)`, `defined` the ids of the log, its archives and
  those specs. A row holds now when no `whole` edge names it old; it is narrowed when only `partial`
  edges do. Both functions are read where they live at HEAD,
  `tools/memory-tree/id_grammar.py#extract_supersessions` and
  `tools/memory-tree/id_grammar.py#derive_supersession_map`; the recall kit holds no copy now and
  imports the two from that module, and nothing is imported from the recall kit (shared interface
  I7). Observed by AC1 and AC7.
- **S3** — The holds-now view. Under the H1 `# Holds now — the decision log after supersession`, the
  count line `<h> rows hold now · <s> superseded · <p> narrowed`; then one `## <family heading>` per
  `## ` heading of the log, in the log's order, each a table of its holding rows in log order, `| <id>
  | <build> | <decides> | <decision> | <narrowed by> |`: `<build>` a relative link to the build's
  README, where dTotalRecall's routing region (TOOL-dTotalRecall-4 S5) and relation graph
  (TOOL-dTotalRecall-6 S7) stand; `<decides>` the row's `decides` targets as TOOL-dLinkedLibrary-22's
  `derive_decision_rows` (`tools/memory-tree/row_grammar.py`, its S5 and S6) returns them, the
  commit that first added the row among them; `<decision>` the row's text with `|` escaped; `<narrowed by>` the ids
  of its partial edges, or `—`. A last section `## Superseded` lists each superseded row as `<old> →
  <new>[, <new>…]`. Observed by AC1 and AC2.
- **S4** — The reuse view. Under the H1 `# Reuse — features and conventions, with their directives`,
  the count line `<a> accepted · <p> proposed`; then `## Features` and `## Conventions`, the two areas
  an entry's part sits in, each a table of its accepted entries sorted by `reuse.tag`, `| <tag> |
  <directive> | <needs> | <anchors> | <build> |`; then `## Proposed, awaiting the owner`, one row per
  `proposed` entry with a relative link to its proposal record. A `rejected` entry is not rendered.
  The entries are those TOOL-dLinkedLibrary-1's `read_reuse_entries` returns. Observed by AC3 and AC4.
- **S5** — Never rendered again. `render_library_views` refuses a `VIEWS` row whose file is not under
  `<MEMORY_ROOT>/views/`, naming the row, before any render, so no library view writes a build README
  or the regions dTotalRecall renders there. Observed by AC5.
- **S6** — The fixture cases `holds-now`, `holds-now-decides`, `holds-now-empty`, `reuse`,
  `reuse-empty` and `outside-views`, added to `python library_views.py --fixture`, which
  `gen_build_index.py --selftest` already runs case by case (TOOL-dLinkedLibrary-6 S7). Observed by AC1
  to AC5.
- **S7** — The docs: the memory-tree README's library-view section names the two views and their
  sources; `KIT_MEMORY_TREE_VERSION` moves. NOT OBSERVED by a criterion: prose, graded by `memory
  hygiene` at the close.

## 3. Non-goals (OUT)

- The seam, the switch, the host, the orphan scan and the folder: TOOL-dLinkedLibrary-6's.
- The log's rows and their routing, and the reuse entries and their states: TOOL-dLinkedLibrary-1's.
- The `decides` segment's grammar and its reader `derive_decision_rows`: TOOL-dLinkedLibrary-22's.
- The README routing region and the relation graph: dTotalRecall's, linked here and never rendered.
- The archive's rows as holding decisions: they left the log by rotation, so the view renders the
  live log; the archive is read only for the ids an edge resolves against.
- Ranking entries or rows by use: the views list, they do not score.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-6` — `library_views.py`, the seam whose `VIEWS` table this unit's two rows join and whose host renders and compares them
- **consumes-from** `TOOL-dLinkedLibrary-1` — `reuse.toml`, the entries `read_reuse_entries` returns, with their states, for the reuse view
- **consumes-from** `TOOL-dLinkedLibrary-22` — `decides`, the targets each holding row's `<decides>` cell renders
- **consumes-from** external — PLAY-dOrderedCharter-18 S1's `id_grammar.py` (`extract_records`, `extract_supersessions`, `derive_supersession_map`); TOOL-dTotalRecall-4 S5 and -6 S7, the README regions the build cell links to; each DEFERRED at base and built before this build run
- **hands-off** `TOOL-dLinkedLibrary-52` — the holds-now view's `<build>` cell, which unit 52 links only where the README is tracked (id 23)
- **hands-off** `TOOL-dLinkedLibrary-53` — the §7 leg line, which unit 53 completes with `policy fixtures` unless this unit's pass adds it first (id 56)

## 4. Design

### Evidence

- `tools/memory-tree/id_grammar.py#extract_supersessions` yields `(old, new, kind, pattern)`
  from P1 `supersedes <id>`, P2 `superseded by <id>` and P3, a spec status line's `superseded by` list;
  `tools/memory-tree/id_grammar.py#derive_supersession_map` drops an edge whose end `defined` lacks
  and returns `{old: [[new, kind], …]}` with its counts. PLAY-dOrderedCharter-18 S1 moved both there
  from `tools/memory-recall/extract.py`, which imports them back, as `query.py` reads them.
- `memory/DECISIONS.md` holds four family sections (:8, :14, :20, :140) and 213 rows at `82a392696`
  (PINNED); `memory/archive/DECISIONS.2026-08-10.md` holds the 79 rows its rotation note (:3) names.
- A row's id names its build: `<FAMILY>-<slug>-<seq>`, and `memory/builds/<slug>/README.md` exists for
  each build the log's ids name, the routing and relation regions rendered there by dTotalRecall.

### The holds-now view, in shape

```markdown
<!-- generated by tools/memory-tree/gen_build_index.py --write from memory/DECISIONS.md; do not hand-edit -->
# Holds now — the decision log after supersession

<h> rows hold now · <s> superseded · <p> narrowed

## TOOL — tooling

| Id | Build | Decides | Decision | Narrowed by |
|---|---|---|---|---|
| TOOL-aExample-3 | <relative link to ../builds/aExample/README.md> | feature.x | <row text> | — |

## Superseded

- TOOL-aExample-1 → TOOL-aExample-3
```

### The reuse view, in shape

```markdown
# Reuse — features and conventions, with their directives

<a> accepted · <p> proposed

## Features

| Feature | Directive | Needs | Anchors | Build |
|---|---|---|---|---|
| feature.media-picker | MUST reuse the media picker wherever … | media selection; a new page | gov:feature media-picker | dExampleBuild |

## Conventions

## Proposed, awaiting the owner
```

A list cell joins its values with `; ` and escapes `|`. Every figure is DERIVED at each render.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `render_holds_now`, `render_reuse` | functions, `library_views.py` | `py.function`, asked at the pass |
| the `holds-now` and `reuse` rows of `VIEWS` | view names | none |
| `holds-now.md`, `reuse.md` | the views under `memory/views/` | none |

### Migration

None: the first `--write` after landing creates both files.

### Rollout

Live at landing in gov, where `LIBRARY_VIEWS` names both; an adopter names them to opt in.

### Files touched (estimate)

- `tools/memory-tree/library_views.py`: S1 to S6
- `.memory-tree.conf`: `LIBRARY_VIEWS`
- `tools/memory-tree/README.md`: S7
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`
- `memory/views/holds-now.md` and `memory/views/reuse.md`: new, generated

### Alternatives rejected

- **The supersession map read from the recall index.** Recall is optional; I7 names `id_grammar`'s
  functions as the one map, and a view that read the recall cache would go stale with it.
- **The archive's rows in the holds-now view.** After TOOL-dLinkedLibrary-1's routing the archive holds
  rows routed to other homes; rendering them as holding would undo the split.
- **A rejected entry rendered with its state.** The view lists what an agent may be told to reuse and
  what the owner must rule on; a rejected entry is neither.

## 5. Production-readiness checklist

- security — no new write surface: the generator writes two files under `memory/views/` from
  tracked text, every table cell escaped.
- perf / scale — `extract_supersessions` over the log, one archive and the specs the index already
  lists; measured cost is the build run's, inside a verb that reads every spec already.
- error / empty / loading states — an empty holds-now view is red; an empty reuse view prints its
  line; an edge naming an unknown id is dropped and counted by `derive_supersession_map`, as today.
- observability — each view's count line; `--write` names each file.
- risks — a supersession written in prose the three patterns do not match leaves a row holding; the
  patterns are the recall kit's, moved, and their limits travel with them.
- testing — S6's fixture cases, run by `gen_build_index.py --selftest`.
- migration — none.
- user docs — the memory-tree README; no `help/` page covers memory views.

## 6. Acceptance criteria

- **AC1** — When `python library_views.py --fixture --plant holds-now` renders a log of five rows,
  where row B's text supersedes row A and a spec's status line narrows row C, the view lists B, C, D
  and E under their family headings, C's `Narrowed by` cell naming the spec, `## Superseded` reads `A →
  B`, and the count line reads `4 rows hold now · 1 superseded · 1 narrowed`.
  Red when: A is listed as holding, or C's narrowing is lost.
- **AC2** — When the plant `holds-now-decides` gives row D one `decides=feature.x` segment, D's
  `Decides` cell names `feature.x` beside the commit that added D, and E's names its commit alone.
  Red when: a row's `decides` target is not rendered, or a target is read other than through
  `derive_decision_rows`.
  fixture: the segment's grammar is TOOL-dLinkedLibrary-22's, absent at base until it lands.
- **AC3** — When the plant `reuse` renders two accepted feature entries, one accepted convention, one
  proposal and one rejected proposal, the view holds two rows under `## Features` in tag order, one
  under `## Conventions`, one under `## Proposed, awaiting the owner` whose link names the proposal
  record, no rejected entry, and the count line `3 accepted · 1 proposed`.
  Red when: a rejected entry renders, or an area holds the other's entry.
- **AC4** — When the plant `reuse-empty` renders no entry, the view's body reads `No reuse entry yet.`
  and `gen_build_index.py --check` in the fixture prints no library-view verdict; when the plant
  `holds-now-empty` renders a log with no row, `--check` prints `holds-now.md renders no row` and exits
  1.
  Red when: an empty reuse view reds, or an empty holds-now view passes.
- **AC5** — When the plant `outside-views` adds a `VIEWS` row whose file is a build's `README.md`,
  `render_library_views` refuses naming that row and nothing is written; with all three views armed,
  every path it returns starts with `memory/views/`.
  Red when: a library view's path leaves `views/`.
- **AC6** — When `python tools/memory-tree/gen_build_index.py --check` runs at this unit's tip, it
  reports no drift for `holds-now.md` or `reuse.md`, and the holds-now count line's holding and
  superseded figures sum to the rows `python decision_rubric.py rows` prints.
  Red when: either view drifts from its render, or the view's population is not the log's.
  figure: DERIVED at observation.
- **AC7** — When `grep -nE "memory-recall|from extract import|import extract" library_views.py` runs
  over the module at this unit's tip, it prints nothing, and `grep -n "id_grammar"` there names the
  import of `derive_supersession_map`.
  Red when: the view reads the recall kit's copy of the map.

## 7. Gates

`memory hygiene` · `build-index selftest` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `verdict epoch (kit version dates the engine)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC3 AC4 AC5 · the `--selftest` arm TOOL-dLinkedLibrary-6 adds, gaining the six cases of S6, its failing case the `holds-now` plant listing a wholly superseded row · none

## 8. Open questions

- **F1 — Is an empty reuse view red?** Options: (a) no: it renders `No reuse entry yet.`, while an
  empty holds-now view is red; (b) every library view red when empty, as the research view is; (c)
  the reuse view armed only once an entry exists. RESOLVED (agent, 2026-10-26, delegated): (a), rung
  3, the most feature-rich survivor: (b) reds gov's tree between TOOL-dLinkedLibrary-1's landing and
  the first accepted entry and every adopter that opts in before its first entry, a state the design
  intends (entries arrive one owner disposition at a time), and (c) derives the switch from the
  population, which `[gate]` refuses; the research view's empty red stays, as its layer witness
  names it. TOOL-dLinkedLibrary-6's `VIEWS` row carries the choice per view.
  widens: none · relaxes: none
- **F2 — Which rows does the holds-now view render?** Options: (a) the live log only, its archives
  read for edge resolution; (b) the log and every rotated archive. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 1: the clause's view is "the decisions' holds-now view" of "the major-decision
  log" (cl-dClosedLoop-0238, cl-dClosedLoop-0242), and after the routing the archive holds rows whose
  homes are elsewhere. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 5, layer-memory `[views]` and
  `[decisions]` item 2, PLAY-dOrderedCharter-18 S1, TOOL-dTotalRecall-4 S5 and -6 S7, and scout A's
  row 5.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, TOOL-dLinkedLibrary-53, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §2 S2 · §4 Evidence · §7 · the leg line gains `branch-guard self-test`, whose guard a Files touched path trips; the two supersession functions are cited by symbol in `tools/memory-tree/id_grammar.py`, where they live at HEAD, the recall kit's line citations having outrun the file's length, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-03 · §9 · the rev-3 line drops the file's measured length, an unpinned figure; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.

## 10. Reuse audit

The seams extended are TOOL-dLinkedLibrary-6's `library_views.py`, whose `VIEWS` table and host this
unit adds two rows to; `id_grammar`'s `extract_records`, `extract_supersessions` and
`derive_supersession_map`, moved by PLAY-dOrderedCharter-18 S1 from `tools/memory-recall/extract.py`
(:673, :706, verified at base) and called, never copied; TOOL-dLinkedLibrary-1's `read_reuse_entries`;
and TOOL-dLinkedLibrary-22's `decides` reader. `python tools/codebase-map/reuse_lookup.py "render the
current holds-now decisions after supersession and the reuse entries as generated views"` ranked
`render`, `render_family_view` and `derive_supersession_map`; the last is the map S2 calls through its
new home, and no existing renderer lists decisions or entries, so no existing seam fits the two view
bodies. Scout A's row cited `tools/memory-tree/gen_build_index.py#render_asbuilt_view` and the byte compare at
:2807-2830; the compare TOOL-dLinkedLibrary-6 lands is its own, in the host it adds beside :1474.

Recall terms used: `python tools/memory-recall/query.py "how is the holds-now view of superseded decisions rendered" --terms "holds-now view supersession map derive_supersession_map decision log superseded rows reuse view directives"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@5e84ab680583 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@5e84ab680583 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-5 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-3-prompt-writer.md]
