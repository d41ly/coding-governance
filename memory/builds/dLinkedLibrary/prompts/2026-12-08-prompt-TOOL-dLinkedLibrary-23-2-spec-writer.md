**Serves:** log TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

# gov-spec-writer handoff — TOOL-dLinkedLibrary-23

<!-- gov:handoff role=gov-spec-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-23 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-2-spec-writer.md role-sha=f481a5bda682 task-sha=02b5553ca8e6 -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-23 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-23`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise the spec named under card:route from rev-5 to rev-6, as brief:goal states, by working through items B1 and B2 of brief:items. For B1, re-read the commit and the head code that B1 names, and WIRE-INTO-PROJECT.md. Then restate every precondition, S-item, criterion and Files touched path against what exists. For B2, probe the renderer's adopt path over the fixture B2 describes and record the result as DERIVED. Retirement is the answer only when that probe shows the renderer already keeps and wires the pre-existing harness files and the legacy list and the per-paragraph proposal already exist. In that case, settle retirement as a fork under the delegated mandate in section 1 and section 9, in the mark form brief:items gives. Otherwise, restate the unit as the gap that remains against the renderer.

Framed by: memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-1-prompt-writer.md task-sha=229589e0e5b2

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md` (rev-5) to rev-6 at the run branch's head `ec2c4c4a4`, so its build pass can build it as written, or retire it if the gap is closed. Rev-5 states an installer that no longer exists: three of its Files touched are untracked at the head (`help/adopting-instructions.md`, `tools/agent-instructions/adopt-agent-instructions.sh`, `tools/playbook/adopt_instructions.py`; DERIVED by `git ls-files` at `ec2c4c4a4`). The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
- **B1 — what replaced the kit.** PLAY-dOrderedCharter-31 (`5e98256fe`) retired the agent-instructions kit into the renderer: `tools/playbook/render_playbook.py` now wires every harness's file to `AGENTS.md`, and `tools/playbook/instruction_units.py` and the shrink-only ledger `memory/project/instructions-legacy.txt` carry a legacy-block reading. Read that commit and the code at the head, and restate every precondition, S-item, criterion and Files touched path against what exists, by full `path#symbol`. Unit 3 (`b4199ec1c`) also rewrote `WIRE-INTO-PROJECT.md` today: re-read it.
- **B2 — is the gap still open.** Section 1's gap is gap-deploy-26: an adopter's own `CLAUDE.md`, `GEMINI.md` and Copilot instructions stay unwired until a forced overwrite. Probe the renderer's adopt path over a fixture holding a pre-existing harness file (under `%TEMP%/<short-name>`), and record what it does as DERIVED: keeps the bytes as a legacy block, refuses, or overwrites. If the renderer already keeps and wires them, and the legacy list and the per-paragraph proposal already exist, settle retirement as a fork under the delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`. Otherwise restate the unit as the remaining gap against the renderer.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-6 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
- Unit 23 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-23` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md@31b2b52ce69c class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 23, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md@7c8bd080df0c class=claimed -->

````
# TOOL-dLinkedLibrary-23 — `adopt.instructions`: an adopter's own instruction files kept verbatim as a legacy block, every harness file wired at once, each paragraph ruled once

**Status:** DEFERRED · rev-5 · 2026-10-28 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0260@c677f704 whole
**Carries:** node:item.adopt.instructions

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-23-deviation-231.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-23-deviation-231.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-23-deviation-232.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-23-deviation-232.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

An adopter's own `CLAUDE.md`, `GEMINI.md` and Copilot instructions stay unwired at install until
`--force` overwrites them (gap-deploy-26,
`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md:416`): today's
installer refuses an existing harness file (`tools/agent-instructions/adopt-agent-instructions.sh@efe7c726:114-115`)
and, forced, replaces it (:133-140). This unit makes install keep every such file's bytes as a legacy
block after the project block, wire every harness file at once, hold the block on the shrink-only
legacy list from install on, and propose each paragraph as a repository unit, an amendment of a gov
unit or a drop for the owner to rule once (IA-5, the adopter-instructions record item 15,
`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-adopter-instructions.md:180-184`).

## 2. Scope (IN)

Build-run preconditions this unit calls and does not build: the renderer of record and its
`entry-files` scope, the legacy list `tools/playbook/instructions-legacy.txt` and its render gate
under `instructions.legacy` (PLAY-dOrderedCharter-20 S5, S8); the overlay and its one writer
`write_overlay_units` (PLAY-dOrderedCharter-32 S1, S8) through `instructions_edit.py add --manifest
overlay` (PLAY-dOrderedCharter-15 S2); the project block (PLAY-dOrderedCharter-2 S8, -34 S1); the
`instructions-legacy` population, keyed `site · path`, with `read_rows`, `write_rows` and
`compare_to_base` (TOOL-dWitnessedBar-18 S1, -13 §4); the region factory `read_region` and
`splice_region` (TOOL-dLinkedLibrary-18 S2, I14's write half by the name that unit gives it, since
the generator already defines an `apply_region` of another signature); the `marker` namespace
(TOOL-dLinkedLibrary-12, I13); and the `adopt` dispatcher, the `ruling` kind and the door's
`--imported-from` (TOOL-dLinkedLibrary-8 S2, S3, §4 "The kinds").

- **S1** — The capture, `python tools/playbook/core.py adopt instructions --build <slug> --unit <id>`,
  the verb TOOL-dLinkedLibrary-8 S3 reserves, dispatched as a subprocess to a module of `core.py`'s own
  kit, `tools/playbook/adopt_instructions.py`. For each harness file the `entry-files` scope wires
  (`CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursorrules`, `.windsurfrules`, the
  set `alias_path` names today, `tools/agent-instructions/adopt-agent-instructions.sh@efe7c726:49-58`) that exists and is not already
  wiring (a pointer, a symlink or a copy of the charter), it appends one legacy pair, I23, to the
  charter's tail after the `gov:playbook` region, its body the file's bytes verbatim, through
  `splice_region`; pairs follow that set's order. Observed by AC1 and AC6.
- **S2** — Wired at once, none overwritten. After every capture, one `render_playbook.py
  --render-scope entry-files` wires every harness file; the scope refuses to replace a harness file
  that is neither wiring nor captured in a pair, naming it, so no path writes over an adopter's bytes.
  Observed by AC1 and AC2.
- **S3** — The legacy list. Each pair is one row of the `instructions-legacy` population: path
  `<charter>#legacy:<src>`, count the pair's paragraphs (§4 "Paragraphs"), the install's sha,
  disposition `seeded`, written by `write_rows`. Observed by AC1.
- **S4** — The adopter's list is its own. A `project-owned` `[[files]]` rule for
  `instructions-legacy.txt` in `tools/playbook/kit.toml`, after its `**` engine rule, so `update`
  never writes the file in an adopter and gov's rows never reach one; `adopt instructions` creates it
  at install. An absent list reads as an empty population. Observed by AC7.
- **S5** — Admitted at install only, shrink-only after. The render gate's legacy half
  (`render_playbook.py --check-render`, PLAY-dOrderedCharter-20 S8, re-pointed to the ledger by
  TOOL-dWitnessedBar-18 S5) reads each legacy pair beside its row: a pair with no row, a row with no
  pair, or a paragraph count unequal to the row's count is red; against the compare base, a key the
  base lacks or a count above the base's is red as `gained` or `raised`, except where the list is
  absent at the base, which is the install's own seed. Observed by AC3.
- **S6** — Under `refuse`. `instructions.legacy = refuse` reds every listed row (PLAY-dOrderedCharter-20
  S8), so a strict install carrying an existing `CLAUDE.md` captures it and cannot land until every
  paragraph is ruled and the pair is gone; `adopt instructions` prints `legacy — refuse: <n>
  paragraph(s) to rule before the first landing`. Observed by AC4.
- **S7** — The proposals. `core.py adopt instructions` with no flag prints each unruled paragraph:
  its key `<src>#p<sha8>`, its first 80 characters, and three options, `unit`, `amend <gov tag>` (the
  gov unit sharing most words with it, over `instructions_edit.py list`) and `discard`. `--rule <key>
  unit|amend <tag>|discard --reason <text>`, on the owner path TOOL-dLinkedLibrary-8 S5 uses, writes one
  `ruling` record through `gov_record.py new ruling --imported-from <src>` (Subject the key, Ruling
  the choice), then applies it: `unit` adds a `repo.legacy.<src-stem>.<n>` unit with the paragraph's
  text and `amend` the same with `amends=<tag>@<hash8>`, each by `instructions_edit.py add --manifest
  overlay`; `discard` adds nothing. The paragraph then leaves its pair through `splice_region` and the
  row's count falls by one; at zero the pair and the row go. A second ruling for one key exits 2
  naming the first. Observed by AC5.
- **S8** — The item, `item.adopt.instructions`, one `[[item]]` row of `tools/loop/loop.toml` beside
  TOOL-dLinkedLibrary-8 S9's five, spelled whole in TOOL-dDeclaredLoop-12's schema in §4 "The item"
  (flow-steps.md:718): one `command` actor, `inputs` each naming a layer tag, an `allowance`, `returns`
  written `record-kind.ruling@1` (TOOL-dDeclaredLoop-24 §4 "Records at a version"), a closed outcome set
  with one route per outcome, proven by the legacy pairs and the `ruling` records, each proposal an
  owner item ruled once, and `program = "adopt"` in place of `step`, TOOL-dLinkedLibrary-8 §8 F2's open
  ask. flow-steps' Needs cell, the install, names the item's caller and no declared item, and
  `check_program` refuses a need naming no row, so `needs` is empty. Observed by AC8.
- **S9** — The marker member `marker.legacy` (I13), registered through TOOL-dLinkedLibrary-12's
  namespace rows with the check that reads it, `render_playbook.py --check-render`. Observed by AC8.
- **S10** — The docs: a new page `help/adopting-instructions.md` (what install does with existing
  files, the block, the list, ruling a paragraph, the strict case) with its line in `help/README.md`,
  and `WIRE-INTO-PROJECT.md`'s agent-instructions step rewritten to it. Observed by AC9.
- **S11** — The leg `adopt instructions selftest`, argv `python
  {prefix}/playbook/adopt_instructions.py --selftest`, chunk `selftests`, subject `kit`, declared once by
  `python tools/run-gates/leg_factory.py new` as a `[[gate_leg]]` row of `tools/playbook/kit.toml`, the
  kit of `adopt_instructions.py`, and rendered into `tools/gate-legs.json` by its `--write`
  (TOOL-dWitnessedBar-11 S1 to S3). It holds every manifest key the factory's gate grades, a `ceiling`
  measured at its first clean run and a `purpose` among them, and `enforces = ["practice.verify"]`, the
  tag TOOL-dWitnessedBar-51 S12 gives a self-test leg, since this unit's clause is in no v2
  `[enforcement]` row and PLAY-dOrderedCharter-7 S3's meta-check reds a leg with no `enforces`.
  Observed by AC10.

## 3. Non-goals (OUT)

- The renderer, its scopes, the render gate and the base legacy list: dOrderedCharter's
  (PLAY-dOrderedCharter-20). A copy-mode alias going stale at a charter change, gap-deploy-26's other
  half, is closed there: the `entry-files` scope renders every alias, so no alias is a copy.
- The `ruling` kind, the door and the `adopt` dispatcher: TOOL-dLinkedLibrary-8's.
- The overlay and its writer: PLAY-dOrderedCharter-32's; this unit calls the instruction command.
- Judging whether a paragraph contradicts a gov unit: the record's item 11 calls that semantic, and
  the owner's ruling is the judge.
- A `.gemini/settings.json` merge: the renderer's scope owns how GEMINI.md is wired.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `read_region`, with `splice_region`, the one region contract each legacy pair is read and rewritten through
- **consumes-from** `TOOL-dLinkedLibrary-12` — `marker`, the namespace `marker.legacy` joins, so the `gov:legacy` word is registered and not refused as unregistered
- **consumes-from** `TOOL-dLinkedLibrary-8` — `origin`, the `imported:<path>` value each ruling record carries through the door's `--imported-from`, beside the `adopt` dispatcher's reserved `instructions` verb, the `ruling` kind and the census class `instruction-file`
- **consumes-from** external — dOrderedCharter, built before this build run: `render_playbook.py`'s `entry-files` scope and `--check-render`, `instructions_edit.py`, the overlay (PLAY-dOrderedCharter-20 S5, S8, -15 S2, -32 S8)
- **consumes-from** external — dWitnessedBar: the `instructions-legacy` population and the factory (TOOL-dWitnessedBar-18 S1, -13 §4)
- **consumes-from** `TOOL-dLinkedLibrary-37` — `imported:<path>`, graded on provenance by `derive_origin` from that unit on, so each ruling record `--rule` writes in the adoption build's own folder reads green (id 58)
- **hands-off** `TOOL-dLinkedLibrary-40` — `marker-words.toml`, where unit 40 writes the `legacy` row S9 meant; this unit's ledger answers AC8 AMENDED (id 3)
- **hands-off** `TOOL-dLinkedLibrary-52` — `adopt_instructions.py`, its capture, paragraph key, ruling value and leg, which unit 52 hardens (ids 9, 40, 63, 21, 60, 62, 61, 36, 47)
- **hands-off** `TOOL-dLinkedLibrary-64` — AC8's namespace half, which unit 64 answers AMENDED in this unit's ledger (id 8 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `wire()` refuses an existing non-wiring harness file without `--force` (:114-115), and with it
  removes the file before writing the alias (:133-140); govkit runs the script with no flags
  (`tools/agent-instructions/kit.toml@0c1e9859:36-38`).
- `build_region` keeps every authored byte before and after the `gov:playbook` region and replaces
  only its contents (`tools/playbook/render_playbook.py@c1c4db56:757-775`), so bytes in the charter's tail
  survive every re-render.
- `instructions.legacy` allows `shrink-only` and `refuse`, default `shrink-only`, owner dOrderedCharter
  (`tools/policy/catalogue.toml@c95b2e7f:1361-1365`); v2's strict preset sets `refuse` (v2:1680).
- A `project-owned` rule means "the target authors it — gov supplies no bytes for this source, ever"
  (`tools/govkit/govkit.py@ad5cb225:406`), the carve-out the codebase-map and workflows kits already use.
- TOOL-dWitnessedBar-18 §4 registers `instructions-legacy` at `tools/playbook/instructions-legacy.txt`,
  shrink-only, key `site · path`, in `tools/playbook/kit.toml`.

### The legacy pair (I23, refined)

```
<!-- gov:playbook -->
…the rendered charter, the project block among it…
<!-- /gov:playbook -->
<!-- gov:legacy src=CLAUDE.md -->
…CLAUDE.md's bytes, verbatim…
<!-- /gov:legacy src=CLAUDE.md -->
<!-- gov:legacy src=GEMINI.md -->
…
<!-- /gov:legacy src=GEMINI.md -->
```

The close marker carries `src=` so each pair has its own open and close line, the one-open-one-close
contract of I14; I23 proposed a bare close, which two pairs would share (§8 F3). A file whose bytes
lack a final newline gains one before the close line; nothing else changes.

### Paragraphs

A paragraph is a run of lines between blank lines, a fenced block kept whole. Its key is
`<src>#p<sha8>`, the first eight hex of the SHA-256 of its text with whitespace runs folded to one
space, so a key survives a re-wrap and two identical paragraphs share one ruling.

### The item

```toml
# tools/loop/loop.toml
[[item]]
tag = "item.adopt.instructions"
program = "adopt"                   # in place of `step`: TOOL-dLinkedLibrary-8 §8 F2's ask
actor = "command:adopt.instructions"
needs = []                          # the install runs it; no declared item precedes it
inputs = ["layer.instruction:the harness files the entry-files scope wires", "layer.instruction:the instructions-legacy list"]
allowance = ["product", "records"]  # the charter's tail, the harness files and the list; the ruling records
returns = "record-kind.ruling@1"
outcomes = ["captured", "ruled", "none"]
witness = { class = "history", by = "the legacy pairs and the ruling records" }
owner = "dLinkedLibrary"
[item.routes]
captured = "stand-in:tools/playbook/core.py"   # each paragraph an owner item, ruled once by `--rule`
ruled = "transition"
none = "transition"
```

`captured` leaves paragraphs to rule, and today's tool for the owner gate flow-steps names is S7's
`--rule`; `ruled` is every pair drained, `none` no harness file to capture. `returns` names the `ruling`
kind at version 1, its first pin. Whether a `transition` route from an item outside the five steps
joins TOOL-dDeclaredLoop-13's tables waits on the same F2 ask.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `adopt_instructions.py` | file, `tools/playbook/` | none |
| `capture_legacy`, `derive_paragraphs`, `apply_ruling` | functions | `py.function`, asked at the pass |
| `adopt instructions`, `--rule` | verb and flag of `core.py` | `cli.flag`, asked at the pass |
| `<!-- gov:legacy src=… -->`, `<!-- /gov:legacy src=… -->` | markers | none |
| `marker.legacy` | namespace member | none |
| `item.adopt.instructions` | item row | none |
| `unit`, `amend`, `discard` | values of the `ruling` kind's `Ruling` field | none |
| `adopt instructions selftest` | leg | none |
| `help/adopting-instructions.md` | help page | none |

### Migration

None in gov, which carries no legacy pair. An adopter installed before this unit with a file
`--force` replaced has lost those bytes already; one installed without `--force` still holds its
file unwired, and `adopt instructions` captures it on its next run.

### Rollout

Live at landing. The `refuse` path is the strict preset's and lands with it; the default
`shrink-only` admits the block at install and only lets it shrink.

### Files touched (estimate)

- `tools/playbook/adopt_instructions.py` (new): S1, S3, S5, S6, S7, its plants
- `tools/playbook/core.py`: the `instructions` verb's dispatch
- `tools/playbook/render_playbook.py`: S2's refusal in the `entry-files` scope and S5's pair join
- `tools/playbook/kit.toml`: S4's `project-owned` rule and S11's `[[gate_leg]]` declaration
- `tools/playbook/namespaces.toml`: S9's member
- `tools/loop/loop.toml`: S8's row
- `tools/agent-instructions/adopt-agent-instructions.sh`: its `wire` refusal message names `adopt instructions`
- `tools/gate-legs.json`: rendered by `leg_factory.py --write`
- `WIRE-INTO-PROJECT.md`, `help/adopting-instructions.md` (new), `help/README.md`: S10

### Alternatives rejected

- **The block inside the region, re-emitted from a store.** A second copy of the bytes beside the
  charter; the authored tail already survives every render.
- **`--force` with a backup file.** Leaves the adopter's rules unrendered and unwired, the gap itself.
- **One proposal record per paragraph written at install.** The pair already holds each paragraph
  and its key derives from the text; a record is written when the owner rules, the fact that changes.

## 5. Production-readiness checklist

- security — install writes only the charter's tail, the list and the harness files the scope
  owns; captured bytes are data between markers and are never executed or rendered as gov rules;
  `--rule` passes the owner proof, so no automated caller rules a paragraph.
- perf / scale — one read per harness file at install; one region rewrite and one row write per
  ruling.
- error / empty / loading states — no harness file: nothing captured, exit 0 with `legacy — none`;
  an unparseable pair: exit 2 naming its line; an absent list: an empty population.
- observability — `adopt instructions` prints each paragraph's key and the count left.
- risks — a harness file over a harness's own size limit stays captured whole, and the renderer's
  limit refusal (PLAY-dOrderedCharter-34) names the legacy block's contribution.
- testing — the plants below, red and green, and the base installer's refusal.
- migration — none in gov.
- user docs — `help/adopting-instructions.md`, S10.

## 6. Acceptance criteria

- **AC1** — When `python adopt_instructions.py --fixture --plant three-harness` installs into a
  scratch repository under `%TEMP%/ai3` holding its own `CLAUDE.md`, `GEMINI.md` and Copilot
  instructions file, the charter holds three legacy pairs after the region, each body
  byte-equal to its file's original bytes, each harness file is wiring to the charter, and the list
  holds three rows whose counts equal each pair's paragraphs.
  Red when: a file's bytes are lost or altered, a harness file is left unwired, or a row is missing.
- **AC2** — When `--plant today` runs the base blob of `adopt-agent-instructions.sh` (`git show
  5fede642:<path>`) over the same fixture with `--aliases "claude gemini copilot"`, it exits 1
  naming `CLAUDE.md` as not wiring, and the new path over the fixture exits 0.
  Red when: today's installer is not seen to refuse, or the new path refuses.
- **AC3** — When `--plant gained-row` adds a row to the fixture's list after the install commit,
  `python render_playbook.py --check-render` exits 1 naming the row as `gained`; without the plant it
  exits 0.
  Red when: a row added after install passes.
- **AC4** — When `--plant strict` installs over a fixture with `.governance/policy.toml` setting
  `instructions.legacy = "refuse"` and an existing `CLAUDE.md`, `--check-render` exits 1 naming
  `AGENTS.md#legacy:CLAUDE.md`; after `--rule` on every paragraph the pair and the row are gone and it
  exits 0.
  Red when: a strict install lands with an unruled paragraph.
- **AC5** — When `--plant rule` runs `core.py adopt instructions --rule <key> unit --reason r`, a
  `ruling` record carrying `- **Origin:** imported:CLAUDE.md` is written, the overlay gains a
  `repo.legacy.claude.1` unit with the paragraph's text, the pair loses that paragraph and the row's
  count falls by one; a second `--rule` on the key exits 2.
  Red when: a ruling leaves the paragraph in the block, or one key is ruled twice.
- **AC6** — When `--plant rerun` runs the capture again after AC1, nothing is appended, and a harness
  file that is already a copy of the charter is never captured.
  Red when: a re-run duplicates a pair.
- **AC7** — When `git grep -n -A1 "instructions-legacy.txt" tools/playbook/kit.toml` runs, a
  `[[files]]` rule after the `**` engine rule names it `project-owned`.
  Red when: an update could write gov's list over an adopter's.
- **AC8** — When `python loop_lib.py --check` runs in the loop kit at the pass tip, `check_program`
  reads `item.adopt.instructions` and finds nothing in it, and over a scratch copy of `loop.toml` whose
  row drops its `none` route it exits 1 naming the item and the outcome; and `grep -n "marker.legacy"
  namespaces.toml` finds its row.
  Red when: the item row is missing or outside the program check, or the namespace row is missing.
  fixture: needs TOOL-dLinkedLibrary-8 §8 F2's ask landed in dDeclaredLoop; until then the row is a
  stand-in the check names.
- **AC9** — When `grep -n "legacy block" adopting-instructions.md` runs over the help page, it finds
  the sections on the block, the list, ruling and the strict case.
  Red when: the page is absent or omits one.
- **AC10** — When a probe reads `tools/gate-legs.json` at the pass tip, the row named `adopt
  instructions selftest` carries `enforces` holding `practice.verify` and an argv naming
  `adopt_instructions.py --selftest`, and `python leg_factory.py --list` run from `tools/run-gates/`
  names its declaring file `tools/playbook/kit.toml`.
  Red when: the leg is hand-written into the manifest or carries no `enforces`, which
  PLAY-dOrderedCharter-7 S3's meta-check reds with no pending row to excuse it.

## 7. Gates

`agent-instructions wiring` · `govkit acceptance matrix` · `playbook render wiring` · `playbook render selftest` · `playbook validity gate` · `policy check` · `policy fixtures` · `memory hygiene` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

The `adopt instructions selftest` leg S11 adds is named by the arm line below, since the leg join
resolves names against the manifest at base.

New arm: tools/playbook/adopt_instructions.py --selftest (the `adopt instructions selftest` leg) · covers AC1 AC2 AC3 AC4 AC5 AC6 · the six plants over scratch repositories under `%TEMP%`, the failing case a planted list row gained after install, staged by removing S5's base compare · none

## 8. Open questions

- **F1 — Where do an adopter's legacy rows live, when an update overwrites gov's list?** Options:
  (a) the same file, `project-owned` in the playbook kit, so gov never ships it and an adopter
  authors it at install; (b) a second population in the overlay `.governance/instructions.toml`;
  (c) gov's engine file, rewritten at every update. (b) splits one population into two homes and two
  readers; (c) loses every adopter row at its first update. RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, by the tie-break: reuse of govkit's `project-owned` carve-out
  (`tools/govkit/govkit.py@ad5cb225:406`), one population, one home, one reader. widens: none · relaxes: none
- **F2 — Where does the legacy block sit?** Options: (a) in the charter's authored tail, after the
  `gov:playbook` region; (b) inside the region, re-emitted at each render from a stored copy. (b) is a
  second copy of the adopter's bytes. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3:
  `build_region` keeps the tail byte for byte (`tools/playbook/render_playbook.py@c1c4db56:757-775`), and the tail follows the
  whole region, the project block included, which is the clause's "after the project block".
  widens: none · relaxes: none
- **F3 — The close marker's spelling.** I23 proposed `<!-- /gov:legacy -->`, one close shared by
  every pair, which the region factory's one-open-one-close contract (I14) refuses. Options: (a) the
  close carries `src=<path>`; (b) one pair holding every file. (b) loses the per-file row the list
  keys. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3; I23's owner refines its spelling, said
  in this unit's return. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 23, the adopter-instructions record
  items 15 and IA-5 and its folds' item 15, flow-steps.md:718, PLAY-dOrderedCharter-15, -20, -32,
  TOOL-dWitnessedBar-18, TOOL-dLinkedLibrary-8's `adopt` dispatcher and `ruling` kind, I14, I23 and
  scout D's row for this unit.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-37, TOOL-dLinkedLibrary-40, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 S8, S11 · §4 The item, Files touched · §6 AC8, AC10 · §7 · re-grounded by the
  cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 67 and 68: the
  leg is declared through `leg_factory.py new` in `tools/playbook/kit.toml` with `enforces`, and the
  item row is spelled whole in TOOL-dDeclaredLoop-12's schema, graded by `check_program`; Files touched
  drops the `ruling` row's values, since TOOL-dTotalRecall-1's row has no value column and the paragraph
  values sit on TOOL-dLinkedLibrary-8's `ruling` row of the factory's per-kind table.
- rev-5 · 2026-12-03 · §7 · the leg line drops `agent-instructions self-test`, a leg PLAY-dOrderedCharter-31 deleted with the agent-instructions kit it retired into the renderer, no leg carrying that suite now; `agent-instructions wiring`, which the renderer now runs, stays, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seams extended are the renderer's `entry-files` scope and render gate (PLAY-dOrderedCharter-20
S5, S8) over `build_region` (`tools/playbook/render_playbook.py@c1c4db56:757`), whose authored tail holds the
block; govkit's `project-owned` role (`tools/govkit/govkit.py@ad5cb225:406`); the region factory (I14);
TOOL-dLinkedLibrary-8's `adopt` dispatcher, `ruling` kind and `--imported-from`; and the instruction
command `instructions_edit.py add --manifest overlay` (PLAY-dOrderedCharter-15 S2), each line at base
verified by reading it. `python tools/codebase-map/reuse_lookup.py "wire an existing harness
instruction file into the charter without overwriting its bytes"` ranked `wired`, `parse_charter`,
`resolve_charter_path` and `resolve_harness_path`; none captures a file before wiring, so no existing
seam fits the capture and S1 adds it in the playbook kit. Scout D placed the refusal at
`tools/agent-instructions/adopt-agent-instructions.sh@efe7c726:114-115` and the overwrite at :142-146; source puts the overwrite in the
`case` at :133-140 and `_wire_pointer_or_copy` at :142-146, both of which remove the file first.

Recall terms used: `python tools/memory-recall/query.py "what happens to an adopter's existing CLAUDE.md at install" --terms "legacy block adopt.instructions CLAUDE.md GEMINI.md copilot wiring force overwrite instructions.legacy shrink-only"`
````

### task:reuse

<!-- gov:fact key=cmd:6084c9ca97e0:78e6b7217a7e class=witnessed -->

```
not searched — the record has no Matches section · memory/builds/dLinkedLibrary/build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@bcc204757558 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-23 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-rev6-brief.md
```

### framing:population

The single unit TOOL-dLinkedLibrary-23.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

The job is complete when every line of brief:acceptance holds for the spec. Its section 9 rev-6 line must list B1, B2 and the brief. The spec must either carry the retirement fork or restate the remaining gap, and any Edges mirror the revision moves must be named in the return.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-23-2-spec-writer.md]
