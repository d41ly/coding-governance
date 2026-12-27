**Serves:** log DEPL-dShippedRelease-77
**Caused-by:** DEPL-dShippedRelease-77

# gov-spec-writer handoff — DEPL-dShippedRelease-77

<!-- gov:handoff role=gov-spec-writer build=dShippedRelease unit=DEPL-dShippedRelease-77 item=- path=memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-2-spec-writer.md role-sha=61e3da998111 task-sha=259581248970 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each must hold: follow it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs all four over your specs. Where this repository lacks it, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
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

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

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
[memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dShippedRelease`, unit `DEPL-dShippedRelease-77`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise seven existing specs in place, as brief:items states: the leg line under each one's Gates heading gains `compose-systemd engine fixtures`, with one rev bump and one revision-log line each. This is a leg-line correction, not a design pass.

Framed by: memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-1-prompt-writer.md task-sha=fa1386e46ae5

### brief:prompt

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-6` landed the gate leg `compose-systemd engine fixtures` on the run's branch at `ff600bc211`, whose guard names files seven unbuilt specs write, and `--dispatch` refuses each such unit until its spec's leg line holds it.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
The spec your handoff names is one of this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add `compose-systemd engine fixtures` to the leg line under each spec's Gates heading, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-28. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 7 specs (DERIVED from the checker over the eighty-seven unbuilt specs at `738ecd3097`):

- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-19.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-105.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-106.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-125.md`
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
No spec outside the batch, no code, no index render, no commit.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md@30c86e37068f class=claimed stale=unchecked -->

```
- Write a Python edit to a scratch file and run the file. Never `git stash`.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md@b7ab2fd74832 class=claimed stale=help/reference/policy.md@ada34fca7fa2 -->

```
Handed by reference, not copied: read memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:172dec459e61:bccb39297d4c class=witnessed -->

```
not searched — no reuse scout record of dShippedRelease names DEPL-dShippedRelease-77

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/4350e87b-48b5-4861-b9cb-297ad5440f0a.md; it is neither copied nor pinned here.
```

### card:route

build dShippedRelease · unit DEPL-dShippedRelease-77 · spec memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md

### framing:open

- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-19.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-105.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-106.md
- memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-125.md
- tools/gate-legs.json

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### framing:population

The seven specs of brief:items, by unit: DEPL-dShippedRelease-19, DEPL-dShippedRelease-22, DEPL-dShippedRelease-77, DEPL-dShippedRelease-78, DEPL-dShippedRelease-105, DEPL-dShippedRelease-106, DEPL-dShippedRelease-125.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The driver's details bound the edit to those seven specs alone. Before any edit, one --spec call over the batch printed seven hits, one [guards] hit per spec, each for this leg, plus size warnings on the specs of units 78, 106 and 125 that are not hits. The spec of unit 77 is handed stale: help/reference/policy.md has moved since its base, and its Reuse audit says no engine code has landed, which DEPL-dShippedRelease-6 has since changed. The brief admits no design change, so that text stays as it is.

### framing:no-stop

The job is complete when all seven specs carry the leg, the rev bump and the log line, both calls of brief:acceptance have been run over the whole batch with the results it asks for, and the return accounts for every one of the seven units by id. The spec of unit 77 alone is not the job.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-2-spec-writer.md]
