**Serves:** log TOOL-dFreeFlow-3
**Caused-by:** TOOL-dFreeFlow-3

# gov-spec-writer handoff — TOOL-dFreeFlow-3

<!-- gov:handoff role=gov-spec-writer build=dFreeFlow unit=TOOL-dFreeFlow-3 item=- path=memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-4-spec-writer.md role-sha=727020cd4553 task-sha=d7967cd57873 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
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

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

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
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve)

## Return

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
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
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dFreeFlow
- unit: TOOL-dFreeFlow-4 · spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md
- brief: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFreeFlow`, unit `TOOL-dFreeFlow-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fold the one deviation record that brief:goal names into the spec of TOOL-dFreeFlow-3 under memory/builds/dFreeFlow/spec/, as a fold of a CLOSED spec. Make one rev bump, add one section 9 line naming the record by its file stem, and rewrite the section its Departs from names so that it agrees with its After.

Framed by: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-3-prompt-writer.md task-sha=055821fd4a9b

### brief:prompt

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
The pass of TOOL-dFreeFlow-3 committed one deviation record under `build.divergence: proceed-recorded`. Fold it
into the unit's spec beside the next dispatch, as the unit's own fold order says, and return.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
FOLD: the pass of TOOL-dFreeFlow-3 at `a5868d60e` committed one deviation record, `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-3-deviation-1.md`. Fold it into the
spec of TOOL-dFreeFlow-3: one rev bump, one section 9 line naming the record by its file stem, and each section its
`Departs from` names rewritten to agree with its `After`. Change no status and no criterion's label or number.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
1. `2026-12-14-build-TOOL-dFreeFlow-3-deviation-1`, editorial: section 4's Files touched omits `.claude/roles.json`,
   which the pass commits because the roles render rewrites the `gov-spec-writer` row's `role-sha` [planned
   TOOL-dFreeFlow-3]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
Definition of done:
- D1 Under `build.divergence: proceed-recorded`, the default, a builder handed a spec that misstates a path, a symbol, a count or a line commits its unit with one deviation record per mismatch, in dTrueNorth's record grammar, and returns `committed`; no spec revision and no re-dispatch happens before the commit.
- D2 Under `build.divergence: hand-back`, the same fixture returns `returned` as the base does, so today's behaviour stays one key away.
- D3 The deviation join covers every build's units, not only dClosedLoop's chain: a pass that departs from its spec with no deviation record reds at the close.
- D4 The close lists every deviation record whose Risk is loosening or breaking and files one ask per record naming the unit, the record and a revert recipe; it never refuses the landing for them. The spec writer folds the recorded deviations into the spec after the pass, as a records commit that blocks no builder.
- D5 A builder handoff carries its spec as a fact line naming `path@blob` and no spec content; the card's body is not copied in and its sha is not pinned; the spawn guard still refuses a spec blob that moved and a card that does not route the unit.
- D6 The drag census is a committed instrument under `build/` with its numbers and the sha it ran at; each further drag it ranks is a unit of this build or an ask, none unaccounted.
- D7 Docs under `help/`, the roles, hooks, unattended and memory-tree kit READMEs and the `gov-builder` role text state the new behaviour and its limits; the full bar is green and the work is on `origin/main` through `tools/push-main.sh`.

Testing criteria, each observed red on the base first where the base can show it, then green:
- T1 A fixture unit whose spec names a renamed path and a wrong criterion count: the base's builder contract allows only a hand-back; the new one commits with two deviation records, and `--check-commit` grades the commit.
- T2 The same fixture under `build.divergence: hand-back` returns `returned`, identical to the base.
- T3 A planted pass that departs from a non-chain build's spec with no deviation record: the base's join reports nothing; the new join reds it at the close, and the same pass with its record is green.
- T4 A planted loosening deviation: the close's wrap-up names it and files its ask, and the landing proceeds.
- T5 The largest recorded builder handoff's unit, `TOOL-aTetheredBrood-46`, re-rendered: its `## Task` section is at most 150 lines, against 793 today. (DERIVED: the census)
- T6 A rendered builder handoff, then a card append: the base's spawn guard refuses the spawn as moved; the new one admits it. Moving the spec's blob still refuses it.
- T7 The drag census re-run at its recorded sha prints identical numbers.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suites of every kit touched, each run directly as its kit documents and outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`).
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md@b649f822e603 class=claimed -->

```
- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md@f858a8bbac08 class=claimed -->

````
# TOOL-dFreeFlow-3 — the close files an ask for each loosening or breaking deviation record, and the unit harness orders the spec fold beside the next dispatch

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 71ac11ee · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-3-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-3-deviation-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-3-deviation-1.md) | deviation | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-4 |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-4 |
| [2026-12-14-prompt-TOOL-dFreeFlow-3-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-3-2-builder.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-2-builder.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Under `build.divergence: proceed-recorded`, unit 2's builder keeps building past a spec mismatch and
commits a deviation record for it. This unit closes the loop on those records without stopping any
builder. The unattended `--close` files one ask for each loosening or breaking record of the build,
naming the unit, the record and a revert recipe, so the owner reviews them after the landing. It
never refuses the landing for them. After each pass, the unit harness orders the main loop to have
the spec writer fold that pass's records into the spec, as a records commit made beside the next
dispatch. This unit carries D4 and T4 of the brief.

## 2. Scope (IN)

- **S1** — A driver function, `write_deviation_asks <slug>`, in `tools/unattended/unattended.sh`.
  It reads every tracked deviation record of the build. For each record whose `Risk` is
  `loosening` or `breaking`, it files one HIGH ask through the existing `write_leg_ask`. The ask
  names the unit, the record's file stem and `git revert --no-edit <sha>` of the commit that added
  the record. It prints one line per record it reads and one count line, and returns 0 on every
  path. Observed by AC1, AC2 and AC3.
- **S2** — `verb_close` calls it once on a landing node, after every Definition-of-Done item is
  met and before the override parks and the phase write. Its result never changes the close's
  status. Observed by AC4.
- **S3** — The line prefix of `write_ask_rows` and `write_leg_ask` is read from `ASK_SAY`, which
  defaults to `gates-green`. Every existing caller prints what it prints at BASE. Observed by AC5.
- **S4** — `tools/workflows/unattended-unit.js` returns a `fold` string on every committed return
  with a well-formed `sha` whose `specPath` holds `/builds/<slug>/`. The string orders the main
  loop to list the deviation records the pass added and, where there are any, to have the spec
  writer fold them beside the next dispatch. The base the existing `nextAction` derives is
  computed once, as `passFrom`, and both keys read it. Observed by AC6, AC7 and AC8.
- **S5** — The two main-loop carriers state the fold. The `/build` Skill's stage 5 in
  `tools/roles/SKILL.template.md` and the dispatch bullet of `tools/unattended/VERBS.template.md`
  each gain one step acting on `fold`. The close step in the latter gains one sentence on the
  deviation asks. Both renders are re-rendered. Observed by AC9.
- **S6** — The spec-writer role admits the fold. The `never` line of
  `tools/roles/agents/gov-spec-writer.agent.md` reads `edits a CLOSED spec beyond a deviation fold`,
  and one body paragraph says what a fold changes. Its render `.claude/agents/gov-spec-writer.md`
  is re-rendered. Observed by AC10.
- **S7** — The docs. A new page `help/deviation-close.md` is added and indexed in `help/README.md`.
  `tools/unattended/README.md` gains a section on the close's deviation asks, and
  `tools/workflows/README.md` gains a bullet on `fold`. Observed by AC11.

## 3. Non-goals (OUT)

- The deviation record's grammar, its fields and their closed sets, which dTrueNorth owns. This
  unit reads records and never writes or edits one.
- The builder, `build.divergence`, the scratch-guard admission of a builder's record, the
  pass-commit grade, and the deviation join's population. All are unit 2's. The fold's revision
  joining its records is unit 2's population at work, not code here.
- `deviation.approval`, `deviation.gate` and every dDeclaredLoop design. The asks carry no
  approval: the owner approves a record with a decision row, or reverts its pass.
- Rewriting a record's `Follow-through` to the ask's id. The ask names the record, and the record
  is left as its builder committed it.
- The `asks-at-landing` freeze. Under `in-place` it is derived from HEAD before the close's writes,
  so the deviation asks are not in it, as the asks `gates-green` files today are not.
- The divergence hand-back route under `build.divergence: hand-back`, and the `diverged` key.
- A Definition-of-Done item for deviations. An item can be unmet, and D4 forbids that.
- `memory/guides/BUILD-METHOD.md`. M9's wrap-up already derives the asks a build filed from the
  index generator's `--asks --build <slug> --all`, so the deviation asks reach the wrap-up with
  no change to that carrier.
- Unit 4's handoff by reference. The fold renders its spec writer with whatever `handoff.py render`
  hands at the time.
- The landed-spec freeze dScopedBuild-2 plans, which is DEFERRED. The fold lands before the build
  does, so that freeze would not read it.

### Edges

- **consumes-from** `TOOL-dFreeFlow-2` — the records this unit reads. Under
  `build.divergence: proceed-recorded`, unit 2's builder commits each mismatch as a record at
  `<build>/build/<date>-build-<unit>-deviation-<n>.md`, departing from `<unit>@rev-N`, in its pass
  commit. Unit 2's join population also makes the fold's revision a member joined to those records.
  Without unit 2 no build outside the chain writes a record, so S1 files nothing and S4 orders
  folds that list nothing.
- **hands-off** external — the owner's approval or revert of each loosening or breaking record,
  after the landing, through the ask this unit files.

## 4. Design

### Where the code was read

The code was read at `820bb480`, the build branch's head. It holds BASE `71ac11ee` plus records
commits only, so every cited blob is BASE's.

| Fact | Where |
|---|---|
| The close returns on any unmet item before any write | `tools/unattended/unattended.sh@816b63a1:15291` |
| A hand-off node writes the bar's facts and refuses with `fail 105`; it lands nothing | `tools/unattended/unattended.sh@816b63a1:15297` |
| The last fact write before the override parks, then the parks, then the phase write | `tools/unattended/unattended.sh@816b63a1:15326`, `tools/unattended/unattended.sh@816b63a1:15327`, `tools/unattended/unattended.sh@816b63a1:15348` |
| Under `in-place` the close commits the whole index, so a staged ask rides its commit | `tools/unattended/unattended.sh@816b63a1:15027` |
| `gates-green` already files asks from inside the close and stages them | `tools/unattended/unattended.sh#write_inherited_asks` |
| The leg-ask factory: reuse across every tracked `BACKLOG.md`, then mint, write, read back and render | `tools/unattended/unattended.sh#write_leg_ask` |
| It was extracted at its second instance; its reuse key is `<form> <leg> <first word of text>` | `tools/unattended/unattended.sh@816b63a1:14330`, `tools/unattended/unattended.sh@816b63a1:14351` |
| The row writer's lines open `gates-green:` as literals | `tools/unattended/unattended.sh@816b63a1:14208`, `tools/unattended/unattended.sh@816b63a1:14349` |
| A red that lands is filed HIGH, and BLOCKER only when aged | `tools/unattended/unattended.sh@816b63a1:14245` |
| The driver resolves the memory-tree kit's `build_records.py` and runs it from the repository root | `tools/unattended/unattended.sh@816b63a1:17632`, `tools/unattended/unattended.sh@816b63a1:17719` |
| `build_records.py read <path>` prints `build-records: <path> · <Key>: <value>` per field, then each malformation | `tools/memory-tree/build_records.py#main` |
| The field regex, and `Risk`'s closed set | `tools/memory-tree/build_records.py@588abac6:190`, `tools/memory-tree/build_records.py@588abac6:237` |
| A revision member's address is `<unit>@rev-<the header rev before the commit>` | `tools/memory-tree/deviation_join.py@ba7b2224:732` |
| The audit-fold exemption is never asked of a CLOSED spec | `tools/memory-tree/deviation_join.py@ba7b2224:726` |
| A `prompts/` record whose Goal opens `DIVERGENCE:` is a hand-back member | `tools/memory-tree/deviation_join.py@ba7b2224:204` |
| The harness has one definition, no loop, no array method and no arrow | `tools/workflows/unattended-unit.js@231cd419:20`, `tools/workflows/unattended-unit.js#check` |
| `nextAction`'s base derivation, and `COMMIT_SHAPE` | `tools/workflows/unattended-unit.js@231cd419:547`, `tools/workflows/unattended-unit.js@231cd419:184` |
| The builder sets its spec CLOSED in its pass commit | `tools/workflows/unattended-unit.js@231cd419:474` |
| Stage 5 acts on `nextAction`, then on `diverged` with a revision record and a spec-writer spawn | `tools/roles/SKILL.template.md@3429b725:94`, `tools/roles/SKILL.template.md@3429b725:95` |
| The unattended dispatch bullet, and the close step | `tools/unattended/VERBS.template.md@989e577f:1385`, `tools/unattended/VERBS.template.md@989e577f:1532` |
| The spec writer may not edit a CLOSED spec | `tools/roles/agents/gov-spec-writer.agent.md@2cc08d6a:15` |

### The population, measured

Over the whole tree at `820bb480` on 2026-12-14 (PINNED), `git ls-files` lists 2465 deviation
records. Their `Risk` lines read 917 `editorial`, 1361 `additive`, 113 `stricter`, 64 `loosening`
and no `breaking`. Ten more lines are outside the closed set: `low` three times, `none` three
times, `neutral` and `widening` twice each. The largest build holds 286 records (DERIVED, `dDeclaredLoop`).
The close reads one build alone, so its cost is that build's count, and it spawns a reader only
for the candidates, never for every record.

### The close (S1, S2, S3)

A new function, beside `write_leg_ask`:

```bash
# TOOL-dFreeFlow-3 S1 - THE OWNER'S DEVIATIONS, filed at the close. One HIGH ask per loosening or
# breaking deviation record of the build, through the leg-ask factory, so a second close reuses it.
# WHAT IT DOES NOT CHECK: whether a record's risk is honest, or whether the owner approved it.
write_deviation_asks() { # slug -> 0 always; one line per record read, then the count line
  local slug=$1 ASK_SAY=deviations py d kr rec out risk stem unit sha n c=0 f=0
  ...
}
```

Its steps, in order:

1. `load_slug_class`. List the build's tracked records with
   `GIT ls-files -- ":(glob)$M/builds/$slug/build/*-build-*-deviation-*.md"`. `n` is their count.
2. Select the candidates with `GIT grep -lE '^- \*\*Risk:\*\* (loosening|breaking)[[:space:]]*$'`
   over the same pathspec. This is the field regex's shape for one key and two values. It is a
   selector only: the record's own reader decides.
3. Resolve python and the memory-tree kit's `build_records.py` as `run_recommend` resolves them.
   Where either does not resolve and a candidate exists, print one `deviations: not read —` line
   naming which, and return 0.
4. For each candidate, `run_bounded "$py" -B "$kr/$d/build_records.py" read "$rec"`, and take
   `risk` from its `· Risk: ` line. A record whose read gives another value is printed as
   `deviations: <stem> · Risk reads '<value>', not filed`.
5. Take `unit` from the stem, `<date>-build-<unit>-deviation-<n>`. Take `sha` as the oldest commit
   adding the path, `GIT log --format=%H --diff-filter=A -- "$rec" | tail -1`. A record in no
   commit is printed as `deviations: <stem> · in no commit, so no revert names its pass; not filed`.
6. Call `write_leg_ask "$slug" "$stem" "$risk deviation: record" "<text>" HIGH "<sev why>"
   "<keep why>"`, counting `c` and, on a 0 return, `f`. Its texts are these:

| Slot | Value |
|---|---|
| text | ``of unit <unit>; revert with `git revert --no-edit <sha>`, then the fold commit whose section 9 line names this record · accept the owner approves the record by a decision row naming <unit>, or the pass is reverted`` |
| SEV why | `a <risk> deviation landed with the build and awaits the owner's approval or revert` |
| KEEP why | `filed by the close for the owner's review of a deviation; outside this build's goal` |

7. Print `deviations: <n> record(s) of <slug>, <c> loosening or breaking, <f> filed or reused`,
   and return 0.

The ask row is therefore `- <id> · filed <date> · <risk> deviation: record <stem> of unit <unit>;
revert with ... · accept ...`. Its `accept` clause is a label `backlog.CLAUSE_LABELS` holds. Its
reuse key is `<risk> deviation: record <stem> of `, which is unique per record, so a second close
reuses the OPEN ask and writes nothing. A blank `ASKS_CMD` prints the rows the factory would have
filed and writes nothing, as it does for a held leg.

HIGH is the severity `write_inherited_asks` gives a red that lands. BLOCKER would read as a hold on
the landing, which D4 forbids.

**`ASK_SAY` (S3).** The literal `gates-green:` prefix of every line `write_ask_rows` and
`write_leg_ask` print becomes `${ASK_SAY:-gates-green}:`. Bash scope is dynamic, so the
`local ASK_SAY=deviations` in `write_deviation_asks` reaches both callees and no other caller.
No signature changes.

**The call (S2).** One line in `verb_close`, between the `RF_FACT` write and `i=0` of the override
parks:

```bash
  # TOOL-dFreeFlow-3 S2 - the deviation asks, filed on a landing node once every item is met. They
  # never refuse the close: the owner approves or reverts after the landing.
  write_deviation_asks "$slug" || :
```

That place is after the unmet return and after the hand-off node's refusal, so a refused close and
a node that lands nothing file no asks. It is before every phase write. The asks are staged, so
under `in-place` they ride the close commit, and under `primary` they ride the records commit the
close's OK line already names.

### The fold (S4)

Two constants are added before the `return`, with no new definition:

```js
// TOOL-dFreeFlow-3 S4 - THE PASS'S OWN START, derived once for `nextAction` and `fold`: `passBase`
// where given, else the builder's `base` where it is a commit and not the pass commit, else ''.
const passFrom = cfg.passBase !== undefined ? cfg.passBase
  : r && typeof r.base === 'string' && COMMIT_SHAPE.test(r.base) &&
    String(r.sha || '').indexOf(r.base) !== 0 && r.base.indexOf(String(r.sha || '')) !== 0 ? r.base : ''
const buildAt = String(cfg.specPath).indexOf('/builds/' + cfg.slug + '/')
const buildDir = buildAt === -1 ? '' : String(cfg.specPath).slice(0, buildAt + cfg.slug.length + 9)
```

`nextAction` reads `passFrom ? passFrom + '`' : '<rev>`, where the builder returned no usable base,
...'` in place of its nested ternary, and every byte it prints stays as it is.

`fold` is present when `r.committed` is true, `r.sha` passes `COMMIT_SHAPE` and `buildDir` is not
empty. One log line says `fold: ordered` or `fold: none —` with the reason. Its text, with `<B>` the
`buildDir`, `<u>` the `unitId`, `<from>` the `passFrom` or `<rev>` and `<sha>` the pass commit:

> Fold this pass's deviation records into its spec beside the next dispatch, never before it[, once
> the pass's worktree is merged back]. List them with `git diff --name-only --diff-filter=A <from>
> <sha> -- ':(glob)<B>build/*-build-<u>-deviation-*.md'`. When it lists none, there is nothing to
> fold. Otherwise write a fold record at `<B>prompts/<date>-prompt-<u>-fold.md`, numbered `-fold-2`
> and on past the first. It holds `**Serves:** research <u>`, `**Caused-by:** <u>`, `## The brief`
> and no `## The prompt`. Its Goal opens `FOLD:` and names each listed record by its path; its other
> four sub-heads are copied from the build's brief. Render the spec writer on it as a revision's is
> rendered, with `--input spec=<specPath> --input prompt=<that record>`, and spawn it in the
> background. When it returns, `git add` the spec and the fold record and commit those two alone,
> `git commit -- <specPath> <fold record>`, under the subject `records(<u>): fold <n> deviation
> record(s)`, ending in the trailer block `Pass: none` beside `Co-Authored-By:`.

The bracketed clause is present when `passBase` was given. The list is derived from the pass's own
commits, never from the builder's free text, so the fold reads no return field unit 2 adds. The
Goal opens `FOLD:`, not `DIVERGENCE:`, so the fold record is no hand-back member of the join.

**Why it blocks no builder.** The fold writes the folded unit's spec and one new `prompts/` record.
The next builder reads its own spec, and neither touches the run-state file, so the two are
disjoint by M6's three clauses. `git commit -- <paths>` commits only those paths and leaves another
pass's staged paths staged. Where the next pass builds in its own worktree, nothing is shared at
all.

**What the fold changes, and why the join reads it.** The spec writer bumps the rev once, writes one
section 9 line naming each record by its file stem, and rewrites each section a record's
`Departs from` names to agree with its `After`. It changes no status and no criterion's label or
number. The revision moves `rev-N` to `rev-N+1` after the unit's first pass. Unit 2's population
makes it a member addressed `<unit>@rev-N`, and the builder's records depart from that same address,
so they join it. The audit-fold exemption is never asked of a CLOSED spec, and a fold's section 9
line cites a deviation record and no spec audit, so nothing exempts it.

### The carriers (S5, S6)

- `tools/roles/SKILL.template.md`, stage 5: a new step after step 4 reads "on a return carrying
  `fold`, act on it as it says, beside the next dispatch and never before it". The step numbers
  after it move by one. The render is `.claude/skills/build/SKILL.md`.
- `tools/unattended/VERBS.template.md`: the dispatch bullet gains "A child return carrying `fold` is
  acted on as it says, beside the next dispatch: launching the spec writer is the act, and waiting
  on it is not." Close step 5 gains "On a landing node the close then files one HIGH ask per
  loosening or breaking deviation record of the build, its `deviations:` lines naming each; it
  never refuses for them, and the staged asks ride the close's records commit." The render is
  `memory/guides/UNATTENDED-VERBS.md`.
- `tools/roles/agents/gov-spec-writer.agent.md`: the `never` entry becomes `edits a CLOSED spec
  beyond a deviation fold — unenforced — its correction is a new unit`. One body paragraph is added
  after the spec-audit disposal paragraph: "A task whose Goal opens `FOLD:` names deviation records
  of a built unit: fold them into its spec, CLOSED or not, with one rev bump, one section 9 line
  naming each record by its file stem, and each section a record's `Departs from` names rewritten
  to its `After`; change no status and no criterion's label or number." The render is
  `.claude/agents/gov-spec-writer.md`, written by `python tools/roles/render_agents.py --write`.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `write_deviation_asks` | bash function | the lexicon's `sh.function` cell, `write` verb (checked with `--suggest`, OK) |
| `ASK_SAY` | bash variable, dynamic scope | none |
| `fold` | return key of the unit harness | none |
| `passFrom`, `buildAt`, `buildDir` | JS constants | none: the lexicon grades definitions |
| `deviations:` | driver line prefix | none |
| `<date>-prompt-<unit>-fold[-<n>].md` | `prompts/` record name | hygiene check 5's record grammar |
| `help/deviation-close.md` | help page | the `docs` leg |

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/unattended/README.md`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `tools/roles/agents/gov-spec-writer.agent.md`
- `.claude/agents/gov-spec-writer.md`
- `help/deviation-close.md`
- `help/README.md`

### Alternatives rejected

- **File through `gov_record.py new ask`.** It is the door for a hand-filed ask, and it dedupes by
  content key within one build. The close already files three kinds of ask through
  `write_ask_rows`, which reads each one back through `ASKS_CMD` and rolls it back on a miss. A second
  writer inside one verb would be two answers to one question.
- **A Definition-of-Done item.** An item can be unmet, and an unmet item invites an override. D4
  says the close never refuses for a deviation.
- **Read every record with `build_records.py read`.** That is one python spawn per record, 286 on
  the largest build. The `GIT grep` selector cuts the spawns to the candidates, 64 across the
  whole tree today.
- **Take the record list from the builder's return, or gate the fold on it.** Unit 2 adds a
  `deviations` return field, shape-checked, present only under `proceed-recorded`. It is still the
  list a role agent typed. The pass's own commits are the fact, and a record committed under
  `hand-back` would go unfolded behind a field that is absent there. So the list is derived from
  the commits, and `deviations` stays the builder's report beside it.
- **Fold before the next dispatch.** It would make every deviation a wait, which is the drag this
  build removes.
- **A driver verb that folds mechanically.** A fold rewrites a section to its record's `After`,
  which is a design act and the spec writer's.
- **Two units, the close and the fold.** The build README's roster and its M2 classification name
  one unit, and both halves consume one population: the deviation records a pass commits.

## 5. Production-readiness checklist

- **security** — The ask text is built from a record's file stem, which the record grammar's name
  rule bounds, a risk from a closed set, a unit id and a 40-hex sha. No record body reaches a
  tracked row. The `fold` string is built from `specPath`, `slug`, `unitId` and two shape-checked
  shas, as `nextAction` already is.
- **perf / scale** — One `ls-files`, one `grep`, one `build_records.py` spawn and one `git log` per
  candidate, and one leg-ask filing per candidate. The 64 candidates across the whole tree are the
  ceiling a single build has seen (PINNED, 2026-12-14). The harness adds string work only.
- **error / empty / loading states** — No records prints the count line with zeros. An unresolved
  kit, a blank `ASKS_CMD`, a record in no commit and a risk outside the set each print one line and
  file nothing. The function returns 0 on every path, and the call ignores its status.
- **observability** — One `deviations:` line per candidate and the count line, on stdout beside
  the close's other lines. The `fold` key and its log line in the harness.
- **risks** — The role text grows by about 300 bytes (PINNED) against its `budget` of 8660. The
  `roles catalogue` leg measures it at the close bar, and a breach is trimmed there. A fold on a
  spec whose unit is CLOSED departs from the frozen-spec rule; S6 makes that one edit legal and no
  other.
- **testing** — The New arms in §7, each seen red before the change by the main loop at the close.
- **migration** — None. A build with no deviation records prints one count line. A build whose
  records predate this unit gets asks only for its loosening or breaking ones, and only at its next
  close.
- **user docs** — `help/deviation-close.md`, its `help/README.md` line, and the unattended and
  workflows kit READMEs (S7).

## 6. Acceptance criteria

- **AC1** — When `write_deviation_asks tFix` runs, sliced from `tools/unattended/unattended.sh`
  with `write_leg_ask`, `write_ask_rows` and `write_backlog_rows` beside it, in a scratch fixture
  repository whose build folder for the slug tFix holds three committed records of `TOOL-tFix-1` with
  `Risk` `editorial`, `loosening` and `breaking`, then that build's backlog file gains exactly two
  asks. Each is HIGH, names `TOOL-tFix-1`, its record's stem and `git revert --no-edit` with the
  full sha that added the record. The output carries `deviations: 3 record(s) of tFix, 2 loosening
  or breaking, 2 filed or reused`.
  Red when: the selector admits the editorial record, or an ask names no adding commit.
  fixture: built by the probe in its scratch directory. `ASKS_CMD` is set, and `read_ask_back`,
  `read_roster_family`, `derive_ask_seq` and `write_ask_views` are doubled as the driver suite's F4 arm
  doubles its neighbours. The real memory-tree kit resolves.
  figure: the counts are PINNED by the fixture.
- **AC2** — When the AC1 call runs a second time over the tree it left, with `read_ask_back`
  answering yes, each candidate prints `reused`, and the backlog file is byte for byte what the
  first call left (`cmp`).
  Red when: the reuse key differs between calls, so a second close files duplicates.
- **AC3** — When the AC1 call runs with `ASKS_CMD` blank, it prints the rows it would have filed
  under `deviations:` and writes nothing (`git status --porcelain` empty). When `resolve_kit_dir` is
  doubled to fail, it prints one `deviations: not read —` line. Both return 0.
  Red when: either path writes a row or returns non-zero.
- **AC4** — When `awk` prints the body of `verb_close` from `tools/unattended/unattended.sh`, the
  one line `write_deviation_asks "$slug" || :` sits after `[ "$unmet" = 0 ] || return 1` and after
  `fail 105`, and before the first `park "$rel" override` and `set_fact "$rel" phase LANDING`.
  Red when: the call sits before the unmet return, or its status can reach the verb's.
- **AC5** — When the driver suite's F4 fixture runs the sliced `write_inherited_asks` with `ASK_SAY` unset,
  its filed line still opens `gates-green: filed ask`. When a caller sets `local ASK_SAY=deviations`,
  `write_ask_rows` prints `deviations: filed ask`.
  Red when: the default prefix moved, or the variable does not reach the callee.
- **AC6** — When a scratch `node -e` probe evaluates `tools/workflows/unattended-unit.js` under stub
  hooks, as the harness suite's `run_wf` does, with `specPath` set to the spec s1.md under
  the build tBFix's spec folder and a build return `committed: true` carrying a 40-hex `sha` and
  a different 40-hex `base`, the result's `fold` holds `git diff --name-only --diff-filter=A <base>
  <sha>`, the glob pathspec over that build's build folder ending `-build-<unitId>-deviation-*.md`,
  `FOLD:`, the `--input spec=` of that spec path, `Pass: none` and `beside the next dispatch`.
  Red when: `fold` is absent, or it names another range or folder.
- **AC7** — When the same probe returns `committed: false`, or a `sha` failing `COMMIT_SHAPE`, the
  result carries no `fold` key. When `specPath` holds no `/builds/<slug>/`, there is no `fold` key
  and the log carries `fold: none —`. When `passBase` is given, `fold`'s range opens at `passBase`
  and it says `once the pass's worktree is merged back`.
  Red when: a return with no commit carries a fold.
- **AC8** — When the AC6 probe runs the harness at BASE, read with `git show` at `71ac11ee`, and after the change over four `nextAction` cases, the four strings are byte-identical. The cases
  are `passBase` given, a usable `base`, a `base` that prefixes `sha`, and no `base`.
  Red when: `passFrom` changed a byte of `nextAction`.
- **AC9** — When `grep -c` counts `fold` steps, `tools/roles/SKILL.template.md` and
  `.claude/skills/build/SKILL.md` each hold the stage-5 step. `tools/unattended/VERBS.template.md`
  and `memory/guides/UNATTENDED-VERBS.md` each hold the dispatch sentence and the close sentence
  naming `deviations:`.
  Red when: a template moved and its render did not.
- **AC10** — When `python tools/roles/render_agents.py --check` runs after `--write`, it exits 0. The
  rendered `.claude/agents/gov-spec-writer.md` carries `edits a CLOSED spec beyond a deviation fold`
  and the `FOLD:` paragraph.
  Red when: the role source moved and its render did not.
- **AC11** — When `test -f` and `grep` run over the new page deviation-close.md under help, the page exists and names
  `write_deviation_asks`'s `deviations:` lines, the ask's revert recipe and the `fold` order.
  `help/README.md` links it. `tools/unattended/README.md` holds a section naming
  `write_deviation_asks`, and `tools/workflows/README.md` a bullet naming `fold`.
  Red when: a page is missing or unlinked.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `unattended kit gate` · `workflow script syntax` · `roles catalogue` · `roles render wiring` · `unattended skill wiring` · `docs` · `lexicon naming predicates` · `check-wiring self-test` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures`

New arm: `tools/unattended/unattended.test.sh` · covers AC1 AC2 AC3 AC5 · the sliced filer over a fixture holding an editorial, a loosening and a breaking record; its failing case is a selector that admits every `Risk`, then the call removed · the suite's recorded count, where one is declared
New arm: `tools/unattended/unattended.test.sh` · covers AC4 · the `run_ih --close tRun` fixture with a committed loosening record: the phase reads LANDING and the staged `BACKLOG.md` carries its ask; its failing case is the call deleted from `verb_close` · none
New arm: `tools/workflows/unattended-build.test.sh` · covers AC6 AC7 AC8 · the child under `run_wf` with committed, uncommitted and out-of-build returns; its failing case is `fold` deleted from the return · the suite's recorded count, where one is declared

The close runs the merge bar once, after every unit is terminal. The two suites above are each run
directly, outside any pass, by the main loop, and a slow one only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the shared spec brief's unit 3.
- rev-2 · 2026-12-14 · §4 §5 · marks the largest build's record count DERIVED and the role text's
  growth PINNED on their own lines, for the pinned-facts arm, per
  2026-12-14-build-TOOL-dFreeFlow-1-pass-leg-fix; no design change.

## 10. Reuse audit

The seams extended: `tools/unattended/unattended.sh#write_leg_ask`, the leg-ask factory with its
cross-`BACKLOG.md` reuse, and `tools/unattended/unattended.sh#write_ask_rows`, its backup, read-back
and rollback. `tools/memory-tree/build_records.py#main`'s `read` verb is the record reader.
`tools/workflows/unattended-unit.js`'s `nextAction` base derivation becomes `passFrom`, shared with
`fold`. The `/build` Skill's stage-5 revision record and its spec-writer spawn are reused for the
fold record. `reuse_lookup.py "file an ask at the close of an unattended run"` ranked generic
seams first (`run`, `run_git`, `ask` in `check_policy.py`), then `render_ask_row` and
`check_ask_acceptable` in `tools/memory-tree/backlog.py`. Those two are the `gov_record.py new ask`
door's, rejected in §4 because the close already files through `write_ask_rows`. The map dossier
does not index bash functions of the driver by behaviour, so the factory was found by reading
`write_inherited_asks` and its siblings. The recall query's top hits were this build's briefs, the
dTrueNorth record design (`TOOL-dTrueNorth-4`) and the dScopedBuild-2 landed-spec freeze, which is
DEFERRED and named in §3.

Recall terms used: deviation record risk loosening breaking close ask fold spec revision rev bump wrap-up
````

### task:reuse

<!-- gov:fact key=record:card/2c7e26dd-be0b-472b-a18e-3227ab213130@1f4028cfe561 class=claimed -->

```
tools/memory-tree/deviation_join.py and build_records.py; tools/roles/handoff.py `derive_fact_key`; tools/roles/spawn-guard.js moved-key re-derivation and route rule; tools/workflows/unattended-unit.js DIVERGENCE hand-back; tools/roles/agents/gov-builder.agent.md; tools/policy/catalogue.toml.
```

### card:route

<!-- gov:fact key=record:card/2c7e26dd-be0b-472b-a18e-3227ab213130@1f4028cfe561 class=claimed -->

```
- build: dFreeFlow
- unit: TOOL-dFreeFlow-4 · spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md
- brief: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md
```

### framing:population

The one record listed in brief:items.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

The spec of TOOL-dFreeFlow-3 is CLOSED. Change no status and no criterion.

### framing:no-stop

Stop when the spec of TOOL-dFreeFlow-3 carries the rev bump, the section 9 line and the rewritten section. Before returning, run your three gates over that spec and fix every finding.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-4-spec-writer.md]
