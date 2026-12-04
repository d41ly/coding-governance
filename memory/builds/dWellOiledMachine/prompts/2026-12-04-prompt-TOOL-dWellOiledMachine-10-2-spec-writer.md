**Serves:** log TOOL-dWellOiledMachine-10
**Caused-by:** TOOL-dWellOiledMachine-10

# gov-spec-writer handoff — TOOL-dWellOiledMachine-10

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-10 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-2-spec-writer.md role-sha=f481a5bda682 task-sha=445f457a5592 -->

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
- unit: TOOL-dWellOiledMachine-1 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-10`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Correct the spec of TOOL-dWellOiledMachine-10, an unbuilt sibling, at memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md, as a spec-audit correction. Its permission baseline must merge into the single --settings mapping that unit 1 renders, so launch_act never emits a second --settings. Follow the steps in brief:items in order, reading unit 1 only where brief:items points. Keep within brief:non-goals and allowance. Report the unit by its id in the return the work order names.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-1-prompt-writer.md task-sha=4ccc28c04224

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
TOOL-dWellOiledMachine-1 rev-8 (§8 F7) observed on `claude` 2.1.332 that two `--settings` flags do not compose: the
binary keeps the later one and drops the earlier one's grant, in either order. Unit 1 therefore renders a launch's grant as
exactly one `--settings` mapping from the work order's `permissions` field. TOOL-dWellOiledMachine-10 S7 and AC7 have
`launch_act` add the permission baseline as a second `--settings <file>`, which would cancel every act's grant. Correct
unit 10's spec, an unbuilt sibling, so its baseline extends unit 1's one mapping.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
Revise `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md`, and no other spec.

1. Read unit 1 rev-8 (`spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md`): S2, §4 "The launch" and §8 F7, for the
   work order's `permissions` field and the one `--settings` mapping `build_headless_argv` renders.
2. Rewrite unit 10 S7 so `tools/runtime/baseline.settings.json` stays the one source of the gated tools' `ask` list,
   and `launch_act` merges that list into the single settings mapping it already renders, never a second `--settings`.
   State the merge rule for a tool both the act's grant allows and the baseline asks, decided by M3 against unit 10 S8
   (the PermissionRequest decision as the gated tools' only allow path).
3. Rewrite AC7 to observe the merged mapping: one `--settings` on the argv, carrying the baseline's `ask` list and the
   act's own grant. Re-check §4 Files touched and the §3 edge with unit 1 for the new shape.
4. Leave every `**Carries:**` line and quoted clause token byte-identical, the status word as it stands, and every owner
   resolution. Nothing parks: a fork resolves by M3 and the README's rungs; a rung 5 or 6 choice cites its ruling
   (ER:240, ER:388, ER:328) and carries `widens:` and `relaxes:`.
5. Bump `rev-<n>` once and add one revision-log line naming this brief,
   `2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief`.
6. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>`, and leave both printing no hit.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades unit 10 READY; the token checker and
hygiene check 12 print no hit; no line of unit 10 has `launch_act` emit a second `--settings`.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12. No merge bar or suite: the bar runs once, at the
close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief.md@b811ad8f70ce class=claimed -->

```
No code. No spec beyond unit 10; unit 1 is being built and is read only. No owner resolution re-opened; no status word
moves; no unit is added or retired.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9dea0b4917c5 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9dea0b4917c5 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-1 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:no-stop

The job is complete when the brief:acceptance observations hold. Before that point, the spec must carry the one rev bump and the one revision-log line that brief:items asks for. It must also record the merge rule's fork, resolved by M3. The token checker and hygiene check 12 named in brief:gates must both print no hit over the revised spec.
[/memory/builds/dWellOiledMachine/prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-10-2-spec-writer.md]
