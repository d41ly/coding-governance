**Serves:** log TOOL-dWellOiledMachine-54
**Caused-by:** TOOL-dWellOiledMachine-54

# gov-spec-writer handoff — TOOL-dWellOiledMachine-54

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-54 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-2-spec-writer.md role-sha=f481a5bda682 task-sha=fe5949ebab6c -->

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
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-54 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-54`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise spec 54, the spec path under card:route, from rev-7 to rev-8. Follow the five rows of brief:items so that unit 54 reads offer as - until TOOL-dPlacedRequest-112 lands, and so that S6 and §4 name the files the preset check touches. Write only in the spec folder named under allowance, then run your three gates over spec 54.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-1-prompt-writer.md task-sha=cc9e7d6af3ff

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
Unit 54's builder handed the unit back unbuilt on 2026-12-15, with two defects in spec 54 rev-7.

First, §2 S1 reads a lease's `offer` (field 17) through the verb TOOL-dWellOiledMachine-52 §8 F3 asks
dPlacedRequest for. That verb is ask TOOL-dPlacedRequest-112, open in `memory/builds/dPlacedRequest/BACKLOG.md` and
dispositioned KEEP, outside that build's goal. No verb at HEAD prints field 17: `print_claims`,
`print_lease_status` and `print_lease_witness` in `tools/unattended/unattended.sh` each print other fields.

Second, §2 S6 runs `check_role_models` beside `check_repo_presets`, but `tools/policy/policy.py#validate` calls
`check_repo_presets` only for a file with a top-level `presets` table. AC6's planted file has none, so the refusal
fires only if `validate` calls `check_role_models` itself. That puts `tools/policy/policy.py` in this unit, and
§7's New arm already names `tools/policy/check_policy.py`; neither is in §4 Files touched.

The main loop resolved both by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, on the
precedent the owner set at TOOL-dWellOiledMachine-52 §8 F3 (2026-10-29): the pass builds no read before the verb
lands. This revision restates the spec so that unit 54's builder can build it.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
1. S1 states that until TOOL-dPlacedRequest-112 lands, `discover.py` writes `-` as every row's `offer` and reads no
   lease field past the fifth. It names that ask as the condition that changes it, and it adds no parser of the
   lease commit. S3 item 5 stays as written, a pure filter over the row's `offer`, and is observed on fixture rows
   only. §3 Edges and the §4 example agree with S1: a live read shows `offer` as `-`.
2. S6 names `tools/policy/policy.py#validate` as the call site of `check_role_models`, for every file it
   validates, whether or not the file has a `presets` table. §4 Files touched gains `tools/policy/policy.py` and
   `tools/policy/check_policy.py`, the file §7's New arm already names.
3. S1's parent and dependency reads use a bounded subprocess of the loop kit's `position.py <slug> --json`. They
   read the `interrupts` of kind `dependency`, which carry parent, reach, cause and holds
   (`tools/loop/position.py#derive_interrupts`), and do not import `derive_parent_reach` or
   `derive_dependency_hold`. Name the bound.
4. Any acceptance criterion that observes `offer` on a live read expects `-`. AC rows that exercise an offered row
   plant it in a fixture.
5. Bump the rev to rev-8 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
The following checks pass over spec 54:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "TOOL-dPlacedRequest-112" <that path>` prints S1's condition.
- `grep -n "tools/policy/policy.py" <that path>` prints S6's call site and the §4 row.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
The spec-token checker and hygiene check 12, over spec 54. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief.md@b89e4141c061 class=claimed -->

```
- No code.
- No edit to any other spec.
- No edit to `memory/builds/dPlacedRequest/`. Ask TOOL-dPlacedRequest-112 stands as filed.
- §8's resolved forks are not re-resolved.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md@0191f32ecc23 class=claimed -->

````
# TOOL-dWellOiledMachine-54 — discovery and the pick: one read of a project's claimable ready set, a pure replaceable pick filtered by the node profile, and the preset check refusing a harness with no model

**Status:** INPROGRESS · rev-7 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 51 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0332@aef236e5 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-54-deviation-541.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-54-deviation-541.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-54-deviation-542.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-54-deviation-542.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |

<!-- /gen:spec-records -->

## 1. Goal

No node can find work it does not hold: nothing reads released or expired leases across builds, a
node "with quota takes the build over" with no way to find it, and today's resume tick skips every
lease another node hosts (gap-conc-16; `tools/unattended/resume-tick.sh@275ce136:285`). Nothing matches work to
what a node can run (gap-rt-46). This unit gives a project one read of its claimable ready set, a
pure, replaceable pick that first drops work the node profile cannot run and then orders the rest,
the node tick claiming what it picks, and the preset check refusing a role set to a harness that has
no model for it (P40; the owner's CL-3 and FK-3-2; cloud-and-scale items 8 and 18).

## 2. Scope (IN)

- **S1** — Discovery, `derive_claimable_set(repo)` in the new `tools/runtime/discover.py`, one read
  per call: the repository's own leases through the one lease reader, `unattended.sh --claims`
  (`read_claims`, `tools/unattended/unattended.sh@1644768b:2118`, one bounded fetch), whose rows carry fields 1
  to 5 only, name, fleet tag, `status`, beat-age and verdict (TOOL-dPlacedRequest-1:206-208, `:2204`),
  a lease's `offer` (field 17) read through the verb TOOL-dWellOiledMachine-52 §8 F3 asks
  dPlacedRequest for; and its builds' units with their derived status, the build index's `collect`
  (`tools/memory-tree/gen_build_index.py@1de886d1:1106`) reached through the `gen_build_index.py --units` read
  mode this unit adds (§8 F5), run as a bounded subprocess, since a kit imports no sibling
  kit (PLAY-dOrderedCharter-7 §4). A row is claimable when it is (a) a unit whose spec status is
  `SPECCED` or `INPROGRESS`, with no live, held or offered lease, whose build's every parent is
  `landed` (`tools/loop/position.py#derive_parent_reach`) or one the dependency gate of
  KICK-dKeptSession-7 holds no Build item for: `tools/loop/position.py#derive_dependency_hold`
  answering `holds` false, on its causes `confirmed`, `coordinated` (`deps.early-build =
  anything-coordinated`) and `order only` (`deps.coordination = order-only`); or (b) a lease released as a hand-over, or expired by
  TOOL-dPlacedRequest-17's observer rule, whose build has an (a) row. Never a lease whose `status` is
  `landed`, `aborted` or `withdrawn`, and never a build whose state TOOL-dDeclaredLoop-31 S7 reads
  `parked`. It reads no other project's leases: the remote is this repository's own, through its
  remote ladder. Observed by AC1, AC4.
- **S2** — What a row's work needs, `read_unit_needs(row)` in `discover.py`, each read a bounded
  subprocess of a roles verb found through the inline `resolve_kit_dir`: the roles of every
  `[[workflow]]` row of `tools/roles/workflows.toml` whose `driver` is `workflow` and whose `stage` is
  at or after `build`'s, rows read only through `load_workflows` (`tools/roles/roles_lib.py#load_workflows`,
  TOOL-dBoundRoles-22 S2). As built no `[[workflow]]` row carries a `stage`, which R6 refuses as an
  unknown key; a workflow's build order is the loop definition's, read by
  `tools/roles/roles_lib.py#read_workflow_order` as `{workflow name: order}`, 0 for an any-time one
  (TOOL-dDeclaredLoop-1), and the filter keeps the workflows whose `order` is 0 or at or after the
  `build` workflow's (§8 F6). The roles are read through the read-only roles verb TOOL-dWellOiledMachine-43 §8 F3 asks
  dBoundRoles for, `handoff.py stage-rows <harness>`, with no second ask: the filter reads each
  workflow entry's `driver` and `order`, the loop order that verb's output prints where it named a
  `stage` (TOOL-dWellOiledMachine-43 §8 F6), from that same verb's output, beside its stage roles; for each role, its harnesses from `roles_lib.py act <role>`
  (TOOL-dWellOiledMachine-56 S4), its model on each harness from S6's `roles_lib.py model <role>
  <harness>` over `resolve_role_model` (TOOL-dBoundRoles-21 S5), and its `hardware` field (S5) from
  `roles_lib.py hardware <role>`, printing `cpus=<n>, memory-gb=<n>` or `none`. Observed by AC2.
- **S3** — The pick, `derive_pick(rows, needs, profile, plans, fleet_tag)` in the new
  `tools/runtime/pick.py`: pure, reading nothing and writing nothing, the function the built-in
  `node-pick` adapter at `point.offer-sources` names (TOOL-dWellOiledMachine-55 S2), so another adapter
  row there replaces it. In order:
  1. set a row aside when some role of its work has no harness in the profile's `[[harness]]` names
     (`harness`), no model on the harness kept (`model`, the resolver raising), or needs more
     `cpus` or `memory-gb` than the profile's `[hardware]` (`hardware`);
  2. order by plan priority, then the oldest released, a fresh unit ordered by its build's `opened:`
     date and then its `order`;
  3. keep a recorded stream plan's units in its order: a unit of a `[[stream]]`
     (TOOL-dTotalRecall-25 S2) is eligible only once every lower-`order` unit of that stream is
     closed or leased;
  4. start from a spread start: the fresh units sharing the head's priority rotate by
     `derive_spread_start(fleet_tag, n)`, the first eight hex digits of the SHA-256 of the fleet tag
     modulo `n`;
  5. move a row whose `offer` names this node, or this node and session, to the front: an offer only
     reorders and never restores a row set aside.
  Observed by AC2, AC3, AC5.
- **S4** — The claim at the node tick. `python pick.py next --repo <root>` reads the profile through
  `read_node_profile` (TOOL-dWellOiledMachine-61 S3) at `resolve_node_home`, refusing
  `pick — refused · profile <state>` unless its state is `read`, prints one `pick — set aside · <slug>/<unit>
  · <why>` per row set aside and the ordered rows, and `tools/unattended/resume-tick.sh` runs it once per
  tick after its own leases, claiming the first row through `unattended.sh --lease acquire` for a
  fresh or released row and `--lease take-over` for an expired one, under `RUN_CLAIMS`. The acquisition
  is the witness; a lost compare-and-swap moves to the next row. Observed by AC1, AC3.
- **S5** — A role's hardware, a `[[field]]` row `hardware` in `tools/roles/role-schema.toml`
  (TOOL-dBoundRoles-2 S1): optional, `cpus=<n>, memory-gb=<n>`, each a positive integer; absent
  means no need. Observed by AC2.
- **S6** — The preset check widened. `check_role_models(assignment)` in `tools/policy/presets.py`,
  run beside `check_repo_presets` (KICK-dKeptSession-1 S3) over the effective assignment, refuses a
  role whose `roles.harness.<role>` set names a harness with neither a `roles.model.<role>.<harness>`
  value nor an adapter equivalent: `roles.harness.<role> names <harness>, which has no model for
  <role>; set roles.model.<role>.<harness>`, at the line `derive_key_line` finds. The key is read from
  the assignment being checked, never through `get`, which reads the landed revision
  (TOOL-dBoundRoles-21 S1, `tools/roles/roles_lib.py#read_policy_setting`), so a value the file adds counts before it lands. The equivalent alone is
  asked of `python roles_lib.py model <role> <harness> --equivalent`, which reads no policy; `model`
  without the flag answers `resolve_role_model`. Both are a CLI this unit adds, exit 2 on its
  `RolesError`, found through `resolve_kit_dir` since a kit imports no sibling kit. Observed by AC6.
- **S7** — The page `help/runtime.md` gains discovery and the pick: what is claimable, the three
  filters, the order, the spread start and what an offer may do; `help/policy.md` gains S6's refusal.
  Observed by AC7.

## 3. Non-goals (OUT)

- Writing an offer: TOOL-dWellOiledMachine-41, whose `offer` this pick reads. A head that offers
  across a fleet: the `fleet` expansion's.
- Plan priority itself: Plan's ranking, a later build's. Until it lands, `PLAN_PRIORITY_STAND_IN`
  in `pick.py` answers one tier for every build and the CLI prints
  `pick — plan priority: stand-in`, the hand-over to the build that ranks the plan.
- The node's ledgers and admission: TOOL-dWellOiledMachine-53 and -45. This unit reads no ledger.
- The stream plan's writer, the planner: dIndexedDesign's.
- Taking over a lease: TOOL-dPlacedRequest-1 S5's verbs, called and never re-specced.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-61` — `resolve_node_home` and `read_node_profile`, the profile whose harnesses and hardware the pick filters on
- **consumes-from** `TOOL-dWellOiledMachine-41` — `offer`, the lease record's offer the pick only reorders by
- **consumes-from** `TOOL-dWellOiledMachine-55` — `point.offer-sources`, the point whose built-in `node-pick` row names this unit's pick
- **consumes-from** `TOOL-dWellOiledMachine-56` — `roles_lib.py act`, the harnesses a role's work needs, which the pick reads
- **consumes-from** external — TOOL-dPlacedRequest-1, -17 and -20's lease reader, verbs and classes; KICK-dKeptSession-7's dependency gate; KICK-dKeptSession-1's `check_repo_presets`; TOOL-dBoundRoles-21's `resolve_role_model`; the dPlacedRequest lease-field verb TOOL-dWellOiledMachine-52 §8 F3 asks for and the dBoundRoles stage-row verb TOOL-dWellOiledMachine-43 §8 F3 asks for; TOOL-dTotalRecall-25's stream plan

## 4. Design

### Evidence

- The tick skips a lease another node hosts: `case "$host" in ""|absent|"$me") ;; *) … skip · leased on
  $host` (`tools/unattended/resume-tick.sh@275ce136:285`).
- `--claims` prints one row per claim on the remote (`print_claims`, `tools/unattended/unattended.sh@1644768b:2200`),
  over `read_claims`; TOOL-dPlacedRequest-1 widens `CLAIM_ROWS` to eighteen fields with `kind`, `epoch`
  and `offer`, while `--claims` still prints fields 1 to 5 (its :206-208).
- `roles.harness.<role>` is a set of harness names, never set by a preset
  (`tools/policy/catalogue.toml@e2b2532a:319-324`, v2:1191); `roles.model.<role>.<harness>` derives from the
  adapter's equivalent (`:313-317`), and `HARNESS_MODEL_EQUIVALENT` holds `claude-code` alone
  (TOOL-dBoundRoles-21 §4 "The model").
- The node profile holds `[hardware]` `cpus` and `memory-gb` and `[[harness]]` names
  (TOOL-dWellOiledMachine-61 S2); no role declares a hardware need at this base
  (`git grep -n hardware -- tools/roles` finds none).

### The pick, by example

```
rows (after S1):  fx/TOOL-fx-2 fresh   gy/build released 09:10   gy/TOOL-gy-4 fresh (codex-only role)
profile:          harness claude-code; hardware cpus 8, memory-gb 16
drop:             gy/TOOL-gy-4 · harness
order:            gy/build (released 09:10) · fx/TOOL-fx-2 (fresh, opened 2026-10-20)
offer to me:      fx/TOOL-fx-2 -> front
pick:             fx/TOOL-fx-2, gy/build
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `derive_claimable_set`, `read_unit_needs` | Python functions in `discover.py` | `derive`, `read`, OK |
| `derive_pick`, `derive_spread_start` | Python functions in `pick.py` | `derive`, OK |
| `PLAN_PRIORITY_STAND_IN` | constant in `pick.py` | none |
| `check_role_models` | Python function in `presets.py` | `check`, OK |
| `model` (with `--equivalent`), `hardware` | `roles_lib.py` CLI verbs | none |
| `--units` | `gen_build_index.py` read mode | none |
| `hardware` | role-schema field | none |
| `pick — set aside`, `pick — refused`, `pick — plan priority: stand-in` | output lines | none |

Each function name was asked of `python tools/lexicon/lexicon.py --suggest <name> --as py.function`;
each printed OK.

### Migration

Additive. The `hardware` field is optional, so no role file changes; a policy file whose
`roles.harness.<role>` names a harness without a model is refused at its next validation, naming the
key to set, which is the clause's red case.

### Files touched (estimate)

- `tools/runtime/discover.py`
- `tools/runtime/pick.py`
- `tools/unattended/resume-tick.sh`
- `tools/roles/role-schema.toml`
- `tools/roles/roles_lib.py`
- `tools/policy/presets.py`
- `tools/memory-tree/gen_build_index.py`: the `--units` read mode over `collect` (§8 F5)
- `help/runtime.md`
- `help/policy.md`

### Alternatives rejected

- **The tick claiming every lease it can.** Without an order every node races for the same head and
  the oldest released work starves; the spread start and the age order are the clause's.
- **A model list in the node profile.** The profile's schema is closed (TOOL-dWellOiledMachine-61
  S2), and a role's model on a harness is already one key the resolver reads.
- **The preset check reading the roles kit by import.** A kit imports no sibling kit; the CLI keeps
  the resolver the one answer.

## 5. Production-readiness checklist

- security — discovery reads this repository's remote only; the claim goes through the lease verbs
  and their door; the pick is pure.
- perf / scale — one bounded fetch and one index read per tick; the pick is linear in the rows.
- error / empty / loading states — an absent or invalid profile refuses the pick by name; an empty
  set prints `pick — none`.
- observability — one `pick — set aside` line per row set aside with its reason, and the ordered rows.
- risks — plan priority is a stand-in until its build lands, so builds tie on age alone.
- testing — the fixture cases AC1 to AC6 and the arms in §7.
- migration — §4 Migration.
- user docs — `help/runtime.md` and `help/policy.md` (S7).

## 6. Acceptance criteria

The fixture is a bare remote and two clones, `na` on node `a` and `nb` on node `b`, under `%TEMP%`
with short names, each with a planted node profile under its own `GOV_NODE_HOME`, the runtime,
policy, roles, memory-tree and unattended kits installed, and planted builds `fx` and `gy`.

- **AC1** — When `na` releases `gy`'s build lease as a hand-over and `nb`'s tick runs, `nb` prints
  `gy/build` among its rows from `python pick.py next`, then `lease — gy/build` from its acquisition,
  and `git ls-remote` shows the lease held by `b`.
  Red when: a released lease whose build has ready work is left unclaimed by every node.
- **AC2** — When `fx/TOOL-fx-2` is offered to `b` and its builder role's `roles.harness.<role>` names
  only `codex`, which `nb`'s profile lacks, `python pick.py next` in `nb` prints
  `pick — set aside · fx/TOOL-fx-2 · harness` and never lists the unit; with a role needing
  `cpus=32` it prints `hardware`.
  Red when: a unit offered to a node without its harness is picked.
- **AC3** — When a stream plan records `TOOL-fx-3` at order 1 and `TOOL-fx-4` at order 2 and neither
  is leased, `python pick.py next` lists `TOOL-fx-3` and not `TOOL-fx-4`; once `TOOL-fx-3` is leased it
  lists `TOOL-fx-4`.
  Red when: a stream's units are picked out of its order.
- **AC4** — When `fx`'s planted unit lease carries `status: landed`, `derive_claimable_set` returns no
  row for it, and a build whose state reads `parked` contributes no row.
  Red when: a terminal tombstone is offered as claimable.
- **AC5** — When `derive_pick` runs twice over the same input it returns the same list and touches no
  file, and over three fresh units of one tier the fleet tags `a` and `b` start at the rotations
  `derive_spread_start` computes.
  Red when: the pick reads or writes state, or every node starts at the same unit.
- **AC6** — When `python policy.py check` reads a planted policy file setting
  `roles.harness.gov-builder = ["claude-code", "codex"]` with no `roles.model.gov-builder.codex`, it
  refuses naming `roles.harness.gov-builder`, `codex` and the key to set, at its line; with
  `roles.model.gov-builder.codex = "gpt-5"` it admits the file.
  Red when: a role set to two harnesses with no model for the second is admitted.
- **AC7** — When `grep -n "spread start"` runs over the runtime kit's page `runtime.md`, the section
  names the three filters and what an offer may do.
  Red when: a drop or the offer rule is missing.

## 7. Gates

`policy fixtures` · `policy check` · `memory hygiene` · `spawn-guard self-test` · `unattended-build self-test` · `tier2-review self-test` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/pick.py · covers AC1 AC2 AC3 AC4 AC5 · each plant staged against a pick that sets nothing aside, ignores the stream plan and starts every node at the head · none
New arm: tools/policy/check_policy.py · covers AC6 · the planted two-harness role, staged against a presets check without `check_role_models` · none

## 8. Open questions

- **F1 — What hardware does a role's work need?** (a) A `hardware` row in `role-schema.toml`, optional
  per role, compared with the profile's `[hardware]`; (b) the stage's declared `fan` against the
  profile's `capacity`; (c) no hardware filter. (c) fails the clause's "harness, model or hardware";
  (b) compares an agent count, which admission already weighs, with no hardware at all. Rung 3, the
  most capable option; a role-schema row is "one row" by TOOL-dBoundRoles-2 S1's design and changes no
  governance carrier. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — What does plan priority read before Plan's ranking lands?** (a) A stand-in answering one tier
  for every build, so age orders; (b) a new README front-matter key. (b) authors a fact the plan owns
  and that build would retire. Rung 3, a stand-in naming its hand-over as the brief directs.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Which roles does a unit's work need?** (a) The roles of every workflow row from `build`'s
  stage on, read from `workflows.toml`; (b) the next item's actor alone. (b) claims a unit a node can
  start but whose closing review it cannot run, so the unit stalls mid-build. Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — Where does a spread start apply?** (a) Among fresh units sharing the head's priority; (b)
  over the whole ordered list. (b) breaks the clause's "then the oldest released" for released work.
  Rung 1, the clause's order of its terms. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none

- **F5 — How does `discover.py` read the builds' units and their derived status?** `collect`
  (`tools/memory-tree/gen_build_index.py@1de886d1:1106`) is a memory-tree function, and the index's CLI prints
  no unit rows: its modes are `--check`, `--write`, `--asks`, `--survey`, `--report` and their kin
  (`:8737-8739`). Options: (a) a read mode this unit adds to `gen_build_index.py`, `--units`, printing
  one `<slug> · <unit id> · <status> · <order>` line per unit over `collect`, run as a bounded
  subprocess, as S6 adds `model` to the roles kit; (b) a declared `requires_if` row on
  `tools/runtime/kit.toml` naming `memory-tree`, `discover.py` loading `collect` by file; (c) parse the
  committed `gen:build-units` region of each build README. (c) is a second parser of a render whose
  shape no contract fixes; (b) makes the runtime kit an in-process consumer of an 8,841-line module.
  Recommendation: (a), one verb over the function that already derives the status. RESOLVED (owner,
  2026-10-29): (a) this unit adds `gen_build_index.py --units`, the file joining Files touched.
  widens: none · relaxes: none
- **F6 — How does S2's filter read a workflow's place against `build`'s, now that no workflow row
  carries a `stage`?** This names F3, resolved (agent, 2026-10-26) to "every workflow row from
  `build`'s stage on", and the stage-row verb TOOL-dWellOiledMachine-43 §8 F3 asks for with each
  entry's `stage`: as built R6 refuses a `stage` key in `tools/roles/workflows.toml`, and the order is
  the loop definition's, `tools/roles/roles_lib.py#read_workflow_order`, 0 for an any-time workflow
  (TOOL-dDeclaredLoop-1). Options: (a) the filter keeps the workflows whose loop order is at or after
  the `build` workflow's, any-time ones included, read through the one stage-row verb
  TOOL-dWellOiledMachine-43 §8 F3 asks for, its output carrying the loop's order where it named a
  `stage`, as that fork's re-ground settles; (b) a second roles verb printing `read_workflow_order`,
  asked of dBoundRoles beside the stage-row verb; (c) the loop kit's own reader of its definition, run
  as a bounded subprocess, since the order is the loop kit's. Recommendation (a): one verb and one ask,
  aligned with TOOL-dWellOiledMachine-43 §8 F3, where (b) adds a second ask over the same reader and
  (c) a second consumer of the loop definition beside the roles kit. RESOLVED (agent, 2026-12-04,
  delegated): (a), rung 3, (b) and (c) each need a new verb in another build's kit, a public surface
  no `may:` grant names and a second ask (veto 2), and no loop-kit verb prints
  `read_workflow_order` today (`tools/loop/loop_lib.py` has none); (a) changes one field of the verb
  the owner ratified in TOOL-dWellOiledMachine-43 §8 F3, leaves no second ask, and keeps F3's "from
  `build`'s stage on" as the loop order. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · §2 S1, S2, S6, §3 Edges, §4 Evidence and Inventory, §8 F5, §10 · `--claims`
  read as its five fields with `offer` through TOOL-dWellOiledMachine-52 §8 F3, the units through F5
  (open), the roles through verbs, and the preset check reading the model key from the assignment with
  only the equivalent asked of the roles kit, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 140, 142 and 143. Fork dedupe:
  §2 S2 · §3 Edges: the stage-row cite moves to TOOL-dWellOiledMachine-43 §8 F3, the fork that owns it.
- rev-3 · 2026-10-29 · §8 F5 RESOLVED (owner) to (a), as it recommends: this unit adds `gen_build_index.py --units`. S1, S2, §4 Inventory and Files touched moved: S1 reads the units through the added mode, the file and the mode join Files touched and Inventory, and S2's filter reads each workflow entry's `driver` and `stage` from TOOL-dWellOiledMachine-43 §8 F3's widened `handoff.py stage-rows`. Source: the owner-forks brief `2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer`.
- rev-4 · 2026-12-03 · §2 S1, S2, S6 · §7 Gates · §8 F6 · S1's claimable parent restated over
  `derive_parent_reach` and `derive_dependency_hold`'s non-holding causes; S2 re-cited to
  `#load_workflows` and TOOL-dBoundRoles-22 S2, with the workflow order as built, and fork F6 (the
  filter over the loop's order, naming F3) opened for the owner; S6 re-cited to TOOL-dBoundRoles-21 S1;
  the legs `spawn-guard self-test`, `unattended-build self-test` and `tier2-review self-test` join the
  leg line, tripped by `tools/roles/roles_lib.py` and `tools/memory-tree/gen_build_index.py`, by the
  brief 2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 62, 63, 64.
- rev-5 · 2026-12-04 · S2, §8 F6 · F6 resolved (a), S2's filter reading each entry's `driver` and loop `order` from the one stage-row verb, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/discover.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are the one lease reader `read_claims` and its verb `--claims`
(`tools/unattended/unattended.sh@1644768b:2118,2200`), the build index's `collect`
(`tools/memory-tree/gen_build_index.py@1de886d1:1106`) through §8 F5's read, the roles kit's `load_workflows`
(`tools/roles/roles_lib.py@f5507881:364`) and resolvers, each reached by a verb, the node profile reader (TOOL-dWellOiledMachine-61
S3), the `node-pick` row at `point.offer-sources` (TOOL-dWellOiledMachine-55 S2) and the repository
preset rule `check_repo_presets` (KICK-dKeptSession-1 S3). The probe
`python tools/codebase-map/reuse_lookup.py "find claimable ready units across builds and pick what
this node claims next"` ranked `build`, `units`, `claims` and `build_commit` by name stem; `claims`
is a codebase-map selftest helper and none reads a lease. Scout C's `derive_status` line
(`tools/memory-tree/gen_build_index.py#derive_status`) holds; this unit reads `collect`, which calls it. Scout C names
`policy-key.roles.harness.<role>` for this unit; the brief's owned-node table gives it to
TOOL-dWellOiledMachine-56, so this unit reads that node and carries none.

Recall terms used: `python tools/memory-recall/query.py "how does a node find claimable work across
builds and pick what to claim" --terms "discovery claimable ready set pick released expired lease
tombstone stream plan offer spread start harness model"`
````

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9937991fd2fe class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9937991fd2fe class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-54 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-54.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

Spec 54 only, for unit TOOL-dWellOiledMachine-54. It is the one unit you report in authored, alreadyPresent or refused.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

brief:goal gives the reason for the revision: the builder handed the unit back over two defects in rev-7. Your design comes from brief:items, and your bounds from brief:non-goals: no code, no other spec, no edit under memory/builds/dPlacedRequest/, and no change to §8's resolved forks.

### framing:no-stop

You are done when spec 54 is at rev-8, dated 2026-12-15 and still INPROGRESS, with all five rows of brief:items carried out and a §9 revision line that cites the brief. Every check under brief:acceptance must also pass: the spec-token checker and hygiene check 12 each exit 0, and the two greps print S1's condition, S6's call site and the §4 row.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-54-2-spec-writer.md]
