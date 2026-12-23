**Serves:** log TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

# gov-spec-writer handoff — TOOL-aLeashedReaper-1

<!-- gov:handoff role=gov-spec-writer build=aLeashedReaper unit=TOOL-aLeashedReaper-1 item=- path=memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-2-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=a58231cc9b6a -->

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
[memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aLeashedReaper`, unit `TOOL-aLeashedReaper-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Fill the two scaffolded specs, memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-1.md and memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-2.md, from the one brief that covers both, and return them together. Both are scaffolds of unfilled markers, so neither counts as already present.

Framed by: memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-1-prompt-writer.md task-sha=e79c2c1afc0f

### brief:prompt

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
> Start all fixes that can run in parallel, dont wait
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
A run ends a wedged process of its own, logs it, and goes on; a pass-leg run that starts nothing says so and stops. The
quick check of a unit reports the fork count the merge bar reports.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
1. A run may end a process itself only when the process has no parent, runs this repository's own script, is past its declared limit and was started by that same run. Every kill is logged. Another run's process is left alone, and so is one whose starter cannot be proved.
2. A pass-leg run in which no leg starts within two minutes fails and names what it waits on.
3. The quick check and the bar count the same fork sites of one file, whether or not the library it sources was touched.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
- A planted wedged process of the run is ended and logged, and neither hangs nor reds a bar.
- A planted wedged process of another run survives, and so does one whose starter cannot be proved.
- A pass-leg run that starts no leg exits non-zero with a named reason, and its record holds that verdict.
- The quick check and the bar report the same count for `tools/unattended/unattended.sh` with its library touched and untouched.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
The legs guarded by the files each unit touches, through `tools/run-gates/pass-legs.sh`, then the full bar once at the end.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md@c1276b7b3524 class=claimed -->

```
- Ending a process of another run, a process with a live parent, or anything found by a sweep of the machine.
- Changing what the tether or the process monitor's existing verbs end.
- Any change to the fork ledger's rows, and any other edit under `tools/unattended/` than the protocol sentence that lets a run end a process.
- Any landing.
```

### task:reuse

<!-- gov:fact key=cmd:4b5a4bf3a8f2:b575199ce6e7 class=witnessed -->

```
not searched — no reuse scout record of aLeashedReaper names TOOL-aLeashedReaper-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/ac63bfe7-2c81-417a-9ee0-011903453035.md; it is neither copied nor pinned here.
```

### card:route

build aLeashedReaper · unit TOOL-aLeashedReaper-1 · spec -

### framing:open

- memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md
- memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests.md
- memory/TEMPLATE-SPEC.md
- tools/run-gates/run-gates.sh#runleg
- tools/run-gates/run-gates.sh#remove_group_residue
- tools/process-monitor/tether.py#WindowsPin
- tools/process-monitor/reap.py#add_health_event
- tools/run-gates/pass-legs.sh
- tools/run-gates/pass_legs.py#PASS_LEG_CAP_SECONDS
- tools/run-gates/pass_shell.py#run_scan
- tools/unattended/STOPS.template.md
- tools/unattended/SKILL.template.md

### framing:population

- TOOL-aLeashedReaper-1
- TOOL-aLeashedReaper-2

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

The driver's details are in C:/Temp/claude/s/479035074671/scratchpad/q1.md, outside the repository: read that file whole before designing. It holds the design the driver chose, seven numbered points for unit 1 and one paragraph for unit 2. What it adds, in short:

Both specs: Tier-2, base 2199c446, streams tooling, dated 2026-12-23. Unit 1 is order 1 and closes TOOL-aCountedHours-13; unit 2 is order 2 and closes TOOL-aCountedHours-40. The owner declined a spec audit, so each spec is built as written: probe every claim about current code by reading it. Write no code, commit nothing, prefer the smallest diff, reuse what exists. Never end, signal or sweep any process while probing.

Unit 1, settling the open points by reading the code and saying so:
1. The unbounded `ps` sites of run-gates.sh read /proc through bash builtins, `ps` only as the fallback.
2. runleg writes one start record per leg start, complete before it is visible; check how run directories are pruned.
3. remove_group_residue ends a survivor by its Windows pid and logs a health event.
4. One new process-monitor verb, called once at bar start, bounded, ends a process only when all four conditions (a) to (d) of the details hold. Anything unproved is left alone and named. It calls neither census.py nor `ps`.
5. pass-legs.sh gets a 120-second start limit and a watcher that ends only the runner and its own descendants.
6. The one exception sentence goes in tools/unattended/STOPS.template.md and tools/unattended/SKILL.template.md, with the command that re-renders the live copies; nothing else under tools/unattended/ changes.
7. The four documentation files, and the arms added to the existing held suites and named as owed. The criteria are observed by the scratch-repository probe the details describe, on processes it planted itself.
The ruling's conditions bind exactly, nothing wider.

Unit 2: run_scan scans the bar's population with each row's own argv and keeps the findings naming a touched file. The narrowed try, its retry and any branch left unreachable are deleted, and the texts describing them follow. Check the three things the details name: the cost against the pass budget, a finding whose line opens with another path, and a ledger red that names no file.

### framing:no-stop

Complete when both specs hold every section the format requires with no fill marker left, unit 1 answers each of its seven points and unit 2 its three checks, your own checks are clean on both, and one return names both units.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-2-spec-writer.md]
