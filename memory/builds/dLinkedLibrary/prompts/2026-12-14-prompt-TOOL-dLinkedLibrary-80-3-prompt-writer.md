**Serves:** log TOOL-dLinkedLibrary-80
**Caused-by:** TOOL-dLinkedLibrary-80

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-80

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-80 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-3-prompt-writer.md role-sha=05124eca6a8e task-sha=477d2fbc6c7d -->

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
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-80`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:39d87a4bf0a9 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-80`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-80.md` (rev-4) to rev-5 at the run
branch's head `7834c75f9`. Rev-4 keeps S5, S6, S11, S14, S19 and S20; two of the units it leans on have since moved. The
status stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired,
carries no row, and if none is left to build, retire the unit instead, as units 57 and 75 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
- **R1 — unit 75 retired WONTDO at rev-3.** Its section 8 F2 records why: the AC1 predicate prints nothing over
  `tools` and `memory/map`, no `.reuse.toml` part is tracked under `memory/map`, and
  `tools/memory-tree/reuse_entries.py` already compares each part's tag exactly with its stem. Rev-4's S5, S6 and
  AC3 wait on a pass of unit 75 that will not run, and its consumes-from bullet names a scratch plant 75 no longer
  has. Re-decide each of those rows on the tree as it stands.
- **R2 — unit 74 is CLOSED, merged at `7834c75f9`.** Its S14 built the `refile-later-date` plant
  (`tools/memory-tree/reuse_entries.py#check_refile_plant`) that rev-4's S14 tips; read it as built and re-read S14.
- **R3 — every other row.** Re-observe S11, S19, S20 and each criterion at `7834c75f9`: a criterion already green there
  carries no row. Say whether unit 86's consumes-from-80 bullet still reads true, and name a moved mirror in the
  return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-5 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
- Unit 80 is at rev-5, or WONTDO with its retirement recorded in section 8; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-80` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md@82085ff549a3 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 80; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-80.md@97b2cb3faf1c class=claimed -->

```
# TOOL-dLinkedLibrary-80 — the spec audit of units 65 to 74: its medium and low findings, batched

**Status:** DEFERRED · rev-4 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 32 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-80-deviation-801.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-80-deviation-801.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-79 |

<!-- /gen:spec-records -->


## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
24 MEDIUM and 6 LOW findings (PINNED by that record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them into
one batch unit, and this is it; each finding is its own scope row by report id, S1 to S30.

**Rows left to build at rev-4.** Rev-4 re-read every row against the run head `4594a443c`, after units 66
and 68 went WONTDO, units 64, 67, 69, 70, 71 and 72 closed, and unit 74 moved to its rev-6 contract. Six
rows stay to build: S5, S6, S11, S14, S19 and S20, each observed by its criterion in §6. The other
twenty-four rows are held by the built tree or by a sibling's own criterion, or went with a WONTDO unit,
and §2's table names which for each (all counts DERIVED from §2). The unit builds after every unit it
repairs (order 32), so S5 and S6 re-run unit 75's predicate after its pass and S14 extends a plant unit
74's pass writes.

One unit and not two: the six rows write three kits and one dossier folder, each a few lines, and no split
by `doc.build-method#m6-passes-commits-parallelism` leaves a write set worth a pass of its own.

## 2. Scope (IN)

Each row of rev-3, re-read at `4594a443c` by this revision's probes (§4 Evidence). A row that does not
stay is NOT OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's
acceptance ledger copies its line.

| Row | Id | At `4594a443c` | Evidence |
|---|---|---|---|
| S1 | 1 | held by unit 64 | Unit 64 rev-7 S13 took the population `git grep -l '^# >>> region_py' -- tools skills`, and its ledger's AC10 line exec'd every listed copy. AC1 has no row. |
| S2 | 11 | held by unit 64 | The same pathspec leaves `memory/` out: the unscoped grep lists the unit 18 spec and four prompt records, the scoped one lists none of them. |
| S3 | 27 | held by unit 64 | Unit 64 built the refusal on `tools/lib/region.py#set_region`, not `splice_region`: each copy's `set_region` raised `RegionError` under the rule `body` over `<open>x` (its ledger, AC10). |
| S4 | 2 | held by the lander | No unit pass moves a version: `tools/push-main.sh@a997008885a5:27` mints at the landing through `tools/govkit/govkit.py#cmd_mint`, so a branch owes no bump. AC2 has no row. |
| S5 | 12 | stays, narrowed | Built below; unit 75 rev-2 is unbuilt. |
| S6 | 41 | stays | Built below. |
| S7 | 10 | held | Unit 74 rev-6 holds its S23 and runs no render, so no mode-less command is left to correct; §7 keeps `codebase-map coverage + freshness`, which reds a stale render. AC4 has no row. |
| S8 | 26 | held | The same: §4's Files touched names `symbols.json` where a row adds a function, and no rev-4 row is designed to. |
| S9 | 28 | held by the lander | `tools/govkit/govkit.py#cmd_mint` moves every carrier of a minted value through `tools/govkit/govkit.py#write_version_carriers`. AC5 has no row. |
| S10 | 40 | goes with unit 74's held rows | Unit 74 rev-6 declares no arm in `tools/check-microformats.test.sh` or `tools/run-gates/run-gates.test.sh`, so no floor owes a rise. AC6 has no row. |
| S11 | 22 | stays | Built below (§8 F3). |
| S12 | 21 | held by unit 67 | Unit 74 rev-6 holds its S7: the observed run is headed by `tools/memory-tree/gotchas.py#resolve_observed_argv`'s resolved bash, so no grandchild runs in another namespace (§8 F3). AC8 has no row. |
| S13 | 43 | held by unit 67 | Unit 74 rev-6 holds its S8 the same way; a missing pidfile fails the case's `read(pidfile)` as an exception, never a pass (§8 F3). AC9 has no row. |
| S14 | 42 | stays, rewritten | Built below, on unit 74 rev-6 S14's part read (§8 F4). |
| S15 | 4 | held | `memory/map/generated/symbols.json` lists `resolve_observed_argv` under `tools/memory-tree/gotchas.py`. AC11 has no row. |
| S16 | 15 | held by unit 67 | `tools/memory-tree/gotchas.py#resolve_observed_argv` catches `mod.Problem`, the class `tools/memory-tree/corpus_ids.py#resolve_bash` raises, and unit 67's ledger AC1 read an unusable `GOV_BASH` as `unobservable` with that text (§8 F3). AC12 has no row. |
| S17 | 37 | held by unit 67 | The same ledger line observes S17's path; its regression case is §8 F3's. |
| S18 | 20 | held | The third resolution rule is gone: `tools/memory-tree/corpus_ids.py#resolve_bash` and `tools/govkit/upgrade_steps.py#resolve_bash` both run a copy of the `resolve_bash_py` block (`tools/lib/resolve_bash.py#scan_bash`), and `tools/govkit/upgrade_steps.py#resolve_shell_argv` now refuses where rev-3 said it returned the argv unchanged. AC13 has no row (§8 F2). |
| S19 | 14 | stays, re-cited | Built below, on `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line`, which unit 70 S2 lifted out of `read_map_cli`. |
| S20 | 38 | stays | Built below. |
| S21 | 13 | held by unit 55 | Unit 66 is WONTDO, superseded by unit 55 rev-3, whose arm drops every line naming the source path before it greps `region` (`tools/check-microformats.test.sh@9257c2dc603b:246`), and unit 65's case reads `region_sh block is absent` (:252). AC15 has no row. |
| S22 | 23 | held by unit 55 | The arm writes one copy, the awk strip step at :240-244, and no inserted-line copy. AC16 has no row. |
| S23 | 24 | goes with unit 68 | Unit 68's row-grammar read of `derive_log_departures` is never built; `tools/memory-tree/decision_rubric.py` already reads `row_grammar.derive_row_re` at the call, and its one pattern is a ruling's. AC17 has no row. |
| S24 | 39 | goes with unit 68 | `git grep -l 'derive_log_departures\|log-diff' -- tools` prints nothing, so no call into `row_grammar` exists to catch. AC18 has no row. |
| S25 | 6 | held by unit 55 | The arm's comment (:225-228) says it observes exit 2 with a line only an absent reader prints, the source line's error excluded. AC19 has no row. |
| S26 | 7 | goes with unit 74's held S4 | Unit 74 rev-6 holds S4 on unit 43's header (`tools/check-microformats.sh@c4bb01b2f8d7:29`) and keeps no AC2, so no criterion reads the phrase. AC20 has no row. |
| S27 | 17 | goes with unit 74's held S4 | The same. |
| S28 | 8 | held | Unit 74 rev-6 AC17 reads its pointer with `^#`, anchored on a comment line. Its S24 is held, and the staged red cannot move: `run_command` writes output to a file, so a copy calling `proc.kill()` returned `TIMEOUT` in about 1 s too (DERIVED, this revision's probe). AC21 and AC22 have no row. |
| S29 | 3 | held by unit 64 | Unit 64's ledger S6 line: its pass landed no `resolve_bash` call, the one product call sitting in `tools/memory-tree/gotchas.py#resolve_observed_argv`. AC23 has no row. |
| S30 | 16 | held by units 71 and 72 | `grep -c` over `help/adopt.md` prints 1 for each of AC24's six tokens (DERIVED), written by unit 71's `a1722d0d2` and unit 72's `b485c5a2a`, not by unit 63. AC24 has no row. |

- **S5** — id 12, M3, narrowed. Unit 75 is the one tag writer left: units 19 and 60 closed with no
  hyphenated tag, and unit 74 rev-6 rewrites no tag. After unit 75's pass, its S1 predicate, re-run at
  this pass's tip over `tools` and `memory/map`, prints nothing; a tag it prints is rewritten as 75 S2
  states. Observed by AC3.
- **S6** — id 41, M3. The predicate's red is shown at this pass too, not assumed from 75's: over a scratch
  plant it prints `unit.reuse.run-gates-2` and not `unit.reuse.run-gates.2`. Observed by AC3.
- **S11** — id 22, M7. The inline-parity loop (`tools/lib/resolve-python.test.sh@ea643db99e4e:666`, over
  the rows at :461) gains a free-name arm: for every `*.py` file holding a block of a parity row, the
  canonical included, it reads each block with Python's `symtable` and reds on any name the block
  references at global scope that neither the block binds, the host binds at module level, nor `builtins`
  holds, naming the row, file and name. A host with a star import is red, named, never passed. Observed by
  AC7.
- **S14** — id 42, M10, rewritten. Unit 74 rev-6 S14 refuses a `propose` when a live record proposes the
  same part, the part read from the record's title line. The `refile-later-date` plant that S14 adds to
  `tools/memory-tree/reuse_entries.py#PLANTS` gains a tip: with a live record proposing `alpha.12`,
  `propose` of `alpha.1` writes its record and exits 0. The compare stays whole-part equality, so
  `codebase-map.1` never collides with a live `codebase-map.12`. Observed by AC10.
- **S19** — id 14, M14. `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line` strips no BOM: line 1
  reaches `tools/govkit/govkit.py#parse_conf_assignment` with its BOM, so a BOM-led first-line assignment
  assigns nothing, as bash assigns nothing and as `tools/govkit/steps/inherited_red.py` already reads it.
  `read_map_cli` and `render_conf` read the line through it, so a BOM-led lookup value is neither
  witnessed nor re-pointed, and the docstring's BOM clause is rewritten to say so. Observed by AC14.
- **S20** — id 38, M14. Every input variant of unit 69's AC1 is compared with bash's output on the same
  bytes: a BOM before a first-line assignment reads `None` where bash leaves `MAP_CLI` unset, and a BOM
  before a comment leaves later lines read. The CRLF parity is recorded as measured, on node d's bash 5.3.9
  and on GNU bash 5.3.15 (x86_64-pc-cygwin) on 2026-12-13 (PINNED), each reading a line without its CR,
  and claimed for no other bash. Observed by AC14.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 75 to 79, one per id.
- Re-opening any unit's design: each row corrects the built code or a criterion's observation, or records
  where the finding lands.
- A gate per left-shift the report proposes: every row lands on an existing arm, plant or reader, the
  free-name arm of S11 excepted, which is M7's own fix.
- Any row §2 names held or gone: its pass writes nothing for it.
- Unit 74's duplicate refusal itself: its rev-6 S14's.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-74` — S14's duplicate refusal and its `refile-later-date` plant, which S14 extends; S16's copies and constants, now unit 64 rev-7 S13's, and S4's header, S7 and S8's pidfile checks, S21's pointer, S23's render and S24's re-observation, held at `4594a443c`, so S1 to S4, S7 to S10, S12, S13, S15 and S26 to S28 are held or go (ids 1, 11, 27, 2, 10, 26, 28, 40, 21, 43, 42, 4, 7, 17, 8)
- **consumes-from** `TOOL-dLinkedLibrary-75` — the hyphen-admitting predicate and its scratch plant, which S5 and S6 re-run at this tip (ids 12, 41)
- **consumes-from** `TOOL-dLinkedLibrary-66` — the stripped-block arm, its assertion and its comment, which unit 55 rev-3 carries, so S21, S22 and S25 are held (ids 13, 23, 6)
- **consumes-from** `TOOL-dLinkedLibrary-67` — `resolve_observed_argv` and the `observe-tree-hang` plant, which hold S12, S13, S16, S17 and S29; S18 is held by the one `resolve_bash_py` rule (ids 43, 15, 37, 20, 3)
- **consumes-from** `TOOL-dLinkedLibrary-68` — the row-grammar read of `derive_log_departures` and the `log-diff` plant, never built, so S23 and S24 go with 68 (ids 24, 39)
- **consumes-from** `TOOL-dLinkedLibrary-69` — `read_map_cli` and AC1's variants, read through unit 70's `read_map_cli_line`, which S19 and S20 correct (ids 14, 38)
- **consumes-from** `TOOL-dLinkedLibrary-71` — S5's page paragraph, which holds S30 (id 16)
- **consumes-from** `TOOL-dLinkedLibrary-72` — S5's page paragraph, which holds S30 (id 16)
- **consumes-from** `TOOL-dLinkedLibrary-64` — S6's `--observe` resolution and S13's `set_region` population, which hold S29 and S1 to S3 (ids 3, 1, 11, 27)
- **hands-off** `TOOL-dLinkedLibrary-86` — S1, S4, S9 to S12, S23, S28 and S30 with their criteria, and §10's recall line, which unit 86 corrects; at rev-4 only S11 and §10 stay to build here, the rest held or gone (ids 2, 16, 22, 40, 3, 4, 18, 6, 12, 14, 15, 39, 26, 27, 10, 28, 41, 23, 11 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

Each probe ran on 2026-12-13 at `b9314566b`, whose `tools`, `skills` and `help` trees differ from
`4594a443c` in `tools/memory-tree/README.md` alone (DERIVED, `git diff --stat`).

- S1 to S3: `git grep -l '^# >>> region_py' -- tools skills` lists the canonical `tools/lib/region.py` and
  eight copies (DERIVED), the unit 64 ledger's population; the unscoped grep adds only records under
  `memory/builds/`.
- S4, S9: unit 64's pass changed `region_py` copies in six kits and moved no version constant
  (DERIVED, `git diff 040f241b8 94d659a85`); the push-main comment cited in §2 says a branch owes no bump.
- S5, S6: unit 75's predicate prints nothing over `tools memory/map` at the head; 75 rev-2 S2 would
  rewrite what it prints, so the re-run waits on 75's pass.
- S11: no `symtable` read exists under `tools`. A scratch read over every tracked `*.py` holding a block of
  a Python parity row read 205 blocks and named no unbound name (DERIVED, this revision's probe); over a
  scratch copy of `gotchas.py` with `import signal` deleted it named `signal` and `run_tree_kill_py`.
- S12, S13: the case's `read_pid_alive` reads the pid as a `tasklist` token
  (`tools/memory-tree/gotchas.py@d31ba7654a75:2181`), so a colliding foreign pid reads alive and reds the
  case; no namespace is left in which a live grandchild reads dead.
- S14: unit 74 rev-6 S14 reads the part from the title line `tools/memory-tree/reuse_entries.py#render_proposal_record`
  writes, and its AC10 plants a same-part re-file only, so a prefix test its pass writes reads green.
- S19, S20: `read_map_cli` over `\xef\xbb\xbfMAP_CLI="x.py"` returned `x.py` where bash 5.3.15 left
  `MAP_CLI` unset; a BOM before a comment line and CRLF line ends both read `x.py` under bash and the step
  alike (this revision's probe).
- S28: a scratch copy of `tools/run-gates/regen.py` with its `run_tree_kill(proc)` call replaced by
  `proc.kill()` returned `TIMEOUT` over `bash -c "sleep 5 & wait"` with a bound of 1, as the unmodified
  copy did, because `tools/run-gates/regen.py#run_command` hands `Popen` a `TemporaryFile`.

### Files touched (estimate)

- `memory/map/features/`: S5, a tag the predicate prints
- `tools/lib/resolve-python.test.sh`: S11
- `tools/memory-tree/reuse_entries.py`: S14's plant tip
- `tools/govkit/steps/retire_reuse_lookup.py`: S19
- `memory/map/generated/symbols.json`: re-rendered where a row adds a function
- this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`: every row, the held lines
  included, and S20's measured parity

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling promotes every minor and folds
  none.
- **S19 by refusing a BOM-led conf with exit 1.** Unit 69 exists to read `MAP_CLI` the way bash reads it;
  a refusal is a third reading neither bash nor the kit gives.
- **S11 by a gotchas-only case.** It guards one block in one host; the class is every Python copy of
  every row.
- **S14 by rev-3's whole-token regex.** Unit 74 rev-6 S14 compares the part read from the title, which no
  regex sits beside; the tip observes that compare.

## 5. Production-readiness checklist

- security — S14 stops a false refusal of a legitimate proposal; S19 stops the witness grading a value
  the kit never sees.
- perf / scale — S11 adds one `symtable` read per Python copy of a parity row to the resolver suite.
- error / empty / loading states — S11 names a star-import host rather than passing it.
- observability — S11 names the row, file and name; S14's tip names the part it writes.
- risks — S11 can red a host that binds a name dynamically; such a host is named, and the fix is an
  explicit binding. S19 leaves a BOM-led lookup value un-re-pointed, as bash never reads it.
- testing — AC3 by probe and scratch plant, AC7 by suite arm and scratch copy, AC10 by plant, AC14 by
  probe against bash.
- migration — S5's tag rewrite, in its own commit, where the predicate prints one.
- user docs — N/A: no row changes a page under `help/`.

## 6. Acceptance criteria

- **AC3** — When unit 75's predicate `git grep -nE 'unit\.reuse\.[A-Za-z0-9_-]+-[0-9]+([^0-9A-Za-z_]|$)'
  -- tools memory/map` runs at this pass's tip it prints nothing, and in a scratch repository under
  `%TEMP%/rt80` holding `unit.reuse.run-gates-2` and `unit.reuse.run-gates.2` it prints the first line
  only.
  Red when: a hyphenated tag survives unit 75's pass, or the predicate is green on its planted case.
  fixture: the predicate is unit 75's, re-run after its pass lands.
- **AC7** — When the free-name read S11 adds is run by hand with `python -I` over every `*.py` file holding
  a parity row's block, it names no unbound name; over a scratch copy of `gotchas.py` with its `import
  signal` deleted, it names `signal` and the `run_tree_kill_py` row.
  Red when: a block's free name is unbound in any Python host.
- **AC10** — When `python tools/memory-tree/reuse_entries.py --fixture --plant refile-later-date` runs, the
  tip proposing `alpha.1` while `alpha.12` is live writes its proposal and exits 0, and re-filing
  `alpha.12` while it is live exits 2 naming the record; the run prints `PASS`.
  Red when: a part whose name prefixes a live part's is refused.
  fixture: the plant is unit 74's, written by its pass; absent until that pass lands.
- **AC14** — When `python -I -c` loads `tools/govkit/steps/retire_reuse_lookup.py` by its path and calls
  `read_map_cli` on a BOM before `MAP_CLI="x.py"`, on a BOM before a comment line and that assignment,
  and on the assignment with CRLF, it returns `None`, `x.py` and `x.py`, and `bash -c '. <file>; printf
  %s "${MAP_CLI-UNSET}"'` prints `UNSET`, `x.py` and `x.py` for the same bytes under `%TEMP%/rl80`.
  Red when: a BOM-led first-line assignment reads as assigned, as it did in this revision's probe, or any
  result differs from bash's.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `build-index selftest` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `kit version markers` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/lib/resolve-python.test.sh · covers AC7 · the free-name read over every Python copy of every parity row, the failing case staged by deleting `import signal` from a copy of gotchas.py · none
New arm: tools/memory-tree/reuse_entries.py · covers AC10 · the `refile-later-date` plant's prefix tip, the failing case staged by a prefix match in place of the part compare · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does S18 close the third-resolver record (id 20)?** Options: (a) `gotchas.py` carries the
  canonical `resolve_bash_py` block inline, graded by its parity row, in place of `corpus_ids.resolve_bash`;
  (b) the resolver keeps 67's `corpus_ids.resolve_bash` and its docstring names the two resolvers it
  mirrors and `TOOL-dSettledRoster-6`, so the ask's convergence finds this caller by `git grep`. (a)
  reverses 67 §4's rejection of a second resolution rule in the memory-tree kit, which §3 above keeps out
  (veto 1), and its fall-through on an unusable `GOV_BASH` drops S17's named failure. RESOLVED (agent,
  2026-10-27, delegated): (a) is out and (b) is picked, rung 3, the most feature-rich survivor; the
  probe's strength stays `TOOL-dSettledRoster-6`'s to converge for every caller at once. widens: none ·
  relaxes: none. At rev-4 the fork has no subject: both resolvers run the one `resolve_bash_py` rule, so
  S18 is held (§2).
- **F3 — A row whose finding the built code closes, but whose regression guard no unit built: build the
  guard, or hold the row?** It governs S12's image read, S13's identity twin and pidfile wait, S16's catch
  and S17's `observe-no-bash` case, and S28's staged kill; S11 is the case that differs. Options: (a) hold
  each of those rows and build no guard, and build S11's free-name arm; (b) build each guard here as well.
  In each held case the cause the finding names is gone from the code §2 cites: no namespace hides a
  grandchild, the catch names the sibling's class, output goes through a `TemporaryFile`. So (b)
  re-observes a defect with no code left to carry it, and the charter's yagni rule and §3's non-goal of a
  gate per left-shift veto it, as unit 74 rev-6 §8 F4 vetoed the same guards. S11 differs: its population
  is every Python copy of every parity row, which grows each time a block is inlined, and no arm reads a
  copy's free names; holding it leaves the class ungated, which the charter's class rule vetoes.
  RESOLVED (agent, 2026-12-13, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — S14 now that unit 74 rev-6 S14 compares the part read from the title?** Options: (a) rewrite S14
  as a tip of 74's `refile-later-date` plant, a live `alpha.12` beside a proposed `alpha.1`; (b) drop S14
  and AC10, since 74's compare is equality. (b) leaves the finding's defect, a prefix match, staged by no
  arm, while 74's AC10 plants only a same-part re-file. RESOLVED (agent, 2026-12-13, delegated): (a), the
  most feature-rich option; it adds one tip to a plant and no implementation.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, 24 MEDIUM and 6 LOW
  findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test`, whose guard `tools/roles/roles_lib.py` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-13 · §1, §2 S1 to S30, §3 and its Edges, §4, §5, §6 AC1 to AC24, §7, §8 F2 noted and F3,
  F4 added and resolved, §10 · re-aligned at `4594a443c` by the brief
  2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief. R1: of the rows completing the WONTDO units 66 and
  68, S21, S22 and S25 are held by unit 55 rev-3's arm, and S23 and S24 go with 68. R2: against unit 74
  rev-6's hands-off bullet, S1 to S3 are held by unit 64 rev-7 S13, S7, S8, S10, S12, S13, S15 and S26 to
  S28 are held or go with 74's held rows, and S14 stays, rewritten onto 74 rev-6 S14 by F4. R3: S1 to S3
  and S29 are held by unit 64, S16 to S18 by unit 67 and the one `resolve_bash_py` rule, S30 by units 71
  and 72, and S19 and S20 stay, re-cited to unit 70's `read_map_cli_line`. R4: S5 and S6 stay contingent
  on unit 75 rev-2, the writers narrowed to 75. R5: S4 and S9 are held by the lander's mint, and S11
  stays by F3. R6: Edges re-worded in place, no bullet added or lost, so no sibling's mirror moved. Six
  rows stay to build: S5, S6, S11, S14, S19 and S20, observed by AC3, AC7, AC10 and AC14.

## 10. Reuse audit

No reuse scout record names this unit, and the recall query below returned no record (this revision's run), so the seams below are this revision's reading of the code, and no
existing seam fits beyond them: S5 and S6 re-run unit 75's predicate and its rewrite rule; S11 extends
the parity loop of `tools/lib/resolve-python.test.sh` with Python's `symtable`; S14 adds a tip to the
`refile-later-date` plant unit 74 writes into `tools/memory-tree/reuse_entries.py#PLANTS`; S19 edits
`tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line` in place, taking the BOM reading
`tools/govkit/steps/inherited_red.py` already gives; S20 records a measurement. No row mints a second
implementation of any.

Recall terms used: `python tools/memory-recall/query.py "how does a conf reader match what bash leaves set when a line opens with a byte order mark" --terms "bash parity conf reader BOM first line assignment MAP_CLI sourced unset inline block free name host binds"`
```

### task:reuse

<!-- gov:fact key=cmd:80a98d406efd:f95c011cf8ed class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-80

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@eb33b7e1aed9 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:b9dff207c5d5:f95c011cf8ed class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-80

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-3-prompt-writer.md]
