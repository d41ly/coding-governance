**Serves:** log TOOL-dWellOiledMachine-976
**Caused-by:** TOOL-dWellOiledMachine-976

# gov-spec-writer handoff — TOOL-dWellOiledMachine-976

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-976 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-3-spec-writer.md role-sha=f481a5bda682 task-sha=281f003ea783 -->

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
- unit: TOOL-dWellOiledMachine-74 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-74.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-976`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the micro-spec TOOL-dWellOiledMachine-976 under the allowance, from item 1 of brief:items: unit 74's handed-back test arm and the label-print strip in the fake-agent runners of the two suites, ordered 32. Shape it as item 1's files, scope, acceptance, gates and revision-log and reuse-audit lines state, with item 2's edge. The patch that the first item calls "below" is the `### The patch` section of memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md, the record that brief:items' fact key names. Apply it as it stands. Then run the two checks brief:acceptance names over the spec and fix every finding.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-2-prompt-writer.md task-sha=fb043cdc2ea2

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
Unit 74's builder committed the input print at `9d2e17da8` (run wf_f1f3a320-add) and handed back part of its AC2 as a
patch: the `New arm:` case in `tools/workflows/tier2-review.test.sh` and the label-print strip in the fake-agent
runners of that suite and `tools/workflows/unattended-build.test.sh`. Check 49 refuses that write as a fix pass on
unit 74, since a red check's own files change only through a new unit. This build adopts it as
TOOL-dWellOiledMachine-976 (by `doc.build-method#m10-if-the-run-is-unattended`; its `--rescope add` row is in
`RUN.md`). Without it the existing DM8 AC5 kept-return case reds, because it keys by the bare label.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
1. Write spec TOOL-dWellOiledMachine-976, ordered 32, a micro-spec: the change is mechanical and its design is unit
   74's, CLOSED at rev-5.
   - Files touched: `tools/workflows/tier2-review.test.sh` and `tools/workflows/unattended-build.test.sh`, nothing else.
   - Scope: the patch below, applied as it stands: both runners strip a trailing ` #<8 hex>` before they key a stage;
     the DM8 AC5 kept-return case keys by the spawned label and its print; the new DM74 AC2 case shows a return under
     another print, or the bare label, spawns exactly once; the expected count rises from 2 to 3.
   - Acceptance: each criterion carries a command a pass runs without a suite, such as a `grep` over each runner for
     the strip, `git apply --check` of the patch at the spec's base, or the node probe of the extracted case that
     unit 74's builder ran.
   - Gates: a `New arm:` line for the DM74 AC2 case in `tier2-review.test.sh`, observed RED at the close against unit
     8's label-only read and GREEN against HEAD. The legs §7 names are those the two suites' files trip, from
     `tools/gate-legs.json` and the spec-token checker.
   - Record in §9 and §10 that the design is TOOL-dWellOiledMachine-74's and that this unit carries its handed-back part.
2. Edges: `consumes-from` TOOL-dWellOiledMachine-74, which is CLOSED; spec 74 is frozen and gains no reciprocal edge.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
Spec TOOL-dWellOiledMachine-976 exists, READY to build, with every criterion carrying its command and §7 naming every
leg its files trip. `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh
--only 12 --spec <path>` each exit 0 on it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-handback-brief.md@cbee8c664b22 class=claimed -->

```
- No code.
- No edit to spec 74, which is CLOSED.
- No other test file and no harness change.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@fde8de7e956f class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@fde8de7e956f class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-74 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-74.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

The single unit TOOL-dWellOiledMachine-976.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

Done when spec TOOL-dWellOiledMachine-976 sits READY under the allowance, with every section its format requires, every criterion carrying its command and §7 naming every leg its files trip, and `check-spec-tokens.py --spec` and `check-memory-hygiene.sh --only 12 --spec` each exit 0 on it. Then return the shape the return line names.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-976-3-spec-writer.md]
