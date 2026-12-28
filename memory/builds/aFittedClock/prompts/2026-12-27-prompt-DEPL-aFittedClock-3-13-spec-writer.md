**Serves:** log DEPL-aFittedClock-3
**Caused-by:** DEPL-aFittedClock-3

# gov-spec-writer handoff — DEPL-aFittedClock-3

<!-- gov:handoff role=gov-spec-writer build=aFittedClock unit=DEPL-aFittedClock-3 item=- path=memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-13-spec-writer.md role-sha=61e3da998111 task-sha=4a73ae7d2e1d -->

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
[memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-13-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aFittedClock`, unit `DEPL-aFittedClock-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:limitations`, `input:spec`, `input:code`.

### framing:job

Fold the six deviation records into the two built specs, TOOL-aFittedClock-1 and DEPL-aFittedClock-3, as brief:items lists them. TOOL-aFittedClock-1 goes from rev-1 to rev-2 and DEPL-aFittedClock-3 from rev-2 to rev-3. Each section a record's `Departs from` names is rewritten to its `After`, and one section 9 line per spec names each of its records by file stem.

Framed by: memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-12-prompt-writer.md task-sha=863311e00b64

### brief:prompt

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
> the spec writer folds it · the fold rewrites a section

— `build_records.py fold` over the six records, 2026-12-27
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
FOLD: bring the specs to what was built at e4c2a55daa, one rev bump each, each record named by its file stem in section 9.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
1. **TOOL-aFittedClock-1** — deviations 1 and 2: §4's files touched, and S2 with §4's join, where a wired fragment is one whose
   pack row holds no `fragment` key or one equal to the receipt row's path. The limit of a later `apply` is stated.
2. **DEPL-aFittedClock-3** — deviations 1 to 4: §4's files touched, §7's arm, S2 with §4's reader and guards as built, and AC1,
   which names the files that come off and the one kind that does not, a file an adopter program wrote in an earlier run. The
   limit of a staged edit to a seed is stated.
3. **PLAY-aFittedClock-2** — no deviation record. Its pass also committed `memory/LIVE.md`, one line, which the pre-commit hook
   renders. Leave the spec as it is.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
- Each section a record's `Departs from` names says what the record's `After` says, and no criterion's label or number moves.
- The four spec-writer gates exit 0 over both specs. Where a file now listed trips the guard of a leg, §7 names that leg.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
The spec writer's four.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md@a9d27010581f class=claimed stale=unchecked -->

```
- No status moves, no code, no new criterion.
```

### task:reuse

<!-- gov:fact key=cmd:a098ee7869b9:27b394f85646 class=witnessed -->

```
not searched — no reuse scout record of aFittedClock names DEPL-aFittedClock-3
```

### card:route

build aFittedClock · unit DEPL-aFittedClock-3 · spec -

### framing:open

- memory/builds/aFittedClock/spec/2026-12-27-spec-DEPL-aFittedClock-3.md
- memory/builds/aFittedClock/spec/2026-12-27-spec-TOOL-aFittedClock-1.md
- memory/builds/aFittedClock/build/2026-12-27-build-DEPL-aFittedClock-3-deviation-1.md
- memory/builds/aFittedClock/build/2026-12-27-build-DEPL-aFittedClock-3-deviation-2.md
- memory/builds/aFittedClock/build/2026-12-27-build-DEPL-aFittedClock-3-deviation-3.md
- memory/builds/aFittedClock/build/2026-12-27-build-DEPL-aFittedClock-3-deviation-4.md
- memory/builds/aFittedClock/build/2026-12-27-build-TOOL-aFittedClock-1-deviation-1.md
- memory/builds/aFittedClock/build/2026-12-27-build-TOOL-aFittedClock-1-deviation-2.md
- tools/govkit/govkit.py#read_head_diff
- tools/govkit/govkit.py#run_fragment_merges
- tools/govkit/selftest.py#check_renormalize_guard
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

Two specs. TOOL-aFittedClock-1 takes its deviations 1 and 2; DEPL-aFittedClock-3 takes its deviations 1, 2, 3 and 4. PLAY-aFittedClock-2 has no record and its spec stays as it is.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The driver's details limit the work to C:/projects/coding-governance/.claude/worktrees/aFittedClock.
Both specs' section 4 still shows the design before the fix: in DEPL-aFittedClock-3 the reader snippet and the `_pre_dirty` binding take the target alone, while the code's first read also passes the receipt; in TOOL-aFittedClock-1 step 3 of the join tests the pack name alone.
In tools/gate-legs.json the legs whose guard covers memory/map/generated/symbols.json are `recall floor` and `recall floor arms`; section 7 of each spec names only the second.

### framing:no-stop

Complete when both specs carry every record's `After`, the one rev bump and the section 9 line, and the four spec-writer gates exit 0 over both. One spec folded is not the end.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aFittedClock/prompts/2026-12-27-prompt-DEPL-aFittedClock-3-13-spec-writer.md]
