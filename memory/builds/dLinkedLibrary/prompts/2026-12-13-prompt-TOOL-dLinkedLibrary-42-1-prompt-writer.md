**Serves:** log TOOL-dLinkedLibrary-42
**Caused-by:** TOOL-dLinkedLibrary-42

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-42

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-42 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-1-prompt-writer.md role-sha=05124eca6a8e task-sha=caccd5d4c53d -->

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
- unit: TOOL-dLinkedLibrary-42 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-42`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:5581cba32326 class=claimed -->

Frame the gov-spec-writer's revision of TOOL-dLinkedLibrary-42 from rev-3 to rev-4 per the brief's items B1 and B2: what unit 3's pass already built, the witness gap still open, and when retirement is the answer.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:d0a7c6f2dd37 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-42 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-42`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md` (rev-3) to rev-4 at the run branch's head `1795274d6`, so its build pass builds only the gap still open, or retire it if none is. Rev-3 was written before TOOL-dLinkedLibrary-3's pass (`b4199ec1c`), which already wrote `house_index.py` as the `MAP_CLI` value. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
- **B1 — what unit 3 already built.** At `1795274d6`, `.unattended.conf`'s `MAP_CLI` names `tools/codebase-map/house_index.py`, the step `tools/govkit/steps/retire_reuse_lookup.py` re-points a `MAP_CLI` naming the lookup at `house_index.py`, and unit 3's acceptance ledger answers its AC4 with the `house_index.py` value (DERIVED, `git grep -n MAP_CLI` and `git grep -n gov_map` over the four Files touched, and unit 3's ledger). Re-check each of S1, S3 and S4 and AC1, AC3 and AC4 against those files, and record each one that already holds as DERIVED, naming the commit that made it hold.
- **B2 — the gap still open.** The step's own docstring says its witness does not check that `house_index.py` exists where `MAP_CLI` now points, and names this unit (`tools/govkit/steps/retire_reuse_lookup.py`, its `WHAT IT DOES NOT CHECK` paragraph). Read the step's `witness` and restate S2 and AC2 against it by `path#symbol`. The example conf (`tools/unattended/.unattended.conf.example`) declares `MAP_CLI=""`: settle whether S1's example half still owes anything.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`. Otherwise narrow section 2, section 6 and Files touched to what is still open.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-4 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
- Unit 42 is at rev-4; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-42` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md@fb84eb99cdaa class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 42, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md@adcbc7c10501 class=claimed -->

```
# TOOL-dLinkedLibrary-42 — `MAP_CLI` pointed at the house index, a CLI that exists whichever way the map replay goes

**Status:** DEFERRED · rev-3 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-42-deviation-421.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-42-deviation-421.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-42-deviation-422.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-42-deviation-422.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 8 at HIGH**, report item **R6**. No other id shares the item.

`TOOL-dLinkedLibrary-3` S3 points `MAP_CLI`, and its S6 upgrade step points every adopter's, at
`tools/memory-tree/gov_map.py`. TOOL-dTotalRecall-14 builds that file only on TOOL-dTotalRecall-17's `win`
(its S1 and AC1); on `lose` it is held unbuilt. `reuse-probed` and the stale-dossier reader test
`[ -f "$ROOT/$MAP_CLI" ]` (`tools/unattended/unattended.sh@2c9ec03f:10558`, :12035), so on `lose` the item takes its
announced skip for ever, reuse evidence is never graded at close, and the upgrade witness passes while
every adopter's `MAP_CLI` names nothing.

This unit points both at `tools/codebase-map/house_index.py`, the reuse scout's CLI that
`TOOL-dLinkedLibrary-2` builds unconditionally in the codebase-map kit, the kit `MAP_CLI` declares
adopted. It repairs `TOOL-dLinkedLibrary-3` and builds one step after it (order 25).

## 2. Scope (IN)

- **S1** — The declaration. `.unattended.conf`'s `MAP_CLI` names `tools/codebase-map/house_index.py`, and
  the example conf (`tools/unattended/.unattended.conf.example`) and `tools/unattended/README.md` name
  the house index as the file `MAP_CLI` declares. `MAP_CLI` stays the declaration that the map is
  adopted, which `reuse-probed` reads (`TOOL-dLinkedLibrary-3` S4). Observed by AC1.
- **S2** — The step. `retire_reuse_lookup.py` (`TOOL-dLinkedLibrary-3` S6) re-points a `MAP_CLI` naming
  the lookup at `{prefix}/codebase-map/house_index.py`, and its `witness` exits 0 only when that file
  exists and `MAP_CLI` names it; `down` restores the before-image as before. Observed by AC2.
- **S3** — Every spelling of the gov_map target for `MAP_CLI` is rewritten: where the unit 3 pass
  wrote `gov_map.py` as `MAP_CLI`'s value, in the conf, the example conf, the README and the step, the
  value reads `house_index.py`. Observed by AC3.
- **S4** — `TOOL-dLinkedLibrary-3`'s acceptance ledger answers its AC4 and AC7 AMENDED, naming this unit,
  since both print `gov_map.py` as the value. Observed by AC4.

## 3. Non-goals (OUT)

- `gov_map.py`, its verdict gate and `gov map code`: TOOL-dTotalRecall-14's and `TOOL-dLinkedLibrary-14`'s.
- The stale-dossier reader: `TOOL-dLinkedLibrary-3` S3 already reads `MAP_DIFF_CMD`, which this unit does
  not touch.
- `reuse-probed`'s logic: it reads scout records (`TOOL-dLinkedLibrary-3` S4); only the file its
  adoption test names moves.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-3` — `MAP_CLI` and `retire_reuse_lookup.py`, whose value and `up` step S1 and S2 re-point (id 8)
- **consumes-from** `TOOL-dLinkedLibrary-2` — `house_index.py`, the codebase-map CLI built at order 23 under either replay verdict, which `MAP_CLI` names from this unit on (id 8)
- **hands-off** `TOOL-dLinkedLibrary-57` — S2's `witness`, which unit 57 keys on the before-image's `MAP_CLI` (id 4 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-58` — S2's `witness`, whose absent-file case unit 58 states for a target with no `.unattended.conf` (id 29 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `.unattended.conf:190` reads `MAP_CLI="tools/codebase-map/reuse_lookup.py"` at base.
- `tools/unattended/unattended.sh@2c9ec03f:12035` counts `MAP_CLI` as a probe kit only when `[ -f "$ROOT/$MAP_CLI" ]`,
  and :12037 prints the skip otherwise.
- TOOL-dTotalRecall-14 S1: "on `**Verdict:** lose` this unit is not built"; its AC1 greps the verdict
  record for `win` before any code.
- `TOOL-dLinkedLibrary-2` S2 builds `tools/codebase-map/house_index.py` with no verdict condition, and
  `TOOL-dLinkedLibrary-14` §8 F1 builds `gov_code.py` under either verdict, in the memory-tree kit.

### Files touched (estimate)

- `.unattended.conf`: S1
- `tools/unattended/.unattended.conf.example`, `tools/unattended/README.md`: S1, S3
- `tools/govkit/steps/retire_reuse_lookup.py`: S2

### Alternatives rejected

- **`gov_code.py`.** It exists under both verdicts but sits in the memory-tree kit, every adopter's core,
  so `MAP_CLI` would declare the map adopted where the map is not installed.
- **S3 and S6 gated on the verdict record, with a deviation on `lose`.** It keeps `MAP_CLI` pointing at
  nothing on `lose` and leaves the skip the finding names.

## 5. Production-readiness checklist

- security — a conf value and a step's target path; the step writes the before-image first, as before.
- perf / scale — none.
- error / empty / loading states — a blank or unreadable `MAP_CLI` keeps the announced skip.
- observability — `reuse-probed` prints the declared `MAP_CLI` in its skip line, as it does today.
- risks — an adopter without the codebase-map kit keeps a blank `MAP_CLI`; the step's witness then
  fails and names the file.
- testing — AC1 to AC3 by probe and the step's scratch target.
- migration — S2 is the adopter's migration.
- user docs — none under `help/`: `help/reuse.md` (`TOOL-dLinkedLibrary-3` S9) names the scout, not the
  conf value.

## 6. Acceptance criteria

- **AC1** — When `grep -n "^MAP_CLI=" .unattended.conf` runs, it prints the house index's path under the
  codebase-map kit, and `git ls-files` lists that path at this pass's tip.
  Red when: `MAP_CLI` names a file a `lose` verdict leaves unbuilt.
- **AC2** — When `python retire_reuse_lookup.py up <target>` runs over a scratch target under `%TEMP%/rl`
  holding both lookup files, `house_index.py` and `MAP_CLI` naming the lookup, `MAP_CLI` names
  `house_index.py` and `witness` exits 0; with `house_index.py` absent from the target, `witness` exits 1
  naming it.
  Red when: the witness passes over a `MAP_CLI` that names nothing.
- **AC3** — When `git grep -n "MAP_CLI.*gov_map" -- .unattended.conf tools/unattended tools/govkit/steps`
  runs at this pass's tip, it prints nothing.
  Red when: a spelling of the old target survives.
- **AC4** — When `grep -n "AC4\|AC7" <unit 3's acceptance ledger>` runs, both answers read AMENDED and
  name `TOOL-dLinkedLibrary-42`.
  Red when: unit 3's ledger certifies the `gov_map.py` value.
  fixture: unit 3's acceptance ledger under `memory/builds/dLinkedLibrary/build/`.

## 7. Gates

`govkit acceptance matrix` · `govkit selftest` · `govkit refusal join` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Which file does `MAP_CLI` name?** Options: (a) `house_index.py`; (b) `gov_code.py`; (c) keep
  `gov_map.py` and gate on the verdict. (c) leaves the skip on `lose` (veto 1 against unit 3's S4); (b)
  declares the map adopted wherever the core is (veto 1 against S3's "the declaration that the map is
  adopted"). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the one survivor. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 8
  (HIGH, item R6).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-57, TOOL-dLinkedLibrary-58, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, whose guard `tools/unattended/.unattended.conf.example` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seams extended are `MAP_CLI`'s one declaration in `.unattended.conf` and `TOOL-dLinkedLibrary-3`'s
step program; the file named is `TOOL-dLinkedLibrary-2`'s `house_index.py`, so nothing new is minted.
`python tools/codebase-map/reuse_lookup.py "find which kit directory an installed file lives in"` ranked
`resolve_kit_dir`, `kit_rel` and `kit_dir`; `MAP_CLI` is a repo-relative declaration the driver tests
with `-f`, so none of them is the seam here, and no existing seam fits beyond the conf key.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=cmd:a19d9b704e77:f24a1ef4d188 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-42

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@ce7046ff5426 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-42 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:c8ed2c466f5e:f24a1ef4d188 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-42

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-1-prompt-writer.md]
