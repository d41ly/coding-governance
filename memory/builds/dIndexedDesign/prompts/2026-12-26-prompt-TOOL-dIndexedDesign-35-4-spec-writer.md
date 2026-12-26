**Serves:** log TOOL-dIndexedDesign-35
**Caused-by:** TOOL-dIndexedDesign-35

# gov-spec-writer handoff — TOOL-dIndexedDesign-35

<!-- gov:handoff role=gov-spec-writer build=dIndexedDesign unit=TOOL-dIndexedDesign-35 item=- path=memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-4-spec-writer.md role-sha=61e3da998111 task-sha=3ca82789a467 -->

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
[memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dIndexedDesign`, unit `TOOL-dIndexedDesign-35`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise three existing specs in place, those of TOOL-dIndexedDesign-35, TOOL-dIndexedDesign-44 and TOOL-dIndexedDesign-50, by the six items of brief:items: correct each sentence that unit 16's pass commit made false, so that each unit closes with nothing left to build.

Framed by: memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-3-prompt-writer.md task-sha=b444557668e8

### brief:prompt

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
Correct the specs of `TOOL-dIndexedDesign-35`, `TOOL-dIndexedDesign-44` and `TOOL-dIndexedDesign-50` where unit 16's pass commit `13ad8a5c35c36780cc867fca52c2a55fa329303b` made a sentence false, so each unit closes with nothing left to build.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
1. `TOOL-dIndexedDesign-35` AC2 and AC3: the coverage agent's label is `find:coverage`, as `TOOL-dIndexedDesign-44` S2 requires, so "five `find:` agents and one coverage agent" and "no `find:` agent" are false as spelled. Say five spec-lens agents and one coverage agent, and no spec-lens agent.
2. `TOOL-dIndexedDesign-35` §4 Rollout: "This unit's own `--dispatch` meets unit 16's coverage refusal" is stale. The unit takes no dispatch: nothing is left to build, and it closes in a records commit. The owner set `design.coverage` to `warn` on main at `a030d58b0d`.
3. `TOOL-dIndexedDesign-44`: its arm in `tools/workflows/tier2-review.test.sh`, `runCoverageArms`, landed in unit 16's commit too. The Edges bullet to unit 50, "so this unit's own pass builds only its arm and observes its criteria", and Files touched, which lists the template, the render and the suite as this unit's work, are false. The unit builds nothing and its criteria are observed.
4. `TOOL-dIndexedDesign-50` §1 and S2: "Unit 44's own pass ... builds only its §7 arm" is false for the same reason. AC2 reads `git diff <p>^ <p>` over unit 44's pass commit, and AC3 a worktree at unit 35's pass commit, and neither unit has one now. Point each at the records commit that closes that unit, which must leave the template and the render unchanged.
5. One rev bump and one revision-log line per spec, naming this brief. The status words, and every criterion's label and number, stay as they are.
6. Read any other sentence of the three specs that says one of them has a pass that builds, and correct it the same way.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
No sentence of the three specs names a build, a dispatch or a pass commit of units 35, 44 or 50 that does not exist, and each criterion can be observed as worded.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
None in the pass.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
No code, no other spec, no scope item added or dropped, no criterion weakened.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.md@79ac66170c22 class=claimed stale=unchecked -->

```
Edit those three specs only, commit nothing, render no index, and leave the `gen:spec-records` regions and the binding lines byte-identical. State no bare figure.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-35.md@c465a7cb4184 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-35.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:0c92ac144f7b:13736a247b0d class=witnessed -->

```
not searched — no reuse scout record of dIndexedDesign names TOOL-dIndexedDesign-35

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/1367d4d0-23c5-4fb4-b995-0cd944adc5bf.md; it is neither copied nor pinned here.
```

### card:route

build dIndexedDesign · unit TOOL-dIndexedDesign-35 · spec memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-35.md

### framing:open

- memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-35.md
- memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-44.md
- memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-50.md
- tools/workflows/tier2-review.test.sh
- tools/workflows/tier2-review.template.js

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

The three specs, each with the places a search found that speak of its own or a sibling's pass, build or dispatch; item 6 still asks for a reading of the whole of each.
- TOOL-dIndexedDesign-35: §1 last sentence, S5, the Edges bullets to units 39 and 50, §4 Rollout and Files touched, AC2, AC3, the §7 arm line
- TOOL-dIndexedDesign-44: §2 opening paragraph, the Edges bullets to units 50 and 53, §4 Rollout and Files touched, the §7 arm line
- TOOL-dIndexedDesign-50: the title, §1, S2, the Edges bullet from unit 35, §4 Migration, Rollout and Alternatives rejected, the §5 risks and testing lines, AC1, AC2, AC3

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The work order hands one spec under input:spec; the brief covers all three, so all three are yours. The places listed under the population are candidates to read, not findings that each is false. In tier2-review.test.sh the landed arm is the function runCoverageArms; in the template the finder slot is keyed by COVERAGE_KEY. Read at HEAD: commit 13ad8a5c35 touches the template, its render, tier2-review.test.sh, instructions.toml and harness-prompt.template.md, and nothing under tools/workflows has changed since. The closing records commits of units 35 and 44 are not made yet, so item 4 names them by what they are, with no sha.

### framing:no-stop

The job is complete when all six items are applied across the three specs, each spec has its one rev bump and one revision-log line naming the brief, brief:acceptance holds for all three, brief:limitations is kept, and your return names all three units.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-4-spec-writer.md]
