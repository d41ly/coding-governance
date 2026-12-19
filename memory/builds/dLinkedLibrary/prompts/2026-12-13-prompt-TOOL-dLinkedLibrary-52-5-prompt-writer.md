**Serves:** log TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-52

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-52 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-5-prompt-writer.md role-sha=05124eca6a8e task-sha=ae1e022043fa -->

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
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-5-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-52`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b663aa853bce class=claimed -->

Frame unit 52's rev-11: how the spec moves S26 and S27, which need an owner-only policy write, out to a held owner ask while every other open row stays buildable

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:02a3563afd92 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-52`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-10) to rev-11 at the run
branch's head `40c5ecf00`, so its next build pass can build every open row without a write the policy-file guard
refuses. The builder of workflow run `wf_33ee177d-32d` committed nothing and returned one divergence; the status
stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
- **E1 — S26, S27, AC13 and AC14: gov's policy value is the owner's.** S26 and S27 say gov's
  `.governance/policy.toml` sets `memory.library-views` and `gotchas.fields`. `tools/hooks/scratch-guard.js` refuses
  every tool write to that file; its door is `tools/loop/policy_edit.py` `set`, at the owner's terminal or on a live
  run's branch where the landed `policy-file.guard` is `agents-with-reason` or `agents-within-mandate`.
  `python tools/policy/policy.py get policy-file.guard --explain` reads `owner-only`, the catalogue default, so
  `policy_edit.py set` printed "not proven … nothing written" on the pass branch. Dropping the conf keys without gov's
  value switches gov's three library views off and stops `gotchas.py` requiring its fields, a regression.
  `policy.py get` also reads the landed revision, so AC13 and AC14 as written cannot observe a value at the pass tip.
- The builder named three options: (a) the owner sets both values before the merge, an owner turn this run cannot
  take; (b) the readers keep the conf keys as a fallback, which section 8 F3 vetoed; (c) gov's value becomes the
  catalogue default, which turns the views on for adopters whose `LIBRARY_VIEWS` ships blank. The main loop's
  recommendation is a fourth: (d) S26, S27, AC13 and AC13's half of AC14 leave this unit as HELD rows, with
  `.memory-tree.conf` and its example unchanged and `tools/memory-tree/tree_lib.py#read_policy_value`'s `many=True`
  arm leaving with them when no row left in this unit reads a list through it. The owner ask they hold names the two
  `policy_edit.py set` lines and the conf-line deletion that follows them, filed by the main loop at the merge
  beside the ask rows of S6, S31 and S44. Settle it as fork F12 under the delegated mandate, and say which BACKLOG
  shard takes the ask.
- AC14's other half, S29's `kind: note` refusal naming `kind: class` alone, stays; re-word AC14 to that half alone.
- Section 4 Files touched drops `.governance/policy.toml` and `.governance/policy.json`, and every other path only
  S26 or S27 wrote. Say in the return which paths left.
- The builder found every other open row buildable as written and its plants held: S1 to S3, S13 to S18, S21, S24,
  the `many=True` reader in the codebase-map kit, and the catalogue rows. Leave them, save where E1 moves one.
- The spec is at 49056 bytes against the 49152-byte ceiling (DERIVED, `wc -c` and
  `tools/memory-tree/check-memory-hygiene.sh` check 12). E1 removes text; add no row.
- A choice E1 leaves open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`. Cite every `file#symbol` by its full tracked path, write no numeric
  fact without an id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.`
  alias tag.
- List E1 and this brief in the section 9 rev-11 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
- Unit 52 is at rev-11; its section 9 rev-11 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-52` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence2-brief.md@703370873a8c class=claimed -->

```
- Code. A builder runs after this.
- `.governance/policy.toml`: the owner's.
- Any spec but unit 52.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md@2f96a10acf8f class=claimed -->

```
# TOOL-dLinkedLibrary-52 — the code half of the round-1 audit's minors: 53 findings closed where the built code holds them

**Status:** INPROGRESS · rev-10 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-52-deviation-521.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-52-deviation-521.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-52-deviation-522.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-52-deviation-522.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-3-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-3-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-4-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-4-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
50 MEDIUM and 14 LOW findings (PINNED by that record). `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` batches them; `doc.build-method#m6-passes-commits-parallelism` splits
them by write set (§4): this unit took the 53 that change built code, a kit file, a
generated map artifact or the decision log, and `TOOL-dLinkedLibrary-53` the 11 that touch none.

Every unit this one consumes from is CLOSED but `TOOL-dLinkedLibrary-59` and `TOOL-dLinkedLibrary-64`, so
rev-9 checked each row against `4f18f76e3`: 19 rows (DERIVED, §2) are HELD, each naming the unit and commit holding
it, S25 stays retired, and 33 rows stay open (all three counts DERIVED from §2). Rev-10 answers its
builder's six divergences (§8 F6 to F11) and fits the live-spec ceiling, so no split. It lands after every unit (order 27), repairing none in particular.

## 2. Scope (IN)

Where an item corrects what a unit's criterion asserts, that unit's acceptance ledger answers the
criterion AMENDED, naming this unit and the item. A HELD row is NOT OBSERVED; rev-9 holds its
id, report item and evidence.

- **Held** — NOT OBSERVED: S4, S5 and S28 by TOOL-dLinkedLibrary-22 (`ac4d3e28e`), with -1
  (`5c4e79c30`) for S5 and -24 (`4fde77003`) for S28; S9 and S23 by -11 (`f2e5f56cc`); S10 to S12 by -23
  (`213b6ea27`), with -8 (`a57b575f2`) for S11; S19 by -12 (`fbdeb0aee`); S20 by -17 (`cc1c23b17`); S22
  by -4 (`5e01862c3`); S32 by -7 (`fa38844dd`), -9 (`b8e797541`), -10 (`7a5d5f5e6`) and -23; S36 by -7;
  S39 by -19 (`850b2841a`); S40 and S41 by -3 (`b4199ec1c`); S43 by -2 (`557404e20`); S46 by -14
  (`da9bea592`); S49 by TOOL-dTotalRecall-8 (`bad7e5bff`).

- **S1** — id 5, R16. `adopt_program.py --fixture --plant split` (`TOOL-dLinkedLibrary-8` AC3, which
  `tools/memory-tree/adopt_program.py#check_split_plant` holds AMENDED to 4 candidates until this unit)
  rates 20 candidates (PINNED): 18 agreed (5 `major`, 5 `minor`, 4 `waiver`, 4 `process-rule`) and 2
  split, (`major`, `minor`) and (`waiver`, `process-rule`); p_o 0.9, p_e 0.25 (DERIVED, §4). Observed by AC1.
- **S2** — id 24, R16. The plant pins `kappa 0.867 over 20 rows · pass` (DERIVED, §4), both split rows
  settle `split` with `Major` `no`, `--ratify` lists none under `author-rubric` and the 5 major and 2
  split (PINNED by S1) under `docs-owner-ratifies`. Observed by AC1.
- **S3** — id 38, R66. Narrowed: `--rate` reads labels through `decision_rubric.read_label_rows` already
  (TOOL-dLinkedLibrary-8, `a57b575f2`). Open: two settlers, `tools/memory-tree/adopt_program.py#derive_candidate_routes`
  beside `tools/memory-tree/decision_rubric.py#derive_settled`. `decision_rubric.py` exports
  `derive_settled_rows(rows_a, rows_b, split_major=True)` over `derive_settled`, the settler `route` uses;
  `derive_candidate_routes` is deleted and `adopt decisions --rate` calls it with `split_major=False`.
  **Readers:** by name: `write_routing_record`, `check_split_plant`, the docstring, the kit README
  · by value: the settled and `Major` columns and `derive_ratify_listing`. Observed by AC1.
- **S6** — id 32, R31. Narrowed: the trailer half of `derive_decision_rows` reads
  `commit_trailers.read_commits` already (TOOL-dLinkedLibrary-22, `ac4d3e28e`). Open: the playbook kit's
  `tools/playbook/edge_grammar.py#read_trailer_edges` (PLAY-dOrderedCharter-28 S5) parses `Decided:` in a
  `git log` of its own, a second producer; one ask row in `memory/builds/dOrderedCharter/BACKLOG.md` asks
  it to read through `commit_trailers.read_commits`. Observed by AC3.
- **S7** — id 34, R33. The decision log's rule (`memory/DECISIONS.md:8`) holds: the rows
  `TOOL-dLinkedLibrary-25` S3 moved and the ids its S4 re-keyed (`ed387fcd1`) return to their bytes and
  relative positions at base `5fede642`, save the rows TOOL-dLinkedLibrary-1's rotation (`5c4e79c30`)
  archived. Each misfiled row and duplicated id is recorded by an appended note (I26) in place of unit
  25's notes; the three restored duplicate ids re-enter the shrink-only
  `memory/project/row-duplicates.txt` (TOOL-dWitnessedBar-17, `9a29f1e96`) through
  `ratchet.py widen row-duplicates` and its reason record (§8 F5). Observed by AC4.
- **S8** — id 28, R29. Check 27 over this unit's commit carrying S7 reports no unsatisfied near match for
  the five ids S4 of unit 25 re-keyed; the lines are recorded in this unit's ledger. Observed by AC4.
- **S13** — id 21, R26. Narrowed: a harness file byte-equal to the current charter is skipped already
  (`tools/playbook/adopt_instructions.py#write_legacy_pairs`'s test, TOOL-dLinkedLibrary-23 `213b6ea27`). Open: a
  file carrying the `gov:playbook` marker pair, or byte-equal to the charter at a past revision, is stale
  wiring: the capture re-wires it and holds no pair for it. Observed by AC7.
- **S14** — id 60, R26. A captured body holding a line `tools/lib/region.py#check_marker_line` reads as a
  registered region marker is refused, naming the file and line; the `stale-copy` plant keeps
  `--check-render` green. Observed by AC7.
- **S15** — id 62, R47. Narrowed: a symlink is kept and named already (TOOL-dLinkedLibrary-23,
  `213b6ea27`). Open: the capture reads tracked regular files only; an ignored or untracked harness file
  is refused naming it. Observed by AC7.
- **S16** — id 61, R48. A repeated paragraph's key carries an ordinal, so each occurrence is ruled; the
  unruled occurrences of one `<src>#p<hash>` take, in document order, the ordinals no `ruling`
  record's `Subject` of that stem holds, ascending, ordinal 1 spelled bare and any other `.<n>`, so a
  ruled key is never dealt again (§8 F10); `tools/playbook/adopt_instructions.py#KEY_RE` admits the
  suffix. A plant of two identical `---` paragraphs under `refuse` drains to zero. Observed by AC8.
- **S17** — id 36, R65. `derive_paragraph_key` folds and hashes inline; it becomes `<src>#p` +
  `derive_pin_hash(text)` (`tools/memory-tree/design_lib.py`, PLAY-dOrderedCharter-24 S7), carried inline
  in `instruction_units.py` under a `pin_hash_py` row of `PARITY_ROWS` in `tools/lib/resolve-python.test.sh`
  whose canonical is the marked block in `design_lib.py` (§8 F4). Observed by AC8.
- **S18** — id 11, R20. `reuse_entries.py --fixture --plant convention-part` tracks
  `memory/map/conventions/x.reuse.toml` in a scratch clone; hygiene check 3 names it without
  `D:conventions` and is silent with it. Observed by AC9.
- **S21** — id 31, R31. `check_resolve` takes its defined set from `corpus_ids.walk(...)['defs']` as
  `tools/memory-tree/gotchas.py#load_defined_ids` does, and honours the `missing:` citation form;
  `tools/memory-tree/annotations.py#derive_defined_ids` is deleted with its one caller,
  `derive_resolve_sites`, re-pointed.
  **Readers:** by name: `derive_resolve_sites` · by value: `check_resolve`'s verdicts and the
  `annotation-resolve-legacy` rows seeded from them. Observed by AC11.
- **S24** — id 70, R51. Narrowed to the banner: the anchor line `derive_long_blocks` picks, the first line
  holding text and no stamp (TOOL-dLinkedLibrary-107 S3), also skips a banner, a comment line of one
  repeated punctuation character, so a banner block inserted above shifts no key. Observed by AC12.
- **S25** — id 23, R27. RETIRED at rev-5: moved whole into TOOL-dLinkedLibrary-5's S3. NOT OBSERVED here.
- **S26** — id 52, R43. `LIBRARY_VIEWS` moves to the catalogue list key `memory.library-views`, read by
  `tools/memory-tree/tree_lib.py#read_policy_value` under a new `many=True`, returning `policy.py get`'s
  stdout lines, zero or more, its scalar read unchanged (§8 F9); gov's `.governance/policy.toml` sets it,
  and `.memory-tree.conf` and its example hold no `LIBRARY_VIEWS` line.
  **Readers:** by name: `.memory-tree.conf` · by value: `library_views.py`'s switch and the
  `gen_build_index.py` calls `TOOL-dLinkedLibrary-6` S3 adds, re-pointed. Observed by AC13.
- **S27** — id 53, R44. `GOTCHA_FIELDS` moves to the catalogue key `gotchas.fields`, read through
  `read_policy_value`; `.memory-tree.conf` and its example hold no `GOTCHA_FIELDS` line.
  **Readers:** by name: `.memory-tree.conf` · by value: `gotchas.py`'s required-field check and
  `memory/HYGIENE.md`'s sentence, re-pointed. Observed by AC14.
- **S29** — id 18, R62. `parse_front_matter`'s `kind: note` refusal names `kind: class` alone: its
  `No machine gate.` remedy is prose no arm reads since TOOL-dLinkedLibrary-24's `gate:`. Observed by AC14.
- **S30** — id 25, R28. The leg-named classes are a derived population: `gotchas.py --report` prints
  `leg-named classes — <n>: <stems>`, the classes whose prose holds a backticked leg name of
  `LEG_MANIFEST` in a sentence matching `gated by|in|at`, and `leg-named ungated — <stem>` for each one
  `derive_gate_status` reads `ungated`: an observation, never a `--check` red, and no `memory/gotchas/`
  record is written (§8 F7). Observed by AC15.
- **S31** — id 33, R32. Narrowed to one direction: a `class.<name>` in a leg's `tests` whose record is
  absent or whose `gate:` names another leg reds `--check`. No leg's `tests` in `tools/gate-legs.json`
  carries a `class.*` tag at `ea5c25faa` (DERIVED, the builder's probe), so it reads no row on gov and
  its `class-tag` fixture is its red. It does not check a `gate:` leg lacking the tag (§8 F6): two ask
  rows in `memory/builds/dWitnessedBar/BACKLOG.md` propose that tagging and `observed:` as a seen-red
  record (TOOL-dWitnessedBar-7). Observed by AC15.
- **S33** — id 45, R39. `record origin selftest` gains its row in `WHOLE_RUN` of
  `tools/run-gates/foreign-prefix.gov.test.sh`, the one meta row TOOL-dLinkedLibrary-9 S4 left. Observed by AC16.
- **S34** — id 46, R40. Narrowed: the leg's pin, budget and `WHOLE_RUN` rows landed with
  TOOL-dLinkedLibrary-10 (`7a5d5f5e6`). Open: `retrofit progress selftest`'s `[[gate_leg]]` in
  `tools/memory-tree/kit.toml` gains `guard = ["{kit}/"]`, as `record origin selftest`'s carries. Observed by AC16.
- **S35** — id 47, R41. Narrowed: the playbook dossier's claim and the pin and budget rows landed with
  TOOL-dLinkedLibrary-23 (`213b6ea27`). Open: `adopt instructions selftest` gains its `WHOLE_RUN` row.
  Observed by AC16.
- **S37** — id 55, R45. `tools/codebase-map/gen_map.py@62dab4a8:126` (render `memory/map/README.md:31`) and
  `tools/codebase-map/INVENTORY-DERIVATION.md:67` point at the moved prose record and the reuse entries in
  place of `## Shared seams` prose. Observed by AC17.
- **S38** — id 80, R59. `gen_map.py --write` renders `memory/map/README.md` only where its bytes equal a
  past render of `_README`; otherwise it prints `README.md is authored — not rendered` and leaves it.
  Observed by AC17.
- **S42** — id 29, R64. `tools/codebase-map/house_index.py#read_gate_legs` reads the legs by running
  `gotchas.py --leg-names`, a verb this item adds to memory-tree's `gotchas.py` printing `load_leg_names`'s
  set one name per line, or exiting 3 with one line when `LEG_MANIFEST` is blank, as a subprocess found by
  its inline `resolve_kit_dir` (§8 F4); it holds no manifest reader of its own. Observed by AC20.
- **S44** — id 54, R68. `HOUSE_INDEX_DIRS` and `HOUSE_INDEX_KINDS`, read from `.codebase-map.conf` by
  `tools/codebase-map/house_index.py#read_conf_listings`, move to the catalogue list keys
  `reuse.house-index-dirs` and `reuse.house-index-kinds`, `default = []`, `empty = "allowed"`, unset by
  gov as its conf is at `ea5c25faa` (§8 F8), read by that module's `read_policy_value` under S26's
  `many=True`. One ask row in aScoutedSeam's backlog names them. Narrowed: `reuse-bench.js` is claimed already.
  **Readers:** by name: `.codebase-map.conf`, `help/reuse.md`, `tools/codebase-map/README.md`
  · by value: `house_index.py`'s directory and kind lists. Observed by AC20.
- **S45** — id 81, R71. Narrowed: the slot keeps only a `## Matches` section's `- ` lines and names a
  malformed one already (TOOL-dLinkedLibrary-2, `557404e20`). Open: `render_slot`'s `matched` text is
  capped at 2 KiB (PINNED), then `… <n> more`. Observed by AC20.
- **S47** — id 72, R53. Narrowed: a degraded record prints the floor already (TOOL-dLinkedLibrary-14,
  `da9bea592`). Open: `show <bare name>` resolving to no key, with an extractor-`none` language listed,
  prints the floor's line and `where`'s hits in place of nothing (`tools/playbook/gov_code.py#derive_floor`).
  Observed by AC21.
- **S48** — id 39, R36. `tools/playbook/code_enrich.py#derive_source_purpose` reads a non-Python header
  from the kit's `extract_comment_spans`, the span ending at `line - 1`, not by its own line scan.
  Observed by AC22.
- **S50** — id 73, R54. Narrowed: a directory passes as one `--path` and the pushed list takes only
  emitted paths already (TOOL-dLinkedLibrary-7, `16b89fb79`). Open: a pathless Grep reads as its working
  directory, where `tools/hooks/annotations-read.js#readCallPaths` now skips it. Observed by AC23.
- **S51** — id 42, R67. One definition of a shell read, `derive_read_paths(command)` in
  `tools/runlog/extract.py` over `_derive_program` and `_derive_segment`, printed by a
  `runlog.py read-paths` verb this item adds, one path per line for the command on stdin. The hook's own
  `scanShellPaths` gives way to `annotations.py lookup --command`, which runs that verb as a subprocess
  found by its inline `resolve_kit_dir` (§8 F4), printing `shell reads — runlog not installed` where it
  does not resolve; `measure_read_files` reaches it as it reaches `extract_segments`. Observed by AC23.
- **S52** — id 78, R57. `tools/lib/region.py#set_region`, the region writer TOOL-dLinkedLibrary-18
  placed, raises `RegionError` naming the body line when a body line is a marker line for the call's
  marks, labelled or not, in every `region_py` copy. Observed by AC24.
- **S53** — id 75, R55. `drained` is derived per key after `carry_renames` maps period-start keys to
  their keys now (`tools/memory-tree/retrofit_progress.py#derive_drained`). Observed by AC25.

## 3. Non-goals (OUT)

- The 11 minors that touch no code, kit file, map artifact or decision log: `TOOL-dLinkedLibrary-53`'s.
- The report's left-shift gates: each is a checker change outside this build's clauses.
- Rewriting a closed spec's prose: each item lands in code, a kit file, a record or a ledger answer.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-8` — `adopt_program.py` and its `split` plant, which S1 to S3 resize and re-point (ids 5, 24, 38)
- **consumes-from** `TOOL-dLinkedLibrary-1` — `decision_rubric.py`, which S3 exports from; its pointer row holds S5 (ids 38, 19)
- **consumes-from** `TOOL-dLinkedLibrary-22` — `derive_decision_rows`, which holds S4 and S5 and beside which S6 files its ask (ids 6, 19, 32)
- **consumes-from** `TOOL-dLinkedLibrary-25` — the S3 and S4 edits of `memory/DECISIONS.md` and the `kind: note` refusal, which S7, S8 and S29 restore or re-point (ids 18, 28, 34)
- **consumes-from** `TOOL-dLinkedLibrary-11` — the guide sentence and the budget arm, which hold S9 and S23 (ids 7, 69)
- **consumes-from** `TOOL-dLinkedLibrary-107` — its stamp and empty-line skip, with which S24's banner skip composes in the one anchor rule (id 70)
- **consumes-from** `TOOL-dLinkedLibrary-23` — `adopt_instructions.py`, its capture, its paragraph key and its leg, which S13 to S17 and S35 harden (ids 21, 60, 62, 61, 36, 47)
- **consumes-from** `TOOL-dLinkedLibrary-12` — `annotations.py`'s selftest plants, which hold S19 (id 14)
- **consumes-from** `TOOL-dLinkedLibrary-17` — the span arm, which holds S20 (id 15)
- **consumes-from** `TOOL-dLinkedLibrary-4` — `check_resolve` and `derive_defined_ids`, which S21 re-points; its citation cut holds S22 (ids 31, 68)
- **consumes-from** `TOOL-dLinkedLibrary-44` — `scan_comment_lines`, the population S22's cut reads (id 68)
- **consumes-from** `TOOL-dLinkedLibrary-5` — the `holds-now` and `reuse` names it adds to `LIBRARY_VIEWS`, which S26 carries into `memory.library-views` (id 52)
- **consumes-from** `TOOL-dLinkedLibrary-6` — `LIBRARY_VIEWS`, which S26 moves to the catalogue (id 52)
- **consumes-from** `TOOL-dLinkedLibrary-24` — `gate:` and `--observe`, which S30 and S31 settle (ids 25, 33)
- **consumes-from** `TOOL-dLinkedLibrary-7` — the legs and the read hook, which hold S32 and S36 and which S50 completes (ids 37, 48, 73)
- **consumes-from** `TOOL-dLinkedLibrary-9` — the two `record origin` legs, which S33 completes with the selftest leg's `WHOLE_RUN` row (ids 37, 45)
- **consumes-from** `TOOL-dLinkedLibrary-10` — the `retrofit progress selftest` leg and `drained`, which S34 guards and S53 defines (ids 46, 75)
- **consumes-from** `TOOL-dLinkedLibrary-19` — the dossier move's readers and `apply`, which S37 completes; `apply` holds S39 (ids 55, 66)
- **consumes-from** `TOOL-dLinkedLibrary-38` — the proposal names `apply`'s skip keys on, holding S39 (id 66)
- **consumes-from** `TOOL-dLinkedLibrary-50` — `apply`'s `--build` and `--unit`, holding S39 (id 66)
- **consumes-from** `TOOL-dLinkedLibrary-3` — the deletion of the three harness files, which holds S40 and S41 (ids 44, 74)
- **consumes-from** `TOOL-dLinkedLibrary-2` — `house_index.py`, its conf keys and its slot, which S42, S44 and S45 re-point; its ledger holds S43 (ids 29, 41, 54, 81)
- **consumes-from** `TOOL-dLinkedLibrary-14` — `scan_words` and `show`, which hold S46 and which S47 guards (ids 71, 72)
- **consumes-from** `TOOL-dLinkedLibrary-15` — `derive_source_purpose`, which S48 re-points (id 39)
- **consumes-from** `TOOL-dLinkedLibrary-21` — the ctags read, which holds S49 (id 79)
- **consumes-from** `TOOL-dLinkedLibrary-16` — `measure_read_files`, which S51 re-points (id 42)
- **consumes-from** `TOOL-dLinkedLibrary-18` — `set_region` and its copies, which S52 guards (id 78)
- **consumes-from** external — the asks S6, S31 and S44 file in dOrderedCharter, dWitnessedBar and aScoutedSeam
- **hands-off** `TOOL-dLinkedLibrary-59` — S7's restoration and AC4, which unit 59's `log-diff` measures relative to unit 1's rotation (id 1 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — S39's re-run, S33 to S36's legs, S41's deletion, S44's key move and S52's `splice_region`, which unit 64 completes (ids 7, 9, 14, 19, 23, 33 of the spec audit of units 37 to 53)

## 4. Design

### Why two units

`doc.build-method#m6-passes-commits-parallelism` admits two units only over disjoint write sets. Every
item here writes a kit file, moving its version constant, a map artifact or `memory/DECISIONS.md`, so
any two share a path; `TOOL-dLinkedLibrary-53`'s items write none of those.

### Evidence

- S1: with the four planted rows `check_split_plant` holds, p_o 0.5 and p_e 0.25 give kappa 0.333, under
  the 0.8 floor; S1's twenty give (0.9 − 0.25) / 0.75 = 0.867 (both DERIVED from S1's rows).
- S7: `memory/DECISIONS.md:8` reads "the file is never re-sorted and a landed row is never edited".
- S51: `_derive_program` (`tools/runlog/extract.py@603ebe7d:508`) and `_derive_segment` (:577).

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`, `tools/memory-tree/decision_rubric.py`, `tools/memory-tree/README.md`: S1 to S3
- `memory/DECISIONS.md`, `memory/project/row-duplicates.txt` and the widen record `ratchet.py widen` writes: S7, S8,
  with AC4 and the ask rows below, the main loop's at the merge, never a pass's: shared mutable records
  (`doc.build-method#m6-passes-commits-parallelism`, `parallel-when-disjoint` clause 3)
- `tools/playbook/adopt_instructions.py`: S13 to S15 · `tools/playbook/instruction_units.py`: S16, S17
- `tools/memory-tree/design_lib.py` (the `pin_hash_py` markers), `tools/lib/resolve-python.test.sh` (its `PARITY_ROWS` row): S17
- `tools/memory-tree/reuse_entries.py`: S18
- `tools/memory-tree/annotations.py`: S21, S24, S51's `--command`
- `tools/memory-tree/library_views.py`, `tools/memory-tree/gen_build_index.py`, `tools/memory-tree/tree_lib.py`: S26, S27
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `.governance/policy.toml`, `.governance/policy.json`, `.memory-tree.conf`, `tools/memory-tree/.memory-tree.conf.example`, `tools/codebase-map/.codebase-map.conf.example`: S26, S27, S44
- `tools/memory-tree/gotchas.py`, `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`, `memory/gotchas/INDEX.md`: S27, S29 to S31, S42's `--leg-names`
- `tools/memory-tree/kit.toml` (`retrofit progress selftest`'s guard) and `tools/gate-legs.json`, rendered by `leg_factory.py --write`: S34
- `tools/run-gates/foreign-prefix.gov.test.sh`: S33, S35
- `tools/codebase-map/gen_map.py`, `tools/codebase-map/INVENTORY-DERIVATION.md`, `memory/map/README.md`: S37, S38
- `tools/codebase-map/house_index.py`: S42, S44, S45 · `help/reuse.md`, `tools/codebase-map/README.md`: S44
- `memory/map/generated/MAP.md`, `memory/map/generated/inventories.json`, `memory/map/generated/symbols.json`: regenerated
- `tools/playbook/gov_code.py`, `tools/playbook/code_enrich.py`: S47, S48
- `tools/hooks/annotations-read.js`, `tools/hooks/annotations-read.test.sh`, `tools/runlog/extract.py`, `tools/runlog/runlog.py` (`read-paths`), `tools/workflows/replay_scorer.py`: S50, S51
- `tools/lib/region.py` and every `region_py` copy `TOOL-dLinkedLibrary-18` S6 placed: S52
- `tools/memory-tree/retrofit_progress.py`: S53
- `memory/builds/dOrderedCharter/BACKLOG.md`, `memory/builds/dWitnessedBar/BACKLOG.md`, aScoutedSeam's backlog: one ask row each, two in dWitnessedBar's (S31), the main loop's
- the kit version constants of memory-tree, playbook, codebase-map, hooks, runlog and workflows, with their markers
- dead-path waivers: no open row edits a line `memory/project/dead-path-waivers.txt` keys (TOOL-dLinkedLibrary-53, `7f712e138`): not `HYGIENE.template.md`'s `reuse-lookups` row nor `help/reuse.md`'s two keyed lines.

### Alternatives rejected

- **One unit per report item.** `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling (TOOL-aEvidencedLens-17)
  promotes every minor and folds none.

## 5. Production-readiness checklist

- security — S13 to S15 narrow what install captures; S45 caps agent text copied into a prompt; S52
  refuses a write that would leave an unreadable pair.
- perf / scale — no complexity changes.
- error / empty / loading states — S45 and S47 print a named line where a reader cannot answer.
- observability — each refusal names its file, line or row.
- risks — S7 reverts bytes unit 25 moved; its AC compares the log to base, row by row.
- testing — the open ACs by fixture, plant and probe.
- migration — S7's restoration and S26, S27 and S44's key moves, each in its own commit.
- user docs — `memory/HYGIENE.md` for S27 and S31; `help/reuse.md` for S44.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant split` runs, it prints
  `kappa 0.867 over 20 rows · pass` (DERIVED, §4), both split rows read `split` and `Major` `no`, the
  `--ratify` listings match S2, `grep -n "def derive_settled_rows" decision_rubric.py` in `tools/memory-tree`
  prints it, and `grep -c "def derive_candidate_routes" adopt_program.py` prints 0.
  Red when: the plant cannot reach the floor, or the router settles rows itself.
- **AC3** — When `grep -c "read_trailer_edges" memory/builds/dOrderedCharter/BACKLOG.md` runs, it prints 1
  or more, on a row asking for `commit_trailers.read_commits`.
  Red when: no ask names the second producer.
- **AC4** — When `git diff 5fede642 -- memory/DECISIONS.md` runs at this pass's tip, every removed line is
  a row `memory/archive/DECISIONS.2026-12-06.md` holds byte-identical or the rotation note it replaced,
  every other changed line is added, `grep -c "TOOL-aUnmannedHelm-5b" memory/DECISIONS.md` prints 0,
  `grep -c "widened:" memory/project/row-duplicates.txt` prints 3, and the ledger records check 27's lines
  for the five ids.
  Red when: a landed row is moved or edited relative to base, or a restored duplicate is unledgered.
- **AC7** — When `--plant stale-copy`, `--plant ignored-file` and `--plant marker-body` run, the stale copy
  is re-wired with no pair, the ignored `.cursorrules` is refused by name, a body holding a region marker
  is refused naming its line, and `--check-render` stays green on the first.
  Red when: a stale copy or an untracked file is captured, or a marker-bearing body is written.
- **AC8** — When `--plant repeat-under-refuse` rules both `---` paragraphs, in either order, the pair
  drains to zero; each key ends with `derive_pin_hash`'s eight hex, the repeat's with `.2` while the first
  stands unruled.
  Red when: a repeated paragraph cannot be ruled.
- **AC9** — When `python reuse_entries.py --fixture --plant convention-part` runs, check 3 names the
  part with `D:conventions` absent and is silent with it.
  Red when: the staged probe cannot fail.
- **AC11** — When `python annotations.py --fixture --plant defined-set` runs `check --only resolve`, an id
  defined only as a backlog row resolves and a `missing:` citation is honoured, and
  `grep -c "def derive_defined_ids" annotations.py` prints 0.
  Red when: the defined set differs from `corpus_ids`'.
- **AC12** — When `--plant banner-insert` adds a `# ----` block above, the rows keep their keys.
  Red when: a banner moves a key.
- **AC13** — When `python policy.py get memory.library-views` prints gov's value,
  `grep -c "LIBRARY_VIEWS" .memory-tree.conf` prints 0.
  Red when: the key stays in the conf.
- **AC14** — When `python policy.py get gotchas.fields` prints gov's value,
  `grep -c "GOTCHA_FIELDS" .memory-tree.conf` prints 0, and a `kind: note` record is refused naming
  `kind: class` alone.
  Red when: the key stays in the conf, or the remedy names prose no arm reads.
- **AC15** — When `python gotchas.py --report` runs, it prints the `leg-named classes` line and a
  `leg-named ungated` line per named class with no `gate:`; and over a scratch tree whose manifest tags
  `class.x` on one leg while `x`'s `gate:` names another, `python gotchas.py --check` exits non-zero
  naming `class.x`.
  Red when: the population is not derived, or a mismatched tag passes `--check`.
- **AC16** — When `grep -c "record origin selftest|\|adopt instructions selftest|" tools/run-gates/foreign-prefix.gov.test.sh`
  runs, it prints 2; the `retrofit progress selftest` table of `tools/memory-tree/kit.toml` holds a
  `guard` line; and `python leg_factory.py --check` in `tools/run-gates` exits 0.
  Red when: a self-test leg owes its `WHOLE_RUN` row or the retrofit leg its guard.
- **AC17** — When `grep -n "Shared seams" tools/codebase-map/gen_map.py tools/codebase-map/INVENTORY-DERIVATION.md`
  runs, it prints no instruction to write that prose; an edited map README survives `gen_map.py --write`
  with the `authored` line.
  Red when: an instruction to write refused prose remains, or authored bytes are overwritten.
- **AC20** — When `grep -c "LEG_MANIFEST" house_index.py` runs in `tools/codebase-map`, it prints 0, and
  `python gotchas.py --leg-names` in `tools/memory-tree` prints the manifest's leg names;
  `python house_index.py --fixture --plant slot` over a 9 KiB `## Matches` section prints at most 2 KiB
  (PINNED, S45) and `… <n> more`; and `python policy.py get reuse.house-index-dirs --explain` exits 0,
  its stderr line `policy: reuse.house-index-dirs · default · <reason>` (§8 F8).
  Red when: the index re-reads the manifest, copies agent text uncapped, or keeps conf keys.
- **AC21** — When `show Run` runs over the `x.go` plant of `gov_code.py`, it prints the floor's line and
  `where`'s hits.
  Red when: a bare name answers a false `none`.
- **AC22** — When `python code_enrich.py --fixture --plant heredoc` reads a `#` line inside a heredoc above
  a function, it is no purpose.
  Red when: a string reads as a header.
- **AC23** — When `node tools/hooks/annotations-read.js` is piped a Grep payload with no `path` and a
  `cwd` of a fixture repository holding one note, it pushes that note; `python -c` calls
  `derive_read_paths("git show HEAD:a.py")` and gets `a.py`, and `python runlog.py read-paths` given
  that command on stdin prints `a.py`.
  Red when: a pathless Grep pushes nothing, or the two counters read reads two ways.
- **AC24** — When `set_region` is called with a body holding the open marker line, it raises naming
  the body line, in the canonical and in each copy the parity discovery finds.
  Red when: a body can write its own marker.
- **AC25** — When `python retrofit_progress.py --fixture --plant rename` renames a file holding three rows,
  `drained` reads 0.
  Red when: a rename reads as a drain.

## 7. Gates

`policy check` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `annotations-read self-test` · `recall floor` · `recall floor arms` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `foreign-prefix parity (every self-test at three prefixes)` · `every held leg is budgeted, every budget row resolves` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `encoding posture (text IO names its encoding)` · `playbook render selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `marker contracts` · `gotchas selftest` · `kit/dogfood doc parity` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `spawn-guard self-test` · `drift-audit selftest` · `format-guard self-test` · `hook destinations self-test` · `pre-push run-log line` · `review-join self-test` · `run-gates run-log line` · `runlog selftest` · `scratch-guard self-test` · `straggler-guard arms` · `tier2-review self-test` · `transition-audit arms` · `unattended-build self-test` · `verifier fan-out self-test` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC11 AC12 · the `defined-set` and `banner-insert` plants, the failing case staged by the rev-1 defined set and anchor · none
New arm: tools/playbook/adopt_instructions.py · covers AC7 AC8 · the `stale-copy`, `ignored-file`, `marker-body` and `repeat-under-refuse` plants, the failing case a captured marker-bearing body · none
New arm: tools/memory-tree/marker-contract.test.sh · covers AC24 · the marker-bearing body case, the failing case a `set_region` that writes it · none
New arm: tools/memory-tree/gotchas.py · covers AC15 · the `class-tag` arm, the failing case a `class.x` tag on a leg `x`'s `gate:` does not name · none
New arm: tools/hooks/annotations-read.test.sh · covers AC23 · the pathless-Grep payload, the failing case staged by `readCallPaths` skipping it · that suite's assertion count, raised by the arm
New arm: tools/lib/resolve-python.test.sh · covers AC8 · the `pin_hash_py` `PARITY_ROWS` row, staged by one byte changed in `instruction_units.py`'s copy · that suite's assertion count, raised by the row

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How is the log's rule restored after unit 25's S3 and S4?** Options: (a) restore the moved and
  re-keyed rows to their base bytes and positions, record each by an appended note; (b) keep them with a
  deviation naming the lifted rule. (b) needs an owner grant this run does not hold (veto 2). RESOLVED
  (agent, 2026-10-26, delegated): (a), rung 3, the one survivor. widens: none · relaxes: none
- **F3 — Where do `LIBRARY_VIEWS`, `GOTCHA_FIELDS` and the two house-index keys live?** Options: (a)
  catalogue keys read through `read_policy_value`; (b) conf keys, red under `policy check`'s shrink-only
  legacy list. (b) fails that leg (veto 1). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  report's sound fix. widens: none · relaxes: none
- **F4 — How do S17, S42 and S51 reach another kit's code, when a kit imports no sibling kit
  (TOOL-dGroundRules-1 §4)?** Options: (a) S17 carries `derive_pin_hash` inline under a `PARITY_ROWS`
  row, the rule's own path for shared code, and S42 and S51 run a verb this unit adds to the owning
  module, `gotchas.py --leg-names` and `runlog.py read-paths`, as subprocesses; (b) declared
  `requires_if` rows on the playbook, codebase-map and memory-tree descriptors, as
  `tools/memory-tree/kit.toml@d1b28e15:8` declares its own, keeping the in-process reads; (c) asks to the owning
  builds for the verbs. Both modules are this build's to edit, so (c) asks for nothing; (b) keeps an
  import the rule admits only as a graded declaration, where a verb needs none. RESOLVED (agent,
  2026-10-28, delegated): (a), rung 1 for S17, TOOL-dGroundRules-1 §4's inline carry, and rung 3 for
  S42 and S51, the option needing no admitted edge. widens: none · relaxes: none
- **F5 — How do S7's three restored duplicate ids meet the shrink-only `row-duplicates` ledger
  TOOL-dWitnessedBar-17 S1 made their pin?** Options: (a) `ratchet.py widen row-duplicates` with one
  reason record naming F2, the ledger's one admitted raise under `retrofit.widen`'s default
  `record-reason`; (b) restore the moved rows only and keep the re-keyed ids, which leaves R33's revision
  suffix on duplicates. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18 — F2's restoration whole, through the door the ledger names. widens:
  `row-duplicates` · relaxes: none
- **F6 — Does S31 red a `gate:` leg whose `tests` lacks `class.<name>` (D1)?** Options: (a) narrow S31
  to a tag naming another leg, asking for the tags; (b) tag every gated class in each `tools/*/kit.toml`. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) · admitted-by: principle.p18 — no reader
  needs the tags yet. widens: none · relaxes: none
- **F7 — Is "carries `gate:` or reads `partly-gated`" a red (D2)?** Options: (a) a `--report` observation;
  (b) a `--check` red writing `gate:` into records. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18 — a `gate:` needs a leg refusing the plant, no field write. widens: none · relaxes: none
- **F8 — What do the house-index keys read on gov (D3)?** Options: (a) the catalogue default `[]`, AC20
  reading the `default` source; (b) gov sets a listing. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18 — gov's conf sets neither, so (b) adds sections unasked. widens: none · relaxes: none
- **F9 — How is a list key read (D4)?** Options: (a) `many=True` on each kit's `read_policy_value`; (b)
  `get --json`, re-typing every scalar answer; (c) a second reader per kit. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) > (c)
  · pick: (a) · admitted-by: principle.p18 — one reader, scalar callers unmoved. widens: none · relaxes: none
- **F10 — What counts the ordinal (D5)?** Options: (a) the free ordinals over the unruled occurrences;
  (b) position among the unruled, which re-deals a ruled key. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18 — the one rule fixed in either ruling order. widens: none · relaxes: none
- **F11 — How is AC23's pathless Grep observed (D6)?** Options: (a) a hook probe and a `New arm:` in its
  suite; (b) the probe alone. RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18 — the arm keeps the skip from returning. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, 42
  MEDIUM and 11 LOW findings batched, split by write set from `TOOL-dLinkedLibrary-53`.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-59, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-10-28 · §2 S10 to S12, S17, S32 to S35, S42, S51 · §3 Edges · §4 Files touched · §6
  AC16, AC20, AC23 · §7 arm line · §8 F4 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 80, 81 and 82: the `Ruling` set is
  closed by the factory's per-kind `ruling` row and `read_record`'s refusal the door runs, not by
  TOOL-dTotalRecall-1's check, which reads no value; the legs of units 7, 9, 10 and 23 are declared at those units' passes with the `enforces` S32
  names and AC16 reads; and S17, S42 and S51 reach other kits by an inline parity copy and two
  subprocess verbs.
- rev-4 · 2026-12-03 · §2 S40 · §4 Evidence · §6 AC16 · §7 · the leg line names `spawn-guard self-test` for `agent-cap self-test`, the leg TOOL-dBoundRoles-25 renamed when it retired `agent-cap.js`, and that leg's guard `tools/workflows/replay_scorer.py` is met; the encoding-posture rows are cited by their ledger keys, not by line; AC16's probe passes the manifest path as an argument, not inside the `-c` text, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-5 · 2026-12-06 · §2 S25 · §3 Edges · §4 Files touched · §6 AC13 · D2: S25 is retired as moved to
  TOOL-dLinkedLibrary-5's S3, AC13 drops its bare-slug probe, and the edge from unit 5 and the
  `library_views.py` line name S26 alone; no other item renumbered, by the brief
  2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.
- rev-6 · 2026-12-07 · §3 Edges · the Edges block gains the bullet mirroring TOOL-dLinkedLibrary-107;
  no S-item moved, their re-alignment owed when this unit is next, by the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief, item E3.
- rev-7 · 2026-12-07 · §3 Edges · the edge from TOOL-dLinkedLibrary-107 names its stamp and empty-line
  skip alone: that unit no longer puts the `budget` arm on the bar, so S23 reads no bar case from it;
  no S-item moved, by TOOL-dLinkedLibrary-107's rev-3 and the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-107-divergence-brief, item R1 · section 7 · the leg line gains
  `annotations-read self-test`, the leg unit 7 landed, whose guard names `tools/memory-tree/annotations.py`, by
  the main loop.
- rev-8 · 2026-12-08 · section 2 S33 · section 3 Edges · S33 no longer lands TOOL-dLinkedLibrary-9's
  dossier claim, check-leg chunk or pin, budget and ceiling rows, which that unit's S4 now lands
  (its rev-6, section 8 F5), and keeps the selftest leg's `WHOLE_RUN` row; the edge from unit 9 says
  so; by TOOL-dLinkedLibrary-9's rev-6 and the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief,
  items D1 and D3. S32's sentence that S33 edits those declarations, and the S33 cites on the
  `tools/memory-tree/kit.toml` and dossier lines of section 4 Files touched, are owed to this unit's
  next revision.
- rev-9 · 2026-12-13 · sections 1, 2, 3 Edges, 4, 5, 6, 7, 8 F5 added and resolved, 9, 10 · every S row
  checked at `4f18f76e3`, by the brief 2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief. B1: S4, S5,
  S9 to S12, S19, S20, S22, S23, S28, S32, S36, S39 to S41, S43, S46 and S49 dropped as HELD, each naming the
  unit and commit holding it; S3, S6, S7, S13, S15, S24, S34, S35, S44, S45, S47 and S50 narrowed; S14,
  S17, S21, S37, S48, S51 and S52 re-cited to the names the tree holds (`check_marker_line`,
  `derive_paragraph_key`, `set_region`); the ACs of the held rows, AC2, AC5, AC6, AC10, AC18 and AC19, removed, the rest keeping their numbers;
  rev-8's owed S32 and Files-touched cites settled by S32's drop. B2: the open rows fit under the
  ceiling, so no split fork; the size falls with the drops. B3: no open row edits a line
  `memory/project/dead-path-waivers.txt` keys, said in section 4 Files touched. B4: no clause waited on
  TOOL-dLinkedLibrary-57 or -58. Retirement is no live fork, rows remaining. Edges: each bullet re-worded
  to the rows still open, no mirror moved.
- rev-10 · 2026-12-13 · sections 1, 2, 4 to 7, 8 F6 to F11 added and resolved, 9 · by the brief
  2026-12-13-prompt-TOOL-dLinkedLibrary-52-divergence-brief, D1 to D6: D1 S31 narrowed (F6); D2 S30 an
  observation (F7); D3 S44's docs in section 4, AC20 reading `default` (F8); D4 `many=True` (F9); D5
  S16's ordinal (F10); D6 AC23's probe and arm (F11). The held rows folded into one bullet first; it
  fits the ceiling, no split. S7, S8, AC4 and the asks are the main loop's (section 4).

## 10. Reuse audit

Every open item extends the seam its finding names: `derive_kappa`'s module and its `derive_settled`,
`read_trailer_edges`, `corpus_ids.walk` through `tools/memory-tree/gotchas.py#load_defined_ids`,
`derive_pin_hash`, the region writer `set_region`, `carry_renames`, the leg factory, `ratchet.py widen`,
`read_policy_value`, `tools/memory-tree/gotchas.py#load_leg_names`, `extract_comment_spans`, and
`_derive_program` and `_derive_segment` (§4 Evidence); no item mints a second
implementation of any. No existing seam fits S51's function beyond runlog's segment classifier it
extends: the hook's `scanShellPaths` is the second reading S51 removes. The reuse scout ran for no unit
here (`task:reuse`: not searched).

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=cmd:230af71158e8:5e31f5cf5144 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-52

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@536fc3dd362c class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:6be40e078100:5e31f5cf5144 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-52

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-5-prompt-writer.md]
