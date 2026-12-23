**Serves:** log TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# gov-spec-writer handoff — TOOL-aUntrackedPacket-1

<!-- gov:handoff role=gov-spec-writer build=aUntrackedPacket unit=TOOL-aUntrackedPacket-1 item=- path=memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-4-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=cb778090e1b3 -->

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
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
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
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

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
[memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aUntrackedPacket`, unit `TOOL-aUntrackedPacket-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the spec of TOOL-aUntrackedPacket-1 by filling the scaffold at memory/builds/aUntrackedPacket/spec/2026-12-23-spec-TOOL-aUntrackedPacket-1.md, which still holds its fill slots. The design to specify is the one picked under `The design picked` in memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-research-repin-check.md: read that record first, and check its claims against the code before you cite them.

Framed by: memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-3-prompt-writer.md task-sha=0b88a8a987de

### brief:prompt

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
> Stop committing the chain packet. It is still generated.
> Keep the departures report and the re-pin. They should still run but should NEVER wait on owner or require me to manually type in a command.
> Start all fixes that can run in parallel, dont wait
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
The chain packet is generated where it is read and no commit holds it. An agent completes the departures report and a
re-pin inside a live chain run with no owner turn, and a re-pin that changes content is caught and recorded.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
1. The chain packet is still generated and is no longer committed, and nothing that reads it breaks.
2. The departures report and the re-pin still run, and neither waits for the owner or a command the owner types.
3. The typed `yes` is replaced by a check a machine can make, so what the refusal protected stays protected.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
- In a scratch clone holding a live chain run, an agent shell completes the departures report and a byte-identical re-pin.
- In the same clone a re-pin that changes content is not silently accepted: it is caught, and its record says what changed.
- No chain packet is tracked, and one written by the instrument cannot be staged by an ordinary `git add`.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
`memory hygiene` · `spec tokens (a spec's own names resolve)` · the legs guarded by the files the unit touches, then the full bar once at the end.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md@b6ccb43461f6 class=claimed -->

```
- The speed of the packet or of the departures report, which is already fixed on main.
- Any change to what the packet's fields hold, but for its lines that name the re-pin as the owner's; or to what the departures report lists.
- Any real re-pin in this repository's live chain, and any landing.
```

### task:reuse

<!-- gov:fact key=cmd:edca03d807b1:1536d0eacf4d class=witnessed -->

```
not searched — no reuse scout record of aUntrackedPacket names TOOL-aUntrackedPacket-1
```

### card:route

build aUntrackedPacket · unit TOOL-aUntrackedPacket-1 · spec -

### framing:open

- memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-brief.md
- memory/TEMPLATE-SPEC.md
- memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py#cmd_repin
- memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py#render_packet
- memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py#check_packet
- tools/chain-packet.py#INSTRUMENT_BLOBS
- tools/check-spec-tokens.py#scan_live_packets
- tools/chain-packet.test.sh
- tools/govkit/registry.toml
- memory/project/chain.toml

### framing:added

The research record is the driver's detail for this item: its `The design picked`, `The readers that move with it`, `Rejected` and `The one step this leaves` are what the work order does not carry. It and the scaffold are on disk and untracked, so `git ls-files` and `git grep` miss them.
The brief's Limitations are not in the work order either: lines in tools/check-spec-tokens.py and tools/unattended/unattended.sh stay small and are reported, and other builds' folders are not edited but for the removal of their tracked packets and the packet and opening instruments in dClosedLoop's folder. The research places a new pins file in that same folder, which those exceptions do not name.
The build README's rules declare no spec audit, and put every live-run observation in a scratch clone.

### framing:no-stop

The job is complete when no fill slot is left in the spec, every brief item and acceptance line is answered by a criterion, your four gates are clean on it, and the unit is returned in `authored` or `refused` with its reason.
[/memory/builds/aUntrackedPacket/prompts/2026-12-23-prompt-TOOL-aUntrackedPacket-1-4-spec-writer.md]
