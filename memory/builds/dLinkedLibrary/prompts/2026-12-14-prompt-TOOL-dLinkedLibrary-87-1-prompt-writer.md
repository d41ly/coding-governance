**Serves:** log TOOL-dLinkedLibrary-87
**Caused-by:** TOOL-dLinkedLibrary-87

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-87

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-87 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-1-prompt-writer.md role-sha=05124eca6a8e task-sha=a68d9849a516 -->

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
- unit: TOOL-dLinkedLibrary-86 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-86.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-87`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:9cf5afb73a9d class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-86 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-86.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-87`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-87.md` (rev-2) to rev-3 at the run
branch's head `db2e64ad3`, so its build pass reads units 81 and 82 as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
- **R1 — unit 81 is CLOSED, merged at `67fde3810`.** Its pass added four cases to
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, `TOOL-dLinkedLibrary-81 AC1 list`, `AC1 mapping`, `AC2`
  and `AC3`, and its nested `read_ci_credential` refuses an unknown first key as `item <key>` and any non-empty
  value on the `variables:` line as `expression`. Read those cases and that reader at the head: say for each of S1,
  S2 and S5 whether a built case already plants its tree and quotes its branch's reason, and whether 81's
  acceptance ledger already names the observation S5 asks for.
- **R2 — unit 82 is CLOSED, merged at `7739abe9d`.** Its pass replaced 81's interim template reason with
  `unreadable credentials template <path>` and planted the pipeline-level and stage-level template trees as
  `TOOL-dLinkedLibrary-82 AC1` and `AC2`. 81's interim reason `unreadable variables item template` no longer exists
  in the code, so S3's scratch copy "lacking 82's template branch" has no interim fallback to read: re-decide S3 and
  its half of S4 and AC3 on that.
- **R3 — S4's staged reds.** Each built case was seen red at its own pass base. Say whether S4's three scratch-copy
  breaks still add an observation no built case gives, or are the class the built cases already red.
- **R4 — the mirrors.** The Edges block names units 91 and 96 as hands-off; say whether each still reads true of what
  this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
- Unit 87 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-87` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-rev3-brief.md@aef0745c0306 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 87; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-87.md@6a274d5ed3f0 class=claimed -->

```
# TOOL-dLinkedLibrary-87 — the CI census plants every refusal branch of the Azure `variables:` closed set: an unknown key, a scalar expression and a template item

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 33 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-87-deviation-871.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-87-deviation-871.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-1 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 |
| [2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 81 to 86
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md`) confirmed
finding **id 1 at HIGH**, report item **H1**. No other id shares the item. Id 28, item M13, binds the same
gap at MEDIUM, seen through 81's "Observed by" claims, and is an item of the minors batch
`TOOL-dLinkedLibrary-91`.

`TOOL-dLinkedLibrary-81` S2 refuses every `variables:` item outside its closed set, but its S4 plants only
items that open with `${{` and one `- name:` control. Nothing plants an item with an unknown plain first
key, a scalar `variables:` value, or a `- template:` item for S3's interim refusal. So a reader that
catches `${{` alone passes 81's AC1 to AC3 and its arm, while `- someNewForm:` grades `importable`: the
deny-by-default rule 81 exists for ships with no plant behind it.

This unit plants each refusal branch 81 S2 and S3 name, with a criterion whose expected line quotes
that branch's reason, and stages each red by removing that branch. It repairs `TOOL-dLinkedLibrary-81`
and builds one step after it (order 33).

## 2. Scope (IN)

- **S1** — The unknown-key branch. A case of `adopt_program.py --fixture --plant ci-census`, a scratch
  tree of its own: an `azure-pipelines.yml` whose pipeline-level `variables:` list holds `- name:
  CONFIG` with `value: Release` and then `- foo: bar`, beside two plain jobs, `publish` running
  `./publish.sh` and `test` running `npm test`. 81 S2's "the item's first key otherwise" branch refuses
  both jobs, each reading `refused: unreadable variables item foo`. Observed by AC1.
- **S2** — The scalar branch. A case of the same plant, its own tree: an `azure-pipelines.yml` holding a
  `parameters:` list with `- name: vars` and `type: object`, and the pipeline-level line `variables: ${{
  parameters.vars }}`, beside the same two jobs. 81 S2's scalar branch refuses both, each reading
  `refused: unreadable variables item expression`. Observed by AC2.
- **S3** — The template item. A case of the same plant, its own tree: an `azure-pipelines.yml` whose
  pipeline-level `variables:` list holds `- template: vars.yml`, beside the same two jobs. With
  `TOOL-dLinkedLibrary-82` landed, both jobs read 82 S2's `refused: unreadable credentials template
  vars.yml`; over a scratch copy that lacks 82's template branch, they read 81 S3's interim `refused:
  unreadable variables item template`; neither reads `importable`. Observed by AC3.
- **S4** — The staged reds, one per branch: a scratch copy of `adopt_program.py` whose closed-set read
  catches only items and keys opening `${{` turns S1's jobs `importable`; one lacking the scalar branch
  turns S2's jobs `importable`; one lacking both 81 S3's fallback and 82's branch turns S3's jobs
  `importable`. Observed by AC4.
- **S5** — The observation 81 claims. 81 S2's unknown-key and scalar branches are observed by AC1 and
  AC2 here, and 81 S3's interim refusal by AC3 here; this unit's acceptance ledger names each 81 scope
  item beside the criterion that observes it. Observed by AC5.

## 3. Non-goals (OUT)

- A new item form or a new reason: 81 S1 to S3 and 82 S2 are unchanged; this unit adds plants and
  criteria only.
- Flow-style `variables:` values and items: `TOOL-dLinkedLibrary-88` (id 27).
- Re-pointing 81's own "Observed by" text and its ledger line: the minors batch
  `TOOL-dLinkedLibrary-91`, its item for id 28.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-81` — S2's unknown-key and scalar branches and S3's interim template refusal, which S1 to S4 plant and stage red (id 1)
- **consumes-from** `TOOL-dLinkedLibrary-82` — S2's `unreadable credentials template <path>` reason, which S3's template tree reads once 82 has landed (id 1)
- **hands-off** `TOOL-dLinkedLibrary-91` — the plants and criteria S1 to S3 add, which unit 91 names as the observation of 81 S2 and S3 in 81's acceptance ledger (id 28)
- **hands-off** `TOOL-dLinkedLibrary-96` — its pass, which writes 91 S2's amendment line into 81's ledger, plants the quoted scalar `variables: '${{ parameters.vars }}'` with its restaged S4 red, and re-renders the map, by unit 96's S3, S13 and S12 (ids 2, 24, 11)

## 4. Design

### Evidence

- 81 S4 (`2026-10-27-spec-TOOL-dLinkedLibrary-81.md`, S4) plants a `- ${{ if }}` item, a `${{ if }}` key, a
  `- ${{ each }}` stage item and a `- name:` control, and no other item form.
- 81 S3 says the interim `- template:` refusal is "Observed by AC3", while 81 AC3 grades only items whose
  first key is not `name`, `group` or `template`.
- 82 S2 (`2026-10-27-spec-TOOL-dLinkedLibrary-82.md`, S2) spells `refused: unreadable credentials
  template <path>`.
- `git ls-files tools/memory-tree/adopt_program.py` prints nothing at base, so the module and its plant
  are unbuilt and every plant here is new.

### Why the plants hold no credential

S1 to S3 nest no name 79 S2 reads as a credential, and S1's first item is the readable control, so the
only rule that can fire on each tree is the branch the tree plants. A tree that also tripped 79 would
leave the expected reason to a precedence no spec states.

### Rollout

Order 33 beside `TOOL-dLinkedLibrary-88`. Both write `adopt_program.py`, so BUILD-METHOD M6's clause 1
sequences the passes; neither reads the other's plant.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4

### Alternatives rejected

- **One tree holding all three forms.** The first refusal would mask the others, so a branch could be
  missing with every job still refused.
- **A static check that every reason string in 81 S2 has a plant.** It is the report's left-shift gate
  and grades spec text; the plant is what observes the code.

## 5. Production-readiness checklist

- security — makes 81's deny-by-default observable for every branch it names; no behaviour changes.
- perf / scale — three scratch trees more in the plant.
- error / empty / loading states — unchanged from 81.
- observability — each criterion quotes the branch's reason string.
- risks — none beyond 81's: the plants exercise existing branches.
- testing — S1 to S3 under `adopt_program.py --fixture`, S4's reds on scratch copies.
- migration — none.
- user docs — none under `help/`: the page sentence for the item set is unit 91's item for ids 7 and 25.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both jobs of
  the tree whose list holds `- foo: bar` read `refused: unreadable variables item foo`.
  Red when: the closed set catches only `${{` and the unknown key passes.
- **AC2** — When the same plant runs, both jobs of the tree whose `variables:` value is `${{
  parameters.vars }}` read `refused: unreadable variables item expression`.
  Red when: a scalar `variables:` value is read as an empty block and passes.
- **AC3** — When the same plant runs, both jobs of the `- template: vars.yml` tree read `refused:
  unreadable credentials template vars.yml`; over a scratch copy of `adopt_program.py` with 82's template
  branch removed, run by `python -I` against the same plant, they read `refused: unreadable variables
  item template`.
  Red when: the template item reads `importable` in either order of the two passes.
- **AC4** — When each of S4's three scratch copies runs the plant, the tree its break targets prints
  `importable` for both jobs.
  Red when: a staged break leaves its tree refused, so the plant does not discriminate the branch.
- **AC5** — When `grep -n 'TOOL-dLinkedLibrary-81'` runs over this unit's acceptance ledger, it prints a
  line naming 81 S2 beside AC1 and AC2 and a line naming 81 S3 beside AC3.
  Red when: an 81 branch is left with no named observation.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's unknown-key, scalar-expression and template-item trees, the failing case staged by a `${{`-only closed-set read · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 81 to 86, id 1 (HIGH, item
  H1).
- rev-2 · 2026-10-27 · §3 · the hands-off edge to unit 96, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.

## 10. Reuse audit

The seam extended is the `ci-census` case of unit 8's `--fixture --plant` mode in
`tools/memory-tree/adopt_program.py`, as 81 S4 extends it, with 81 S2 and S3 and 82 S2 unchanged. `python
tools/codebase-map/reuse_lookup.py "refuse an azure variables item whose form the reader does not know"`
ranked `read`, `read_text`, `note` and `read_conf`, none a CI reader, so no existing seam fits beyond
the census plant being extended.

Recall terms used: `python tools/memory-recall/query.py "how does the census refuse an azure variables item form it cannot read" --terms "census ci-job azure variables item deny-by-default refused unknown key expression template plant"`
```

### task:reuse

<!-- gov:fact key=cmd:d3642dde0e73:e5baa25e6b9f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-87

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@1dfded44e42d class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-86 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-86.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:99d4d25b38b6:e5baa25e6b9f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-87

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-1-prompt-writer.md]
