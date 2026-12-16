**Serves:** log TOOL-dLinkedLibrary-95
**Caused-by:** TOOL-dLinkedLibrary-95

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-95

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-95 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-1-prompt-writer.md role-sha=05124eca6a8e task-sha=bbc2a690ab8a -->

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
- unit: TOOL-dLinkedLibrary-91 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-95`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:9e94bfeafd18 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-91 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-95`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md` (rev-2) to rev-3 at the run
branch's head `d647c8a7f`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57, 75 and 92 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
- **R1 — unit 91 is at rev-4, its pass in progress.** Its rev-4 holds its S6 `<child>` rule and S11 node-start alias
  test by the built reader, which units 83 and 84 built; its pass plants only S7, S9 and S11's glob trees. So this
  unit's consumes-from edge to 91 names rules 91 no longer builds. Read the nested `read_flow_step` and the GitLab
  job-wide walk of `tools/memory-tree/adopt_program.py#read_ci_jobs` at the head, and probe with `python -I` over
  scratch trees what each job reads for every tree S2 and S3 plant, and for S1's token inside a flow sequence.
  Re-decide S1 to S4 on what the probe shows.
- **R2 — the plants.** Say which of S2's and S3's trees a built case of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE` or
  `FX_CI_STATES`, or one of unit 91's planned cases, already holds, and which are new.
- **R3 — the mirrors.** The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
- Unit 95 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-95` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-rev3-brief.md@1e2ce87c70e6 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 95; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md@6242cb250e26 class=claimed -->

```
# TOOL-dLinkedLibrary-95 — the CI census plants a GitLab alias in every node-start position its alias search admits

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 36 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-95-deviation-951.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-95-deviation-951.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-96 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
finding **id 23 at HIGH**, report item **H4**. No other id shares the item.

`TOOL-dLinkedLibrary-91` S11 narrows 83 S1's alias search to node-start positions: the start of a value,
or after `[`, `{`, `,` or `- `. Every existing alias plant, in 76, 83, 84 and 91, puts the alias straight
after `key: `, and 91 §5's risks line says existing trees hold "a real alias in each position", which is
false. A build keeping only the post-colon position passes 91 AC11 and every 76, 83 and 84 tree, while
the common form `default:` over `  before_script:` over `    - *setup` grades `importable` with an alias
injecting the script. Before S11 a substring search caught it, so S11 opens the hole.

This unit plants one tree per position S11 admits, with the reason each must read, and widens 91 S6's
flow `<child>` rule so a token inside a flow sequence names the key that holds the sequence. It repairs
`TOOL-dLinkedLibrary-91` and builds one step after it (order 36).

## 2. Scope (IN)

- **S1** — The flow `<child>`. In `tools/memory-tree/adopt_program.py`'s `ci-job` class, 91 S6's flow-style
  `<child>` is the nearest key before the token at the token's own flow depth, or, where that depth holds
  none, at the nearest enclosing depth holding one; it is empty when that key is the block's own. Block
  style is unchanged. Observed by AC2 and AC4.
- **S2** — The block positions, cases of `adopt_program.py --fixture --plant ci-census`, each a scratch
  tree of its own holding a hidden `.setup_cmd: &setup npm publish` and two plain jobs, `test` running
  `npm test` and `lint` running `npm run lint`: one whose `default:` holds `  before_script:` over `    -
  *setup`, the list-item position; and one whose `default:` holds `  before_script:` over `    *setup`
  alone on its line, the value-start position on a continuation line. Observed by AC1.
- **S3** — The flow positions, cases of the same plant, each its own tree with the same hidden key and
  two plain jobs: `default: { before_script: [*setup] }`, the position after `[`; `default: {
  before_script: [echo, *setup] }`, the position after `,`; and `default: { cache: {*setup : x} }`, an
  alias as a flow mapping key, the position after `{`. Observed by AC2.
- **S4** — The staged reds. A scratch copy of `adopt_program.py` whose alias search counts a `*` only
  after `: ` turns every tree of S2 and S3 `importable`; a copy whose flow `<child>` reads the token's own
  depth alone, as 91 S6 is written, gives S3's two sequence trees a reason other than `default:before_script`.
  Observed by AC3 and AC4.

## 3. Non-goals (OUT)

- A bug-class checklist entry that a narrowed match plants one tree per position: the report's
  left-shift, a separate record this unit does not write.
- The glob plants of 91 S11, which 91 AC11 keeps: unchanged.
- Re-wording 91 §5's risks line: 91's own §3 hands-off edge to this unit names the claim as false and
  points here; S2 and S3 are the plants that line said existed.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-91` — S11's node-start alias positions and S6's `<child>` rule, which S2 and S3 plant one position each and S1 widens for a token inside a flow sequence (id 23)
- **hands-off** `TOOL-dLinkedLibrary-102` — §4's cites, which unit 102's S20 corrects, and the naming leg at this unit's pass, by its S21 (ids 8, 20)

## 4. Design

### Evidence

- Every alias plant in units 76 to 91 follows `key: `: 83 `default: *base`
  (`2026-10-27-spec-TOOL-dLinkedLibrary-83.md`, S4), 84 `variables: *creds`, 76 `<<: *publish`, and 91's
  `before_script: *base`, `image: *img` and `cache: *c`
  (`2026-10-27-spec-TOOL-dLinkedLibrary-91.md:84` and `:92-93`).
- 91 S11 (`2026-10-27-spec-TOOL-dLinkedLibrary-91.md:86-90`) lists the positions; 91 §5
  (`:274-275`) claims a plant in each.
- 91 S6 (`:66-70`) gives the flow `<child>` as the nearest key before the token at the token's own flow
  depth. In `default: { before_script: [*setup] }` the token sits inside `[`, where no key exists, so the
  rule as written names nothing; S1's enclosing-depth step names `before_script`.

### The reasons, by position

| Tree | Position | Reason each plain job reads |
|---|---|---|
| `    - *setup` under `before_script:` | after `- ` | `refused: opaque step alias default:before_script` |
| `    *setup` under `before_script:` | value start | `refused: opaque step alias default:before_script` |
| `[*setup]` | after `[` | `refused: opaque step alias default:before_script` |
| `[echo, *setup]` | after `,` | `refused: opaque step alias default:before_script` |
| `{*setup : x}` under `cache:` | after `{` | `refused: opaque step alias default:cache` |

The two block trees take `<child>` from 91 S6's block rule: the line holds no key, so the nearest key
above at a shallower indentation, `before_script`. 91 AC7's tree, whose token sits at a depth holding
`key`, reads as before under S1.

### Rollout

Order 36, one step after `TOOL-dLinkedLibrary-91`. If the pass adds a function, it re-renders the
generated map with `python tools/codebase-map/gen_map.py --write` where its `--check` exits 1, in the
pass commit.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`: the Rollout re-render

### Alternatives rejected

- **Going back to the substring alias search.** It refuses a file for a glob in a plain scalar, the
  defect 91 S11 closes.
- **Expecting `default:` with an empty `<child>` on the sequence trees.** It contradicts the block twins,
  which name `before_script`, so one nesting would read two reasons by style, the defect 91 AC7 guards.

## 5. Production-readiness checklist

- security — closes the import of jobs whose global script arrives by an alias in a list item, on a
  continuation line or inside a flow collection; deny by default.
- perf / scale — five scratch trees more in the plant.
- error / empty / loading states — unchanged from 91 S6 and S11.
- observability — each refusal names `default:` and the key holding the alias.
- risks — 91 §5's claim that existing trees hold every position is false; S2 and S3 are the trees.
- testing — S2 and S3 under `adopt_program.py --fixture`, S4's scratch copies.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/`: no reason changes.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both plain jobs
  of each of S2's two block trees read `refused: opaque step alias default:before_script`.
  Red when: an alias after `- ` or alone on a continuation line is not counted and the jobs read
  `importable`.
- **AC2** — When the same plant runs, both plain jobs of S3's `[*setup]` and `[echo, *setup]` trees read
  `refused: opaque step alias default:before_script`, and both of its `{*setup : x}` tree read `refused:
  opaque step alias default:cache`.
  Red when: an alias after `[`, `,` or `{` is missed, or a sequence token names no key.
- **AC3** — When the scratch copy of S4 that counts a `*` only after `: ` runs the same plant by `python
  -I`, both plain jobs of every S2 and S3 tree print `importable`.
  Red when: the staged break leaves a tree refused, so its position is not discriminated.
- **AC4** — When the scratch copy of S4 whose flow `<child>` reads the token's own depth alone runs the
  same plant, S3's two sequence trees print a reason other than `refused: opaque step alias
  default:before_script`.
  Red when: the plant cannot tell S1's enclosing-depth step from 91 S6 as written.

## 7. Gates

`codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the `ci-census` plant's five alias-position trees, the failing case staged by an alias search that counts a `*` only after `: ` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, id 23 (HIGH, item
  H4), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.

## 10. Reuse audit

The seam extended is 83 S1's alias search as 91 S11 narrows it, and 91 S6's `<child>` rule, inside
`TOOL-dLinkedLibrary-8`'s `ci-job` class in `tools/memory-tree/adopt_program.py`, with the `ci-census`
plant of unit 8's `--fixture` mode. `python tools/codebase-map/reuse_lookup.py "find a yaml alias token
at the start of a node"` ranked `resolve_prefix_token`, `derive_run_starts`, `read_attribution_tokens`
and `scan_landing_nodes`, none a YAML reader, so no existing seam fits beyond the census being extended.

Recall terms used: `python tools/memory-recall/query.py "where may a yaml alias token sit in a gitlab block the census reads" --terms "census gitlab alias node-start position list item flow sequence default before_script plant"`
```

### task:reuse

<!-- gov:fact key=cmd:f219cb0e6ae7:e73eaa80c3b5 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-95

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@068826a75152 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-91 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:48192b628c1e:e73eaa80c3b5 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-95

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-1-prompt-writer.md]
