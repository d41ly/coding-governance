**Serves:** log TOOL-aSkippedRung-1
**Caused-by:** TOOL-aSkippedRung-1

# gov-spec-writer handoff — TOOL-aSkippedRung-1

<!-- gov:handoff role=gov-spec-writer build=aSkippedRung unit=TOOL-aSkippedRung-1 item=- path=memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-2-spec-writer.md role-sha=61e3da998111 task-sha=14f9815b209d -->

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
[memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aSkippedRung`, unit `TOOL-aSkippedRung-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:limitations`, `input:spec`, `input:code`.

### framing:job

Write the spec of unit TOOL-aSkippedRung-1 alone, in memory/builds/aSkippedRung/spec/. The unit gives an upgrade step row an optional needs-kit key, so the walk and the rollback owe the row only where the receipt claims that kit.

Framed by: memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-1-prompt-writer.md task-sha=e08aaf9defbc

### brief:prompt

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
> Done means: a scratch repository with the default install completes `govkit update --write` with no attended step left and
> exit 0, `check-wiring.sh --check` prints no false UNWIRED line there, and a regression test covers both. Use a scratch
> clone for testing; do not modify `C:/projects/sdr`. Do not push without asking.

— the task message of the session that started this one, 2026-12-26
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
Take the smallest change that ends each defect at its cause. Both were prototyped on 2026-12-26 over a scratch clone of
ac1974b5 and a scratch default install, and both held there.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
1. **TOOL-aSkippedRung-1** — a landed step declares the kit it needs, and the walk owes it only where the receipt claims
   that kit. Files: `tools/govkit/upgrade_steps.py`, `tools/runtime/kit.toml`, `tools/govkit/selftest.py`,
   `help/upgrade-steps.md`, `help/runtime.md` where it describes the two steps.
2. **TOOL-aSkippedRung-2** — the wiring check reads a rule a source composes into its rule line. Files:
   `tools/check-wiring.sh`, `tools/check-wiring.test.sh`. It shares no file with unit 1.

**Unit 1, what was found**

- The cause: `derive_pending_steps` returns every row of every kit, whatever kits the target holds. U1 and U2, the two rows
  `runtime/unattended-hooks-to-packs` and `runtime/resume-tick-to-runtime`, are the only rows whose witness REFUSES where
  its subject kit is absent; every other row's witness holds there.
- Retiring the rows to a successor, the registry's way, is closed. The landed and frozen `[[retired]]` row
  `unattended/hook-files` names `runtime/unattended-hooks-to-packs` as its successor, and `read_retired` refuses a successor
  that is not live. Observed: `registry.toml [[retired]] row 11 key successor: ... is not live`.
- Editing `steps/unattended_dissolve.py` is closed too: three landed rows name it, so its bytes are frozen.
- The design: an OPTIONAL row key `needs-kit`, a registry entry id, beside `needs-target` and like it outside
  `FROZEN_FIELDS`, since it says where a step is owed and not what it does. `read_steps` refuses a value that is not the id
  of a registry entry at that revision. `StepRow` takes it as a last field with a default, since callers build rows by
  position. One predicate says whether a row is owed: no key, or a `"mode": "source"` receipt (gov's own tree, whose
  `kits` list lags and whose `check_gov_first` wants every row listed), or the receipt's `kits` holds the id.
- `derive_pending_steps` drops a row not owed. It is not recorded: an adopter that installs the kit later has the row
  pending, and its witness then holds over the fresh layout.
- `derive_reverse_steps` drops a row not owed too, unless the receipt records it `applied`. An adopter already stopped
  here holds a `failed` record, `attended: the step needs the target's code`, for a step no up ever ran, and a rollback
  would stop at it for ever.
- `needs-kit = "unattended"` goes on the two rows of `tools/runtime/kit.toml`, nothing else in them moving.

**Unit 2, what was found**

- The cause: `check_packs` counts a rule as spelled only as a literal `rule — <rule>` or as a `renderRefusal(` key.
  `act-binding.js` writes `"rule — " + d.rule` and `inflight.py` writes `"rule — %s"` over `HOLD_RULE`, so their rules read
  as spelled nowhere. Gov wires neither pack, so gov never sees it.
- Spelling the lines out in the sources instead would red gov: the check reads both ways, and gov wires no pack that
  declares them.
- The design: in a source that composes its rule line, `rule — ` followed by a closing quote and `+`, by `%s`, or by a `{`
  or `${` placeholder, a declared rule counts as spelled where the source holds it as a whole quoted string. The other
  direction does not move. A source with no composed line gains nothing, so a rule no source holds stays UNWIRED.
- The header comment's WHAT THIS DOES NOT CHECK gains the cost: an undeclared rule a composing source holds is not seen,
  and a quoted string that merely equals a declared rule's name counts as its spelling there.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
- Unit 1: over a receipt without `unattended`, both rows are absent from the pending steps and the walk ends `stopped at
  none`; with `unattended` claimed, and over a source-mode receipt, both are pending. `upgrade_steps.py frozen` reads 0
  problems. A `failed` record of a row not owed does not stop a rollback. The arm is a plant of `fixture walk`, which runs
  in seconds, and it is RED where the predicate is taken out.
- Unit 1 also gates the class over gov's REAL rows and not a fixture alone: a landed `needs-target` row whose program
  resolves another kit's directory, and which declares no `needs-kit`, is what let this ship. State what that arm cannot see.
- Unit 2: the arm composes a rule line from a variable in the fixture's stub, and reads ok; a declared rule absent from
  that stub still reads UNWIRED. A second arm grades the real `act-binding` and `inflight-admit` fragments and sources, the
  ones that failed. Both are RED on the check as it is at ac1974b5.
- Both: the main loop runs the scratch default install end to end. The builder does not.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
`step-rows-frozen`, govkit selfcheck and `check-wiring`; the held suites `govkit selftest` and `check-wiring.test.sh` run
only on the owner's typed opt-in, so each new arm is observed RED and GREEN by a direct run of the arm.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md@819ce303b2f6 class=claimed -->

```
- No new upgrade step, no edit of a frozen program or row field, and no change to how an attended step stops the walk.
- No general inference of which kit a step concerns: the row declares it.
- The rollback of an attended step the receipt records `applied` is left as it is.
- No change to which packs gov wires, and none to the fifteen rules or the sources that hold them.
```

### task:reuse

<!-- gov:fact key=cmd:4ecfc319cd76:9d3a9c0c7def class=witnessed -->

```
not searched — no reuse scout record of aSkippedRung names TOOL-aSkippedRung-1
```

### card:route

build aSkippedRung · unit TOOL-aSkippedRung-1 · spec -

### framing:open

- memory/TEMPLATE-SPEC.md
- tools/govkit/upgrade_steps.py#read_steps
- tools/govkit/upgrade_steps.py#StepRow
- tools/govkit/upgrade_steps.py#derive_pending_steps
- tools/govkit/upgrade_steps.py#derive_reverse_steps
- tools/govkit/upgrade_steps.py#run_walk_fixture
- tools/runtime/kit.toml
- tools/govkit/selftest.py#check_step_walk
- tools/govkit/govkit.py
- tools/govkit/steps/spawn_guard_pack.py#check_rule_home
- help/upgrade-steps.md
- help/runtime.md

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

The needs-target = true rows, five in all: runtime/unattended-hooks-to-packs, runtime/resume-tick-to-runtime and runtime/node-salt-to-secret-ref in tools/runtime/kit.toml; agent-cap/spawn-guard-to-roles-pack-2 in tools/hooks/kit.toml; roles/reviewers-to-gov-reviewer in tools/roles/kit.toml. The first two take needs-kit.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

From the driver: Tier 2, base 444ea8d9, order 1, streams tooling. The design under 'Unit 1, what was found' in brief:items is settled: specify it, do not reopen it. TOOL-aSkippedRung-2 is order 1 too and shares no file. Work only inside C:/projects/coding-governance/.claude/worktrees/aSkippedRung. Keep the spec short.
Read in the code while framing, for you to check:
1. The class arm over gov's real rows, as brief:acceptance words it, may also hit two rows the brief gives no needs-kit: spawn_guard_pack.py resolves the roles and policy kits, and reviewer_merge.py resolves the policy kit. In spawn_guard_pack.py an absent kit reads as None.
2. The read-only source-mode branch of govkit.py calls derive_pending_steps with `prior or {}`. With no receipt yet, that dict holds neither mode nor kits, so the predicate as written would drop both rows from the listing.

### framing:no-stop

The one spec holds every section its format requires, covers each unit 1 line of brief:items and brief:acceptance, and passes your four gates; then return.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aSkippedRung/prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-2-spec-writer.md]
