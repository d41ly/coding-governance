**Serves:** log TOOL-dIndexedDesign-20
**Caused-by:** TOOL-dIndexedDesign-20

# gov-spec-writer handoff — TOOL-dIndexedDesign-20

<!-- gov:handoff role=gov-spec-writer build=dIndexedDesign unit=TOOL-dIndexedDesign-20 item=- path=memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-2-spec-writer.md role-sha=61e3da998111 task-sha=66d26e4f44ee -->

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
[memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dIndexedDesign`, unit `TOOL-dIndexedDesign-20`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fold the deviation records 610 to 619 into the closed spec of TOOL-dIndexedDesign-20, memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md, as brief:goal and brief:items state.

Framed by: memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-1-prompt-writer.md task-sha=845511be2028

### brief:prompt

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The folds are owed by the build method after each unit's pass.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
FOLD: bring the specs these records name under `memory/builds/dIndexedDesign/spec/` level with what was built, each record naming its own unit:

- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-610.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-611.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-612.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-613.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-614.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-615.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-616.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-617.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-618.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-619.md`
```

### brief:items

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commit; `git log --grep "Pass: TOOL-dIndexedDesign-<n>"` names it and `git show <commit>:<path>` reads its files, since later units change the same ones. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. One rev bump and one revision-log line per spec for its whole fold, naming the records folded. The status word, and every criterion's label and number, stay as they are.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the spec of unit 20 only, commit nothing and render no index: the main loop does both.
5. State no bare figure: leave a count or a size out, or pin it on its line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
Every listed record is folded or returned under `refused`, and no section of a spec still states what a folded record replaced.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
None in the pass. The bar runs once, at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
No code, no other spec, no record edited, and no change to a criterion no listed record names.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md@ba9d22a2635c class=claimed -->

```
Items 4 and 5.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md@e48604efe79e class=claimed -->

```
Handed by reference, not copied: read memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:ef8cfbe8b471:f2e2014c9c16 class=witnessed -->

```
not searched — no reuse scout record of dIndexedDesign names TOOL-dIndexedDesign-20

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/1367d4d0-23c5-4fb4-b995-0cd944adc5bf.md; it is neither copied nor pinned here.
```

### card:route

build dIndexedDesign · unit TOOL-dIndexedDesign-20 · spec memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md

### framing:open

- memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md
- tools/memory-tree/design_lib.py#read_feature_designs
- tools/memory-tree/design_lib.py#read_kind_records_at
- tools/memory-tree/design_lib.py#parse_feature_design
- tools/memory-tree/design_lib.py#run_reentry_verb
- tools/memory-tree/design_lib.py#write_reentry_record
- tools/memory-tree/design_lib.py#read_input_kinds
- tools/memory-tree/tree_lib.py#read_policy_value
- tools/memory-tree/gen_build_index.py#check_inventory
- tools/loop/loop.toml
- tools/lexicon/lexicon.py
- memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-20-1-acceptance-ledger.md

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

The ten records brief:goal lists, by number and the section each departs from:
- 610: S1
- 611: S1
- 612: S2 and S5
- 613: S5
- 614: S4 and the diff record example in section 4
- 615: S6
- 616: AC4
- 617: S8
- 618: the Inventory table in section 4
- 619: S10, S13 and Files touched in section 4

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The pass is two commits, both carrying the unit's Pass line: 3335d080c2 holds the code, and b565090490 on top of it holds the two agent files and .governance/policy.json. Up to 5f1368335e no later commit changes tools/, so the working tree reads as the pass left it.
The spec stands at rev-6, the revision every record departs from.
Text a record replaces also stands at these places: the KIT_LOOP_VERSION move in S13 and in the tools/loop/loop_lib.py row of Files touched; the policy mirror's standing still in the S9 row of Files touched; the census marker sentence at the end of S4.

### framing:no-stop

The job is complete when each of the ten records is folded or returned under refused with the line that shows the disagreement, and no section of the spec still states what a folded record replaced.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-2-spec-writer.md]
