**Serves:** log TOOL-dLinkedLibrary-99
**Caused-by:** TOOL-dLinkedLibrary-99

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-99

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-99 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-1-prompt-writer.md role-sha=05124eca6a8e task-sha=f529346261d8 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-99`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:7d9aab61a1db class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-91 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-99`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-99.md` (rev-1) to rev-2 at the run
branch's head `d647c8a7f`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57, 75 and 92 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
- **R1 — unit 94 is CLOSED, merged at `d2f468f1c`, at its rev-3.** Its rev-3 held its S1 and S3 by the built reader
  and dropped the locator and the next-line scalar test this unit extends; its pass made the item read of the nested
  `read_ci_credential` of `tools/memory-tree/adopt_program.py#read_ci_jobs` read a next-line flow value as `flow` and
  a next-line `[]` or `{}` as no variable. Read how that function finds a `variables:` value at the head, and probe
  with `python -I` over scratch trees what each job reads for S4's two trees: `variables:` at column 0 over a
  column-0 `- group: release-vars`, and over a column-0 `- name: CONFIG` item. Re-decide S1 to S5 on what the probe
  shows.
- **R2 — unit 81 is CLOSED.** Re-cite S1's item reading at the list's own indentation, 81 §5's empty block and
  79 S2's `- group:` reason to what 81 and 79 built, and cite no line of their specs by number.
- **R3 — the plants.** Say which of S4's trees a built case of `FX_CI_STATES` or `FX_CI_APPLIED_BLOCKS` already
  holds, and which are new.
- **R4 — the mirrors.** The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
- Unit 99 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-99` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md@49b9756f45ea class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 99; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-99.md@f6122a902664 class=claimed -->

````
# TOOL-dLinkedLibrary-99 — the `variables:` locator reads a block list at the key's own indentation as the value

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-99-deviation-991.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-99-deviation-991.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H3**. Id 17 binds the same defect at MEDIUM, item M8, and is
batched in `TOOL-dLinkedLibrary-102`.

`TOOL-dLinkedLibrary-94` S1 takes a `variables:` value from the next content line only when that line
is indented deeper than the key, and calls every other case "an empty block as 81 §5 reads one"; 94 §5
repeats that a key with nothing deeper after it refuses nothing. YAML lets a block sequence sit at its
key's own indentation, and that is the house Azure form: 81 §4 and 82 §4 write `variables:` at column 0
over `- ...` at column 0. A builder who gates 81's item reading on the locator reads that list as empty,
and a `- group:`, `- template:` or `- ${{ if }}:` item grades `importable`, reopening the credential and
indirection holes units 79, 81 and 82 close. No 94 criterion plants such a list.

This unit names every legal start of the value in the locator, the same-indent `- ` sequence among them,
plants that form under a pipeline-level `variables:` linking a variable group, and stages the locator
that reads it as empty. It repairs `TOOL-dLinkedLibrary-94` and builds one step after it (order 35).

## 2. Scope (IN)

- **S1** — The value's three starts. In `tools/memory-tree/adopt_program.py`'s `ci-job` class, 94 S1's
  locator, for a `variables:` key whose line holds nothing after its colon but whitespace and a comment,
  takes the first following line that is neither blank nor comment-only, and reads it as the start of the
  value when it is indented deeper than the key, or when it sits at the key's own indentation and opens
  `- `. A same-indent `- ` line opens a block sequence, read item by item by 81 S1 at the list's own
  indentation, the items ending at the first content line at that indentation that does not open `- `.
  Observed by AC1 and AC3.
- **S2** — Only then empty. The value is empty, an empty block as 81 §5 reads one, only when that first
  following content line is neither deeper than the key nor a same-indent `- ` line, or when no content
  line follows. 94 §5's "a key with nothing deeper after it is an empty block" reads as this sentence.
  Observed by AC2.
- **S3** — Not a scalar. 94 S3's next-line scalar test never reads a same-indent `- ` line: a line at the
  key's indentation opening `- ` is S1's sequence, and only a deeper line is tested as a scalar, a mapping
  key or a flow opening. Observed by AC1.
- **S4** — The plant, a case of `adopt_program.py --fixture --plant ci-census`: an `azure-pipelines.yml`
  whose first line is `variables:` at column 0, followed by `- group: release-vars` at column 0, then
  `jobs:` at column 0 holding two plain jobs, `publish` running `./publish.sh` and `test` running `npm
  test`. A second case repeats it with a `- name: CONFIG` item over `  value: Release` in place of the
  group, a plain item 81 S1 reads and 79 S2 finds no credential in. Observed by AC1 and AC2.
- **S5** — The staged red. A scratch copy of `adopt_program.py` whose locator takes the next line only
  when it is deeper than the key, as 94 S1 is written, turns both jobs of S4's group tree `importable`.
  Observed by AC3.

## 3. Non-goals (OUT)

- 81's `- ${{ if ... }}:` tree and 82's `- template: release-vars.yml` tree read through S1: id 17, the
  batch `TOOL-dLinkedLibrary-102`.
- A bug-class checklist entry that a YAML value locator names every legal placement of the value: the
  report's left-shift, a separate record this unit does not write.
- GitLab's and GitHub's variable blocks: unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-94` — S1's locator, S3's next-line scalar test and §5's empty-block sentence, which S1 to S3 extend to a block list at the key's own indentation (id 24)
- **consumes-from** `TOOL-dLinkedLibrary-81` — S1's item reading at the list's own indentation and S3's precedence keeping 79 S2's `- group:` reason, which S1 feeds from the locator and AC1 reads (id 24)
- **hands-off** `TOOL-dLinkedLibrary-102` — S1's same-indent sequence start, which unit 102 observes over 81's and 82's column-0 trees with their own staged red (id 17)

## 4. Design

### Evidence

- 94 S1 (`2026-10-27-spec-TOOL-dLinkedLibrary-94.md`, S1) reads the next content line only "when that line
  is indented deeper than the key; otherwise the value is empty"; 94 §5's error row repeats it.
- 81's example (`2026-10-27-spec-TOOL-dLinkedLibrary-81.md:92-93`) is `variables:` at column 0 over `- ${{
  if eq(...) }}:` at column 0; 82's (`2026-10-27-spec-TOOL-dLinkedLibrary-82.md:80-81`) is `variables:`
  over `- template: release-vars.yml`, both at column 0.
- 79 S2 (`2026-10-27-spec-TOOL-dLinkedLibrary-79.md`, S2) names a `- group: <name>` item `group <name>`,
  and 79 AC2 reads `refused: unreadable credentials group release-vars`; 81 S3 keeps that reason.
- YAML 1.2 admits a block sequence as a mapping value at the key's own indentation; a line at that
  indentation opening anything else starts the next key.

### An Azure file under S1

```yaml
variables:                # S1: the next line sits at this indentation and opens `- `
- group: release-vars     # 81 S1 reads the item; 79 S2's reason
jobs:                     # ends the sequence
- job: publish
  steps:
  - script: ./publish.sh  # refused: unreadable credentials group release-vars
```

### Rollout

Order 35, one step after `TOOL-dLinkedLibrary-94`, beside `TOOL-dLinkedLibrary-91`, `-92` and `-93`. All
write `adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences the passes. If the pass adds a
function, it re-renders the generated map with `python tools/codebase-map/gen_map.py --write` where its
`--check` exits 1, then runs `python tools/lexicon/lexicon.py`, in the pass commit; a function it adds is
named after `python3 tools/lexicon/lexicon.py --suggest <name>`.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S5
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`: the Rollout re-render

### Alternatives rejected

- **Reading a same-indent `- ` line as the value only when 81 S1 reads the block.** It keeps two readers
  answering "where is the value" for one key, the shape 94 S1 removed.
- **Refusing every `variables:` whose value does not start on a deeper line.** It refuses the house form
  81 and 82 plant, and every plain `- name:` list with it.

## 5. Production-readiness checklist

- security — closes a variable group, template or expression item escaping 79's, 81's and 82's refusals
  because the locator reads its list as empty; deny by default.
- perf / scale — unchanged: one look-ahead per `variables:` key.
- error / empty / loading states — a key followed by neither a deeper line nor a same-indent `- ` item is
  an empty block and refuses nothing.
- observability — each refusal keeps the reason 79, 81 or 82 names.
- risks — none new: the same-indent form is the one 81 and 82 already read.
- testing — S4's plants under `adopt_program.py --fixture`, S5's scratch copy.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/`: no reason changes.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both jobs of
  S4's group tree read `refused: unreadable credentials group release-vars`.
  Red when: the locator reads the column-0 list as empty and the jobs read `importable`.
- **AC2** — When the same plant runs, both jobs of S4's `- name: CONFIG` tree read `importable`, and both
  jobs of 94 S4's tree whose `variables:` stands alone over `  {}` still read `importable`.
  Red when: a plain same-indent list or an empty flow value refuses its jobs.
- **AC3** — When the scratch copy of S5 runs the same plant by `python -I`, both jobs of S4's group tree
  print `importable`.
  Red when: the staged locator leaves the tree refused, so the plant does not discriminate S1.

## 7. Gates

`codebase-map coverage + freshness` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the `ci-census` plant's column-0 group and name trees, the failing case staged by a locator that reads only a deeper line · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 24 (HIGH, item
  H3).

## 10. Reuse audit

The seam extended is 94 S1's locator and 81 S1's item reading inside `TOOL-dLinkedLibrary-8`'s `ci-job`
class in `tools/memory-tree/adopt_program.py`, with 79 S2's group reason reused unchanged. `python
tools/codebase-map/reuse_lookup.py "locate a yaml value on the line after its key including a same
indent list"` ranked `key`, `keys`, `same` and `read_conf_key`; `read_conf_key`
(`tools/check-spec-tokens.py`, `tools/roles/roles_lib.py`) reads a conf key and no YAML value, so no
existing seam fits beyond the locator being extended.

Recall terms used: `python tools/memory-recall/query.py "how does the census find a variables value written as a list at the key's own indentation" --terms "census ci-job azure variables locator same-indent block sequence group template refused importable"`
````

### task:reuse

<!-- gov:fact key=cmd:8dc09afbd90a:ab143e6549cd class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-99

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
`````

### task:reuse

<!-- gov:fact key=cmd:a6ba5ad0f022:ab143e6549cd class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-99

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-1-prompt-writer.md]
