**Serves:** log TOOL-aNarrowedTick-1
**Caused-by:** TOOL-aNarrowedTick-1

# gov-spec-writer handoff — TOOL-aNarrowedTick-1

<!-- gov:handoff role=gov-spec-writer build=aNarrowedTick unit=TOOL-aNarrowedTick-1 item=- path=memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-2-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=8d1952e3c75b -->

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
[memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aNarrowedTick`, unit `TOOL-aNarrowedTick-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the spec of TOOL-aNarrowedTick-1 under memory/builds/aNarrowedTick/spec/: `run.py <slug>` starts the named build's supervisor and touches no other build. It closes TOOL-aCountedHours-28, order 1, streams tooling, base 2199c446a025. Grade the tier by the kickoff manifest's tier rule; no spec audit is declared.

Framed by: memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-1-prompt-writer.md task-sha=271dc5ade2b3

### brief:prompt

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
> Start all fixes that can run in parallel, dont wait

The session that relayed those words split the review's open asks into nine groups and handed this one two asks:

> Build two fixes in the runtime kit, one after the other, as one attended build with a slug of its own.
> 1. TOOL-aCountedHours-28 (safety, do it first): starting one build must not walk or drive the others.
> 2. TOOL-aCountedHours-22: tell the owner when a run's last event is a login or usage-limit error, from outside that session.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
`run.py <slug>` starts the driver of the named build and touches no other build. A run whose last event is a login or
usage-limit error reaches the owner within one node tick, from outside the stopped session.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
1. `run.py` serves the named build alone (`TOOL-aCountedHours-28`).
2. The node tick reports a run stopped by a login or usage-limit error (`TOOL-aCountedHours-22`).
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
1. On a scratch node with a second live build, `run.py` starts only the named build's supervisor and answers in under a
   minute, and the ordinary node tick still starts both.
2. A planted authentication error and a planted limit error each raise one owner item in one tick, a second tick raises no
   second one, and a healthy run and a finished run raise none.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
The pass legs after each unit, and the full bar once at the end. The held self-test suites are named as owed.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md@594c52d779b2 class=claimed -->

```
Starting, stopping, resuming or messaging any real build. Signing in for the owner. Registering the node tick or a
notification channel on this machine. Any change to how the tick resumes a stalled run.
```

### task:reuse

<!-- gov:fact key=cmd:f2450ab9d33c:0ece488671bc class=witnessed -->

```
not searched — no reuse scout record of aNarrowedTick names TOOL-aNarrowedTick-1
```

### card:route

build aNarrowedTick · unit TOOL-aNarrowedTick-1 · spec -

### framing:open

- tools/runtime/run.py#run_tick
- tools/runtime/run.py#run_build
- tools/runtime/resume-tick.sh#run_supervisors
- tools/runtime/run.py#run_plant_start
- tools/runtime/supervise.py
- memory/TEMPLATE-SPEC.md
- memory/guides/SESSION-KICKOFF.md
- memory/builds/aCountedHours/BACKLOG.md
- memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md
- tools/unattended/resume-tick.sh
- help/runtime.md
- tools/runtime/README.md

### framing:added

The driver read both files whole and chose this design; keep it unless the code refutes it.
- resume-tick.sh takes `--build <slug>`: it runs `run_supervisors` alone, for that slug's row alone, and exits. Without it nothing changes. An absent, empty or non-slug value is refused with exit 2, never read as every build.
- `run_supervisors` skips every row whose name is not the slug before it reads anything of that row. Where no live or held build lease of this node's tag matched, it prints one line beginning `supervisor — <slug> ·` that says nothing was started and why: run.py prints only lines beginning so, and would otherwise say `supervisor` over a build nobody drives.
- run.py's `run_tick` takes the slug and passes `--build`. Its line filter, its docstring and THE VERB paragraph say what now runs. Grep the callers of run_tick; `Fixture.run_tick` in supervise.py is the fixture's ordinary tick and must stay one.
- `--dry-run --build <slug>` composes: it names the row and starts nothing.
- The forwarder tools/unattended/resume-tick.sh, which run.py's run_tick resolves, is to change only if it does not pass its arguments on. Its last line runs the kit's tick with "$@".
- help/runtime.md and the kit's README say what `run <slug>` starts and what the scheduled tick serves; the script's header usage line gains the argument.

Arms, in run.py's fixture beside its other plants, over the scratch install, never a real repository. Name for each the staged break that turns it red.
- With two live build leases of this node, `run.py <one>` starts one supervisor, the named build's, leaves no pid file, starts file or claim for the other, and its output names no other build.
- The ordinary `fx.run_tick()` over the same two leases still starts both.
- No lease for the slug prints the not-started line; an empty `--build` exits 2.

The suite tools/runtime/resume-tick.test.sh is held and not run; name it as owed if the change touches what it covers.

The under-a-minute bound is observed in the scratch install, and separately by the driver on this node with `--dry-run --build`. On this node `--claims` alone took 16 s on 2026-12-23, PINNED.

Non-goals beyond the brief's: making the whole tick faster, changing which leases it serves, changing TICK_BOUND for the scheduled tick, the hosted path, and the login report, which is unit 2.

The brief's Limitations and Reuse sections are not in the work order; its Limitations bound where edits may land.

### framing:no-stop

The job is complete when the one spec holds every section its format requires, its four gates are clean, and you have returned.
[/memory/builds/aNarrowedTick/prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-2-spec-writer.md]
