**Serves:** log TOOL-dLinkedLibrary-19
**Caused-by:** TOOL-dLinkedLibrary-19

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-19

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-19 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-3-prompt-writer.md role-sha=05124eca6a8e task-sha=6d3eea3a4b55 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-19`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b6ad222ac17c class=claimed -->

Revise unit 19 to rev-8 so its pass builds against the 34 real dossiers: define a seam as a wrapped paragraph, define the kept affordance block and where non-seam prose in it goes, route prose before the first section, fix AC3's member count for the fixture anchor, and fix AC2's probe and read_feature_nodes' inventory ids.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:70219130694a class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-19`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md` (rev-7) to rev-8 so its
pass can build as written against the 34 dossiers under `memory/map/features/` at `792fb8118` (DERIVED: `git
ls-files memory/map/features/ | grep -c "\.md$"`). Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18) and record it as
an §8 item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
The diverged pass measured the real dossiers with a probe and wrote nothing. Re-measure each claim at
`792fb8118` before writing it.

- **R1 — what a seam is.** S3 reads "each `seam:` line" and §10 sends it through
  `tools/codebase-map/map_lib.py#parse_affordance`, which reads only the leading run of consecutive `seam:` lines
  and stops at the first other line. Real seams wrap over two to four lines, so that parser yields 36 seams over
  the 34 dossiers (PINNED, the pass's probe at `792fb8118`), while §4 Migration and §5 pin 87 `seam:` lines.
  Define a seam as the paragraph from one `seam:` line to the next `seam:` line or blank line, read over the whole
  affordance section; say how the wrapped lines join into the seam text that `--text`, the `<phrase>` cut and the
  `tools/playbook/instruction_units.py#BUDGET_BYTES` budget read; and re-point §10's seam reader.
- **R2 — the block the dossier keeps.** S3's kept "block" and the block S4's `scan_prose_offenders` exempts are
  not defined, and two dossiers hold non-seam prose inside `## Reuse affordance`: agent-cap and build-method
  (PINNED, the pass's probe). Define the kept block, say where a non-seam paragraph inside the affordance section
  goes, and make S4 exempt exactly what S3 keeps.
- **R3 — prose before the first section.** 13 dossiers hold prose between the TOML fence and their first `## `
  heading (PINNED, the pass's probe; roles, playbook and unattended-mandate the largest). S3 routes it nowhere and
  §4 Destinations has no row for it, so S4 flags it and AC7 reds after S6. Route it, for example into the moved
  record ahead of the sections, byte for byte, and add its Destinations row.
- **R4 — AC3's member count.** `tools/memory-tree/reuse_entries.py` holds the fixture anchor `gov:feature
  feature.uploader` in its source, and the landed `tools/playbook/record_extract.py#extract_feature` already
  extracts it, so the `feature` namespace holds one member more than the dossier count. Make AC3 count members
  derived from dossier headers, or name the extra anchor, and keep the figure DERIVED.
- **R5 — two smaller defects.** AC2 runs `python record_extract.py`, which has no CLI or fixture mode and which
  no scope item gives one: state AC2's observation as a probe calling `extract_feature`, or add the mode to scope
  and Files touched. `read_feature_nodes(root)` cannot call `load_map_tree` or `parse_dossier` without the
  project's inventory ids, which only `tools/codebase-map/map_extractors.py` supplies: give S1 the signature
  that takes them, or say where they come from.
- **R6 — what the pass verified stands.** `REQUIRED_HEADINGS` readers, the two test functions, the blob-pinned
  lines of `replay-phrases.py`, the kit README and `memory/map/README.md`, `ASK_F1`, `derive_part_name`,
  `run_propose`, `read_ask_refusal`, the valued `--feature`, the 600-byte budget and the absence of relative
  links all held. Change nothing outside R1 to R5.
- Name each hand-off change to units 38, 39, 50 and 52 that R1 to R3 force, in the rev-8 line.
- List R1 to R5 and this brief in the §9 rev-8 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
- Unit 19 is at rev-8 with R1 to R5 folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-19` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly,
outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md@eebd9c169d71 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 19.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md@9b6ddfd2d39b class=claimed -->

````
# TOOL-dLinkedLibrary-19 — the dossier's header becomes the feature node, and its prose moves into units and records

**Status:** INPROGRESS · rev-7 · 2026-12-06 · node d · Tier-2 · base 5fede642 · streams tooling · order 10 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0256@aea4db49 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-19-deviation-191.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-19-deviation-191.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-19-deviation-192.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-19-deviation-192.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-19-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-19-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-19-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-alignment-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A codebase-map dossier is two things in one file: a TOML header the gate reads both ways, and prose
that goes stale, 25 of 31 dossiers holding code newer than their prose when the night pass measured
them (PINNED by the night pass, `research-relational-syntax.md:28`). The owner's NP-16 settled what becomes of it, "Header
becomes the node": the header is the `feature.<name>` node of the tag system, and the prose moves
into units and records (night pass `[p4-relations]`, NP-16 at `night-pass.md:536`, :664). This unit
makes each dossier header a member of the `feature` namespace TOOL-dTotalRecall-9 registers, moves
every dossier's prose out, its reuse seams into reuse-entry proposals and the rest into one record per
feature, and gates the dossier so prose does not grow back.

## 2. Scope (IN)

- **S1** — The node. `read_feature_nodes(root)` in `tools/codebase-map/map_lib.py` returns one
  `FeatureNode` per dossier `tools/codebase-map/map_lib.py#load_map_tree` parses: `tag` `feature.<feature>` (shared interface
  I16), `title` (the node's declared purpose, the field TOOL-dTotalRecall-16 names), `status`,
  `streams`, `decisions`, `globs`, the `symbols` TOOL-dTotalRecall-8 S12 admits where present, and
  `path`. The header's grammar, `tools/codebase-map/map_lib.py#parse_dossier`, is unchanged. `python
  tools/codebase-map/gen_map.py --feature-nodes`, a new mode of the mode group `tools/codebase-map/gen_map.py#main` builds,
  prints them, one JSON object per node, the rows S2 reads. Observed by AC1 and AC2.
- **S2** — The node in the namespace. `extract_feature` (TOOL-dTotalRecall-9 S1), landed in the
  playbook-render kit as `tools/playbook/record_extract.py#extract_feature(_ctx, path, text=None)`,
  a per-blob extractor under `tag_index`'s contract whose rows are cached per blob, extractor and
  version, gains the header as its second source: where the codebase-map kit resolves as an optional
  sibling through the inlined `resolve_kit_dir`, one row per node `gen_map.py --feature-nodes` prints
  (S1), read outside the process, since a kit imports no sibling kit (TOOL-dGroundRules-1 §4) and
  `tools/playbook/kit.toml` declares no codebase-map edge; how that read fits the per-blob contract is
  §8 F4's, resolved (a): per dossier blob, through a one-dossier form of S1's verb; tag
  its `tag`, `text` its title, `path` its dossier; a header row and a `gov:feature
  <tag>` anchor row of one tag fold into one member, the header its node and the anchor its site.
  Where the map does not resolve, anchor rows alone, as TOOL-dTotalRecall-9 lands them. Observed by AC2
  and AC3.
- **S3** — The move, `python tools/codebase-map/dossier_move.py apply`, over every dossier, after
  `plan`, which prints each section and its destination, and each seam with no proposal record as `to
  propose`, and writes nothing:
  - each `seam:` line of the `## Reuse affordance` block becomes one reuse-entry proposal through
    TOOL-dLinkedLibrary-1's `python reuse_entries.py propose --feature <feature> --name
    <feature>-<ordinal> --text "MUST reuse <seam text>" --need <phrase> --anchor "gov:feature
    <feature>" --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19`, `<phrase>` the seam text after
    its first ` — ` up to its first `;`; a seam whose directive passes the `block` budget of
    `tools/playbook/instruction_units.py#BUDGET_BYTES` is listed `not proposed · <feature>-<ordinal> ·
    <length> bytes`, never proposed; a
    `none — <why>` block proposes nothing;
  - a seam whose proposal record exists, any file under the build's `build/` folder ending
    `-build-TOOL-dLinkedLibrary-19-reuse-proposal-<feature>-<ordinal>.md`, the tail
    `tools/memory-tree/reuse_entries.py#derive_part_name` gives the name, is skipped, never re-proposed;
  - a seam whose `propose` exits non-zero is listed `not proposed · <feature>-<ordinal> · <the last
    line propose printed>`, and the move of its dossier's prose goes on (§8 F5). While
    TOOL-dLinkedLibrary-1 §8 F1's ask is open (the backlog row TOOL-dLinkedLibrary-27), every live
    `propose` refuses so, its line holding the text of `tools/memory-tree/reuse_entries.py#ASK_F1`,
    exit 2 (TOOL-dLinkedLibrary-1 §8 F8). The seam stays in the block the dossier keeps, so nothing is
    lost: a later `apply` proposes exactly the seams with no proposal record;
  - every other `## ` section, in order and byte for byte, goes into one record,
    `memory/builds/dLinkedLibrary/build/<date>-build-TOOL-dLinkedLibrary-19-dossier-<feature>.md`,
    `**Serves:** research TOOL-dLinkedLibrary-19`, under the H1 `# <feature> — the dossier's prose,
    moved from memory/map/features/<feature>.md`;
  - the dossier keeps its H1, its TOML fence, one line `Prose: <record path>` and its `## Reuse
    affordance` block, the seed LB-4 leaves with the map. A dossier already holding its `Prose:` line
    moves nothing; only its seams are read.
  `apply` exits 0 where each `not proposed` line is an over-budget length or a refusal naming the ask,
  and 1, after its writes, where any other refusal is listed. A second `apply` writes nothing.
  Observed by AC4, AC5 and AC7.
- **S4** — The prose gate. `scan_prose_offenders(dossier_texts)` in `map_lib.py` returns each dossier
  holding a `## ` heading other than `tools/codebase-map/map_lib.py#AFFORDANCE_HEADING`, or a
  non-blank line outside its H1, its fence, its `Prose:` line and that block;
  `test_dossier_holds_no_prose` in `tools/codebase-map/test_codebase_map.py` and its template
  `test_codebase_map.template.py` asserts the list is empty, in place of
  `tools/codebase-map/test_codebase_map.py#test_dossier_prose_headings_pinned`. The tuple of three
  pinned prose headings, `tools/codebase-map/map_lib.py#REQUIRED_HEADINGS`, is deleted with its one test.
  **Readers:** by name: `tools/codebase-map/map_lib.py`, the tuple's own definition and the comment
  over `AFFORDANCE_HEADING` that names it; `tools/codebase-map/test_codebase_map.py` and
  `tools/codebase-map/test_codebase_map.template.py`, each in its `test_dossier_prose_headings_pinned`
  · by value: the dossier-shape sentence of `tools/codebase-map/gen_map.py#_README` with its render
  `memory/map/README.md@c2e7969f7:13`, and the kit README's three pinned sections in its section
  "The contract in one paragraph" (`tools/codebase-map/README.md@c2e7969f7:125`), each rewritten to
  the header, the `Prose:` line and the affordance block; and the module docstring of
  `tools/codebase-map/replay-phrases.py`, which names the `## Constraints & why` prose as the fan-in
  `--floor` grades (`tools/codebase-map/replay-phrases.py@c2e7969f7:31`) and the `## Gaps` prose as
  where the last `--predictors` reading sits (`tools/codebase-map/replay-phrases.py@c2e7969f7:38`),
  each re-pointed to the moved record. The `## Shared seams` readers stay unit 52's (§3 Edges).
  Observed by AC6 and AC8.
- **S5** — The fixture, `python dossier_move.py --fixture [--plant <case>]`: a throwaway map with
  a foundation, two dossiers and a stub `reuse_entries.py`, its cases `move`, `ask-open`,
  `seam-long`, `none-affordance`, `twice`, `prose-back` and `map-absent`; under `ask-open` the stub
  refuses every `propose` with exit 2 and the `ASK_F1` line, then admits for a second `apply`; no
  plant is green. The codebase-map kit's `selftest.py` runs every case and asserts
  `read_feature_nodes` and `scan_prose_offenders` over its own inline dossiers. Observed by AC1, AC4
  to AC6.
- **S6** — The migration at this unit's pass: `apply` over every dossier under `memory/map/features/`,
  34 at `c2e7969f7` (DERIVED: `git ls-files memory/map/features/ | grep -c "\.md$"`), the regenerated
  map artifacts (`python tools/codebase-map/gen_map.py`), and
  `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION` moved. While the ask TOOL-dLinkedLibrary-27
  is open, the pass's `apply` moves every dossier's prose and files no proposal, listing each seam
  `not proposed` with the ask's refusal (S3); the one `apply` left for after dOrderedCharter lands the
  ask is §4 Migration's, owed against that backlog row. Observed by AC7.
- **S7** — The docs: the codebase-map README section on dossiers states the header as the node, the
  `Prose:` line and where prose now goes. NOT OBSERVED by a criterion: prose, graded by the
  `codebase-map kit selftest` doc arms and `memory hygiene` at the close.

## 3. Non-goals (OUT)

- The `feature` namespace row, its extractor's anchor source and its `role`: TOOL-dTotalRecall-9 S1's,
  and the selector TOOL-dLinkedLibrary-20's.
- Typed edges from the header (`part-of` from its globs, `decides` from its `decisions`):
  TOOL-dLinkedLibrary-17 and TOOL-dLinkedLibrary-22 read the header for them.
- The reuse entry, its proposal record and its disposition: TOOL-dLinkedLibrary-1's; the owner
  disposes each proposal S3 files.
- The affordance check, its grace list and `map_diff.py --drop-affordance-exempt`: they stay, reading
  the block the dossier keeps (§8 F1).
- Turning a constraint's prose into a typed directive unit: §8 F2.
- Dossier staleness: `tools/codebase-map/map_lib.py#measure_dossier_staleness` is untouched, and TOOL-dTotalRecall-8
  S12 re-keys it to body hashes.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-1` — `reuse.toml`, the `propose` verb S3 files each dossier's seam lines through, the proposal records it writes, and its refusal naming §8 F1's ask while that ask is open, which S3 lists
- **hands-off** `TOOL-dLinkedLibrary-20` — `feature.<name>`, the members derived from each dossier header that a feature-scoped unit selects
- **hands-off** `TOOL-dLinkedLibrary-4` — `feature.<name>`, the node a `gov:feature <tag>` anchor and a reuse entry's `reuse.tag` must both name, checked both ways
- **consumes-from** external — TOOL-dTotalRecall-9 S1's `extract_feature` and the `feature` row, landed in `tools/playbook/record_extract.py` and `tools/playbook/namespaces.toml`, TOOL-dTotalRecall-8 S12's `symbols` key and TOOL-dTotalRecall-16's purpose field; DEFERRED at base and built before this build run
- **hands-off** `TOOL-dLinkedLibrary-38` — `<feature>.<n>`, the part name unit 38 gives each seam's proposal (id 1)
- **hands-off** `TOOL-dLinkedLibrary-39` — the proposals anchored `gov:feature <feature>`, which unit 39 lists without red until accepted (id 2)
- **hands-off** `TOOL-dLinkedLibrary-50` — `--build` and `--unit`, the arguments unit 50 makes `apply` require (id 65)
- **hands-off** `TOOL-dLinkedLibrary-52` — `dossier_move.py apply`'s write order and the shared-seams readers, which unit 52 completes (ids 55, 66)
- **consumes-from** `TOOL-dLinkedLibrary-60` — `propose`'s valued `--feature`, which S3's call spells and which unit 60 lands before this unit's pass (id 2 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-74` — the migration's reuse-entry tags, which unit 74 keeps dotted (id 6 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- At `82a392696`: 32 dossiers under `memory/map/features/`, 370,182 bytes in all (PINNED), 82 `seam:` lines
  and one `none` block (each PINNED, measured at rev-1 with `grep` over the folder).
- At `c2e7969f7`: 34 dossiers under `memory/map/features/` (DERIVED: `git ls-files
  memory/map/features/ | grep -c "\.md$"`), every file there a dossier, each with the four sections
  `## Constraints & why`, `## Shared seams`, `## Gaps` and `## Reuse affordance`, some with further
  `## ` sections S3 moves with the rest; 397,203 bytes in all (PINNED), 87 `seam:` lines and one `none` block;
  no relative link in any dossier, so the moved prose needs no re-basing (each PINNED, measured at
  rev-7 with `grep` over `git show c2e7969f7:<dossier>`).
- At `c2e7969f7`, live `propose` refuses: the alignment brief
  `2026-12-06-prompt-TOOL-dLinkedLibrary-19-alignment-brief` ran `python
  tools/memory-tree/reuse_entries.py propose --feature roles --name roles-1 --text "MUST reuse x" --need
  y --anchor "gov:feature roles" --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19`, which printed
  `reuse-entry: refused · the instruction layer lists no reuse part yet: TOOL-dLinkedLibrary-1's ask
  F1 to dOrderedCharter, instructions_edit.py add --manifest <part>, has not landed · nothing written`
  and wrote nothing. Source: `tools/memory-tree/reuse_entries.py#run_propose` returns that line, exit
  2, whenever `tools/memory-tree/reuse_entries.py#read_ask_refusal` reads the edit tool's `--manifest`
  refusal; the ask is the backlog row TOOL-dLinkedLibrary-27 in `memory/builds/dLinkedLibrary/BACKLOG.md`.
- `tools/codebase-map/map_lib.py#load_map_tree` reads `features/*.md`;
  `tools/codebase-map/map_lib.py#render_cards_md` renders from the toml fences alone, its docstring
  says, so the move leaves `CARDS.md` byte-identical; `tools/codebase-map/map_lib.py#measure_typed_counts`
  reads whatever prose a dossier keeps.
- `tools/codebase-map/map_lib.py#parse_affordance` reads the block's leading `seam:` lines or its `none`
  line; the affordance check, `tools/codebase-map/map_lib.py#affordance_offenders`, and its grace list
  read the heading and the block, never the other prose.

### The dossier after the move

```markdown
# roles — the role catalogue and its renders

<the TOML fence, byte for byte as before the move>

Prose: memory/builds/dLinkedLibrary/build/<date>-build-TOOL-dLinkedLibrary-19-dossier-roles.md

## Reuse affordance

seam: <id> — reuse for <need>; extend via <point>
```

### Destinations

| Prose | Becomes | Through |
|---|---|---|
| a `seam:` line | a reuse-entry proposal, `unit.reuse.<feature>.<n>`, or, while the ask is open, a `not proposed` line | `reuse_entries.py propose` |
| `## Constraints & why`, `## Shared seams`, `## Gaps`, any other section | one record per feature, verbatim | `dossier_move.py apply` |
| the header | the `feature.<name>` node | `read_feature_nodes`, `extract_feature` |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `FeatureNode`, `read_feature_nodes`, `scan_prose_offenders` | class and functions, `map_lib.py` | `py.function`, asked at the pass |
| `dossier_move.py` with `plan`, `apply`, `--fixture` | module and verbs | none |
| `--feature-nodes` | mode of `gen_map.py` | none |
| `test_dossier_holds_no_prose` | test, `test_codebase_map.py` | none |
| `Prose:` | dossier line | none |
| `not proposed`, `to propose` | `apply` and `plan` output lines | none |
| `<date>-build-TOOL-dLinkedLibrary-19-dossier-<feature>.md` | one record per dossier, 34 at `c2e7969f7` (DERIVED, S6) | none |

### Migration

S6: one `apply` at the pass; its records land under this build, and every dossier shrinks to its
header, pointer and seed. The regenerated map artifacts are the generator's output. While the ask
TOOL-dLinkedLibrary-27 is open, that `apply` files no proposal and lists each seam `not proposed`
with the ask's refusal (§8 F5).

Left for after dOrderedCharter lands the ask: one more `apply`, spelled `apply --build dLinkedLibrary
--unit TOOL-dLinkedLibrary-19` once TOOL-dLinkedLibrary-50 S3 has landed, which moves nothing and
files exactly the seams with no proposal record, 87 at `c2e7969f7` (PINNED, §4 Evidence). It is owed
against the backlog row TOOL-dLinkedLibrary-27, whose accept is the ask, and recorded here; this
unit closes without it, since S3's listing of every refused seam is what AC7 observes.

### Rollout

Live at landing in gov. An adopter's dossiers keep their prose until its own build runs `apply`;
`test_dossier_holds_no_prose` reaches it with the kit update, so the kit's README names `apply` as the
update's step, and names a re-run of `apply` as the step that files the seams a refused `propose`
listed.

### Files touched (estimate)

- `tools/codebase-map/map_lib.py`: S1, S4, `KIT_CODEBASE_MAP_VERSION`
- `tools/codebase-map/dossier_move.py`: new, S3, S5
- `tools/codebase-map/selftest.py`: S5's arms
- `tools/codebase-map/test_codebase_map.py` and `tools/codebase-map/test_codebase_map.template.py`: S4
- `tools/codebase-map/gen_map.py` and its render `memory/map/README.md`: S1's `--feature-nodes`, S4's dossier-shape sentence
- `tools/codebase-map/README.md`: S4, S7
- `tools/codebase-map/replay-phrases.py`: S4's re-point
- `tools/playbook/record_extract.py`: S2
- `memory/map/features/`: every dossier
- `memory/map/generated/`: regenerated artifacts
- `memory/builds/dLinkedLibrary/build/`: one moved-prose record per dossier; no proposal record while the ask is open

### Alternatives rejected

- **A second extractor for header nodes.** PLAY-dOrderedCharter-19 S2 gives a namespace row one
  `extractor`; two sources of one tag through two rows would be two namespaces.
- **The prose kept, the header merely read as the node.** The clause moves the prose, and stale
  prose beside a live node is the defect the night pass measured.
- **The moved prose in a record per section.** One feature's sections cite each other; one record per
  feature keeps them in one place and one `Prose:` line points at it.

## 5. Production-readiness checklist

- security — no new surface: `apply` writes tracked files it composes; each proposal goes through
  TOOL-dLinkedLibrary-1's verb, which writes no instruction.
- perf / scale — `read_feature_nodes` parses the dossiers `load_map_tree` already parses; the move is
  one pass over the dossiers.
- error / empty / loading states — a dossier that fails `parse_dossier` stops `apply` naming it,
  before any write; a seam too long to propose, or whose `propose` refuses, is listed with its length
  or the refusal, not dropped, and stays in the block a later `apply` reads; a refusal other than the
  ask's exits 1.
- observability — `plan` prints every destination and every seam still to propose; `apply` prints
  every path it wrote and every seam it did not propose.
- risks — every seam's proposal reaches the owner at once when the later `apply` runs, 87 at
  `c2e7969f7` (PINNED, §4 Evidence); the reuse view (TOOL-dLinkedLibrary-5) lists them under
  `## Proposed, awaiting the owner`.
- testing — S5's fixture, run by the kit's `selftest.py`; S4's test in the map gate.
- migration — S6.
- user docs — the codebase-map README; no `help/` page covers the map.

## 6. Acceptance criteria

- **AC1** — When `python dossier_move.py --fixture --plant move` runs, `read_feature_nodes` returns
  two nodes, tags `feature.alpha` and `feature.beta`, each with its dossier's title and path.
  Red when: a dossier yields no node or a node's tag differs from its `feature` key.
- **AC2** — When `python record_extract.py` runs its `feature` extractor over a fixture holding the
  dossier `alpha` and the anchors `gov:feature feature.alpha` and `gov:feature feature.gamma`, in the
  grammar the landed extractor's `FEATURE_RE` reads (TOOL-dLinkedLibrary-4 §8 F8 settles
  whether a bare name is admitted, and the fixture's anchors follow it), the namespace holds two
  members, `feature.alpha` with its title and one site, and `feature.gamma`; under the plant
  `map-absent` it holds the two anchor members alone; `git grep -n -E "(import|from) map_lib\b" --
  tools/playbook/` prints nothing.
  Red when: `feature.alpha` is counted twice, the header is unread where the map resolves, or
  the extractor's kit imports the map's library.
- **AC3** — When `python gov_tag.py check` runs over the index built at this unit's tip, its summary
  names the `feature` namespace with one member per dossier, never `unarmed`.
  Red when: the header nodes do not reach the namespace.
  figure: DERIVED at observation, as `git ls-files memory/map/features/ | grep -c "\.md$"`; 32
  dossiers at `82a392696` (PINNED), 34 at `c2e7969f7` (DERIVED).
- **AC4** — When the plant `move` runs `apply` over a dossier holding three prose sections and a
  two-seam affordance block, the moved record holds the three sections byte for byte, the dossier
  holds its H1, fence, `Prose:` line and block alone, the stub `propose` records two calls whose
  names are `alpha-1` and `alpha-2`, and the plant `twice` shows a second `apply` writing nothing.
  When the plant `ask-open` runs, the first `apply` moves the same bytes, prints `not proposed ·
  alpha-1` and `not proposed · alpha-2` each with the `ASK_F1` line, files no proposal and exits 0,
  and the second `apply`, the stub admitting, records exactly the calls `alpha-1` and `alpha-2` and
  changes no dossier or moved-record byte.
  Red when: a prose byte changes in the move, a seam is neither proposed nor listed, a refused seam
  is lost to a later `apply`, the later `apply` re-moves prose, or a second run writes.
- **AC5** — When the plants `none-affordance` and `seam-long` run, the first proposes nothing for its
  `none` block, and the second lists its 700-byte seam under `not proposed` with its length.
  Red when: a `none` block yields a proposal, or an over-budget seam is proposed or dropped silently.
- **AC6** — When the plant `prose-back` adds a `## Gaps` section to a moved dossier,
  `scan_prose_offenders` names that dossier, and the fixture's map gate run prints
  `test_dossier_holds_no_prose` failing.
  Red when: prose written back into a dossier passes.
- **AC7** — When `python dossier_move.py plan` runs at this unit's tip, it prints no section left to
  move and lists `to propose` exactly the seams with no proposal record; `git ls-files
  memory/builds/dLinkedLibrary/build/ | grep -c "TOOL-dLinkedLibrary-19-dossier-"` prints the dossier
  count; and `python dossier_move.py apply` run again exits 0, leaves `git status --porcelain --
  memory/` empty, and prints one `not proposed` line per seam `plan` listed, each holding the text of
  `ASK_F1` or an over-budget length, so `grep "not proposed"` over its output piped to `grep -v -c -e
  "the instruction layer lists no reuse part yet" -e "bytes"` prints 0.
  Red when: a dossier keeps prose, a feature has no moved record, a seam is neither filed nor listed,
  or a refusal other than the ask's passes.
  figure: DERIVED at observation, the dossier count as `git ls-files memory/map/features/ | grep -c
  "\.md$"`, 34 at `c2e7969f7`; every seam is listed while TOOL-dLinkedLibrary-27 is open.
- **AC8** — When `git grep -n "REQUIRED_HEADINGS" -- tools/` runs at this unit's tip, it prints
  nothing.
  Red when: a reader of the deleted tuple remains.

## 7. Gates

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `policy fixtures` · `memory hygiene` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/codebase-map/selftest.py · covers AC1 AC4 AC5 AC6 · the `dossier_move.py --fixture` cases and the `read_feature_nodes` and `scan_prose_offenders` arms, its failing case the `prose-back` plant passing · none

New arm: tools/codebase-map/test_codebase_map.py · covers AC6 · `test_dossier_holds_no_prose` in place of the pinned-headings test, its failing case a dossier holding a `## Gaps` section · none

## 8. Open questions

- **F1 — Does the `## Reuse affordance` block move too?** Options: (a) it stays in the dossier as the
  seed of the reuse proposals S3 files, the rest of the prose moving; (b) it moves into the proposals
  and the affordance check, its grace list, `map_diff.py --drop-affordance-exempt` and their runbook
  lines go with it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: layer-library
  `[placements]` (LB-4, the owner's confirmation) keeps dossiers with the map and says "a dossier's
  `seam:` paragraph may seed a reuse proposal and cite the entry's tag", which presumes the paragraph
  stays; (b) also leaves seams ungated from this unit's landing until TOOL-dLinkedLibrary-4's both-ways
  check lands at a later order. widens: none · relaxes: none
- **F2 — Which prose becomes a unit?** Options: (a) each `seam:` line, a reuse-entry proposal, and
  every other section a record; (b) each `## Constraints & why` bullet a directive unit as well; (c)
  every section a record and no unit. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most
  feature-rich survivor: (c) moves no prose into units, failing the clause's "into units and records"
  (veto 1); (b) turns free prose into typed one-line statements by judgement, 32 dossiers of it (PINNED at `82a392696`), each
  a new instruction no owner proposed, a write surface the clause does not price (veto 3); (a) moves
  every seam, the one typed line the dossiers hold, into a unit through the owner's disposition.
  widens: none · relaxes: none
- **F3 — Where does the header join the namespace?** Options: (a) `extract_feature` reads the header
  as a second source where the map resolves; (b) a second namespace row with its own extractor; (c)
  `parse_dossier` writes tag rows itself. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3: (b)
  splits one tag across two rows, and (c) makes the map kit write the core index, which a kit never
  does to a sibling (TOOL-dGroundRules-1 §4); (a) reads the optional map from the core, as the core
  reads every optional sibling. widens: none · relaxes: none
- **F4 — How does the landed per-blob `extract_feature` read the header nodes?** F3's pick stands;
  this fork is its mechanism under the extractor as built. S2 placed the extractor in the memory-tree
  kit and read `gen_map.py --feature-nodes` once over the tree. It is
  `tools/playbook/record_extract.py#extract_feature(_ctx, path, text=None)`, called per blob and cached
  by blob, extractor and version, returning `None` for a Markdown path today; the owning descriptor is
  `tools/playbook/kit.toml` (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row
  25). Options: (a) per dossier blob: for a path under the map's `features/` directory the extractor
  pipes that blob's text to a one-dossier form of S1's verb, `gen_map.py --feature-nodes -`, so each
  row depends on its blob alone and is cached as every extractor row is; the extractor's version
  covers its own bytes and imports, not the verb's, so a `parse_dossier` change re-reads no cached
  dossier until the extractor moves; (b) one whole-tree run of `gen_map.py --feature-nodes` per index
  build, outside the per-blob cache, a change to `tag_index`'s contract that PLAY-dOrderedCharter's
  index owns; (c) `parse_dossier` imported in process per blob under a new `requires_if` row on
  `tools/playbook/kit.toml` for `codebase-map`, AC2's grep half then reversed. Recommendation: (a): it
  fits the contract as built, keeps `parse_dossier` the one header grammar and needs no edge, with
  the version caveat stated in the extractor's docstring. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — What does `apply` do when a live `propose` refuses?** At `c2e7969f7` every live `propose`
  refuses, exit 2, naming TOOL-dLinkedLibrary-1 §8 F1's ask, and writes nothing (§4 Evidence), until
  dOrderedCharter lands that ask, the backlog row TOOL-dLinkedLibrary-27. Rev-6 said nothing of it,
  so S6's `apply` built as written either aborted at the first seam or moved the prose and lost the
  seams. Options: (a) `apply` moves the prose, lists each refused seam `not proposed` with
  `propose`'s refusal line, skips a seam whose proposal record exists, and a later `apply` files
  exactly the seams left, which the affordance block the dossier keeps (F1) still holds; (b) `apply`
  probes `propose` first and refuses before any write while it refuses, so the move, the prose gate
  and the migration wait on the sibling build's ask. Recommendation: (a): it loses no seam, since
  each stays in the block a later `apply` reads, lands the node, the move and the gate now, and turns
  what is owed into one re-run (§4 Migration); (b) parks every scope item of this unit on an ask it
  does not own. RESOLVED (agent, 2026-12-06, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 19, NP-16, the night pass's
  `[p4-relations]`, layer-library `[placements]`, TOOL-dTotalRecall-9 S1 and -8 S12, and scout C's row
  19.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-38, TOOL-dLinkedLibrary-39, TOOL-dLinkedLibrary-50, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-60, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.
- rev-5 · 2026-10-28 · §2 S1 and S2 · §4 Inventory and Files touched · §6 AC2 · re-grounded on
  TOOL-dGroundRules-1 §4, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 56: `record_extract.py` reads the
  header nodes from `gen_map.py --feature-nodes`, a codebase-map verb this unit mints over its own
  `read_feature_nodes`, run by subprocess, and AC2 reds a memory-tree import of `map_lib`.
- rev-6 · 2026-12-03 · §2 S1, S2 · §3 Non-goals, Edges · §4 Files touched · §6 AC2 · §8 F4 added, open · §10 · `load_map_tree`, `parse_dossier` and `measure_dossier_staleness` are cited by symbol; `extract_feature` is restated as the landed per-blob extractor of `tools/playbook/record_extract.py`, its descriptor `tools/playbook/kit.toml`, Files touched re-pointed there, and how it reads the header nodes is the open fork F4; AC2's anchors are spelled in the landed `FEATURE_RE` grammar, deferring to TOOL-dLinkedLibrary-4 §8 F8, and its import grep reads the extractor's kit, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 25, 26.
- rev-7 · 2026-12-06 · §2 S1 to S6 · §3 Edges · §4 Evidence, Destinations, Inventory, Migration, Rollout, Files touched · §5 · §6 AC3, AC4, AC7 · §8 F5 added, resolved · §10 · by the brief 2026-12-06-prompt-TOOL-dLinkedLibrary-19-alignment-brief, against `c2e7969f7`. R1: live `propose` refuses naming TOOL-dLinkedLibrary-1 §8 F1's ask (backlog row TOOL-dLinkedLibrary-27); §8 F5 settles that `apply` moves the prose, lists each refused seam `not proposed` with the refusal, skips a seam whose proposal record exists, and exits 1 only on a refusal other than the ask's; S3, S5's new `ask-open` case, S6, AC4 and AC7 observe it, and the one `apply` left for after the ask lands is §4 Migration's. R2: S1, S4, S6, §4 Evidence and §10 cite `tools/codebase-map/gen_map.py#main`, `#_README`, `tools/codebase-map/map_lib.py#REQUIRED_HEADINGS`, `#AFFORDANCE_HEADING`, `#KIT_CODEBASE_MAP_VERSION` and the other map symbols, both test files' `#test_dossier_prose_headings_pinned`, and blob-pin `memory/map/README.md`, the kit README and `replay-phrases.py` at `c2e7969f7`, the last gaining its `## Gaps` line. R3: §4 Evidence states 34 dossiers at `c2e7969f7` (DERIVED) beside the 32 at `82a392696` (PINNED); AC3 and AC7 stay DERIVED at observation and count dossiers rather than spelling 32. Also: S2 states F4 resolved; the Destinations tag reads `unit.reuse.<feature>.<n>`, the part TOOL-dLinkedLibrary-60 landed; the 600-byte budget is cited as `tools/playbook/instruction_units.py#BUDGET_BYTES`. Hand-off changes forced by R1: to TOOL-dLinkedLibrary-52, the re-run skip of a seam whose proposal exists (its S39's second half) lands here, keyed by the record tail `<feature>-<n>`, and S39 keeps the write order and the partial-failure case; to TOOL-dLinkedLibrary-39, the anchored proposals it lists reach the tree at the later `apply`, not this unit's pass, their anchor unchanged. The interfaces to units 20, 4, 38, 50 and 74 stand.

## 10. Reuse audit

The seams extended are `tools/codebase-map/map_lib.py#parse_dossier` and
`tools/codebase-map/map_lib.py#load_map_tree`, which S1 reads rather than re-parsing;
`tools/codebase-map/map_lib.py#parse_affordance`, which S3 reads for the seam lines;
TOOL-dTotalRecall-9 S1's `extract_feature`, which S2 widens to a second source; and
TOOL-dLinkedLibrary-1's `propose`, `tools/memory-tree/reuse_entries.py#run_propose`, through which
every seam becomes a proposal, whose refusal line, `tools/memory-tree/reuse_entries.py#ASK_F1`, S3
reads rather than re-deriving the ask's state, and whose record tail,
`tools/memory-tree/reuse_entries.py#derive_part_name`, S3's skip keys on. `python
tools/codebase-map/reuse_lookup.py "make the dossier header the feature node and move dossier prose
into records"` ranked `records`, `prose`, `load_dossier_texts` and `measure_dossier_staleness`; none
derives a node or moves prose, so no existing seam fits the move and S3 adds it. Scout C cited
`parse_dossier`, `REQUIRED_HEADINGS`, `AFFORDANCE_HEADING`, `render_cards_md` and
`measure_typed_counts` by line at base, each re-verified by symbol at `c2e7969f7` in `map_lib.py`; it
read `render_cards_md` as a reader of the prose, where `tools/codebase-map/map_lib.py#render_cards_md`
renders from the toml fences alone.

Recall terms used: `python tools/memory-recall/query.py "what becomes of the codebase-map dossier header and prose" --terms "dossier header feature node NP-16 prose moved units records parse_dossier extract_feature reuse affordance"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@b061c5a171f6 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@b061c5a171f6 class=claimed -->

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
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-3-prompt-writer.md]
