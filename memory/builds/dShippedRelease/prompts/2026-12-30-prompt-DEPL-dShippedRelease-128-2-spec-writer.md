**Serves:** log DEPL-dShippedRelease-128
**Caused-by:** DEPL-dShippedRelease-128

# gov-spec-writer handoff — DEPL-dShippedRelease-128

<!-- gov:handoff role=gov-spec-writer build=dShippedRelease unit=DEPL-dShippedRelease-128 item=- path=memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-2-spec-writer.md role-sha=c53a4b9367cf task-sha=abc50523f4b5 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the spec of one or more units of a larger build. A builder builds
from it alone, and a reviewer holds the diff to it.

Write one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each holds: follow it.

Where the work order says it is complete, it decides which steps, checks and reading are owed, and
what you return.

How you design:

- One mechanism per spec: a separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into existing code rather than
  beside it. Run the reuse probes M5 names, and record the seam you extend, or "no existing seam
  fits" with the evidence and the recall terms.
- Each criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop sees it RED, then
  GREEN, at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs them. Where absent, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
  Where the work order says it is complete, its dispatcher runs them after you return.
- Where your task names the driver's `--check-specs`, run it before you return and fix every refusal
  for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork --build <slug>` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, already present or refused with its reason, and
every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave out the owner's wider prose and anything outside the units you were handed.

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
[memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dShippedRelease`, unit `DEPL-dShippedRelease-128`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise in place the six existing specs that brief:items lists, each as its own item says, with one rev bump and one revision-log line per spec. Write no new spec, and edit those six files alone.

Framed by: memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-1-prompt-writer.md task-sha=e747353a3a74

### brief:prompt

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The passes of units 121, 22, 126 and 89 and the folds after them left sentences in six specs that the code at this branch's HEAD has since answered. Two of the six are still to build, and one could not be built as written.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
Revise each of the six specs under Items in place, as one rev bump with one revision-log line each, so that each says what the code at this branch's HEAD does. The first and the third are still to build, and each revision must leave its spec buildable; no other design changes here.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
Revise these six specs, and no other: the handoff's one unit id is the batch's name, and the spec of DEPL-dShippedRelease-128 stays as it is.

1. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md`, not built yet: S8, S9, S10 and AC4 add rows to `GRADING_CASES`, a list no code holds. DEPL-dShippedRelease-121 chose a rule over every case instead, by its deviation record 1153: read that record and `--case env-grading` of `tools/govkit/steps/receipt_schema_5.py`. Restate the three items as what is left of findings 9, 44 and 59 once that rule stands. Where nothing is left of one, say it is served, by which unit, and what observes it, and keep its label. AC4 then reads what the case prints at HEAD and the failing plant it owes, and any arm on the `New arm:` lines that names the list follows. Findings 9, 44 and 59 stay answered, each by a sentence a reader can check.
2. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md`: S9, section 4, its Inventory and Files touched, AC11, the arm on the plant `filled-by-kit` and section 8 spell the field `filled-by`. The row holds `kit` and `anchor` since DEPL-dShippedRelease-126, by its deviation record 1269, which this revision folds: name that record's file stem on the log line. And section 4's paragraph on the abstract row says a new `target` value changes nothing in the module; `run_sync` writes the spool whatever `target` reads, so a second value needs code there.
3. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`, not built yet: S12 says the leg `tracker mirror selftest` joins by `leg_factory.py new`. It stands since `e3585c4f3e`, and `offer selftest` and `kit walk selftest` stand too: say which of the item is left.
4. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md`: S3 states the probe of `ci-not-declared` as `must_exist` alone. The row also carries the `must_not_exist` that DEPL-dShippedRelease-89 S2 added.
5. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-88.md`: S1 states the same probe the same way.
6. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-120.md`: S4 says neither sibling spec is edited and quotes the non-goal of DEPL-dShippedRelease-89 that has since been reworded. Say what stands.
7. Read the code each sentence speaks of before you change it, and where it says something else than this brief, follow the code and say so in your return.
8. Leave every status word, every label and number, every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every generated region, and every token a hands-off bullet names that a sibling's spec is checked for, byte-identical: the checker reds a token one side drops. A reference by section or rule number that you remove leaves a stale row in `memory/project/positional-refs.txt`: name it in your return. Set each header's date to 2026-12-30 and bump `rev-<n>` alone. Each log line names what moved and this brief by its file stem.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
- `python tools/check-spec-tokens.py --spec` over the six specs, in one call, prints no hit.
- `--run-checks` over the six exits 0, or each hit it prints stood before your edit and is named.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
No spec outside the batch, no code, no index render, no commit.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief.md@53103b5515ed class=claimed stale=unchecked -->

```
- Write a Python edit to a scratch file and run the file. Never `git stash`.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-128.md@344e07370c59 class=claimed stale=tools/govkit/matrix.py@5af7aabcc75e -->

```
Handed by reference, not copied: read memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-128.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:6d5c9c53a410:39cde3da5344 class=witnessed -->

```
not searched — no reuse scout record of dShippedRelease names DEPL-dShippedRelease-128

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/4350e87b-48b5-4861-b9cb-297ad5440f0a.md; it is neither copied nor pinned here.
```

### card:route

build dShippedRelease · unit DEPL-dShippedRelease-128 · spec memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-128.md

### framing:open

- memory/builds/dShippedRelease/build/2026-12-29-build-DEPL-dShippedRelease-121-deviation-1153.md
- tools/govkit/steps/receipt_schema_5.py#run_env_grading
- memory/builds/dShippedRelease/build/2026-12-30-build-DEPL-dShippedRelease-126-deviation-1269.md
- tools/loop/guard.py#check_expansion_value
- tools/loop/loop.toml
- tools/integrations/tracker_mirror.py#run_sync
- tools/gate-legs.json
- tools/integrations/kit.toml
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-89.md
- tools/govkit/matrix.py#check_outcome_probes
- memory/project/positional-refs.txt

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

- memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-88.md
- memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-120.md

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

input:spec is keyed stale against tools/govkit/matrix.py; it is the batch's name here and stays unedited. Two records end in deviation-1153: item 1 means the one of DEPL-dShippedRelease-121, not of DEPL-dShippedRelease-76. The plant is still named filled-by-kit in tools/loop/guard.py; the field it speaks of is what moved.

### framing:no-stop

All seven working items of brief:items are applied across the six specs, item 8's byte-identical list holds, and both calls under brief:acceptance have been run with their result in your return.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dShippedRelease/prompts/2026-12-30-prompt-DEPL-dShippedRelease-128-2-spec-writer.md]
