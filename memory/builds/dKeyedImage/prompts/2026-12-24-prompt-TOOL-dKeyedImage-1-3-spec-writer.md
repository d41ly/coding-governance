**Serves:** log TOOL-dKeyedImage-1
**Caused-by:** TOOL-dKeyedImage-1

# gov-spec-writer handoff — TOOL-dKeyedImage-1

<!-- gov:handoff role=gov-spec-writer build=dKeyedImage unit=TOOL-dKeyedImage-1 item=- path=memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=b851a2356247 -->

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
[memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dKeyedImage`, unit `TOOL-dKeyedImage-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the Tier-2 spec for TOOL-dKeyedImage-1 in memory/builds/dKeyedImage/spec/. It covers the five rows of `brief:items` toward `brief:goal`. Hold it to `brief:acceptance`, `brief:gates` and `brief:non-goals`, and cite the current code you read in tools/govkit/steps/conf_pins_home_dir.py, tools/govkit/steps/conf_pins_to_ledger.py and tools/govkit/upgrade_steps.py.

Framed by: memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-2-prompt-writer.md task-sha=029724ddab4c

### brief:prompt

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
> Open a gov unit, through `/session-kickoff`, gov-spec-writer and gov-builder (it is a shipped-kit edit, so Tier-2), that fixes HIGH finding H1 from `memory/builds/dMendedShelf/reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md`.
>
> The defect: `tools/govkit/steps/conf_pins_home_dir.py` `cmd_up` ends in `pre.cmd_up(...)` from `tools/govkit/steps/conf_pins_to_ledger.py`. That writes the before-image under the predecessor's id through `derive_step_id`, which yields `<entry>/<pin>-pin-to-ledger` with no `-2` suffix. Consequences: `govkit update --write` stages none of the three `-2` steps' writes (`memory-tree/row-duplicate-pin-to-ledger-2`, `memory-tree/record-unbound-pin-to-ledger-2`, `codebase-map/dossier-decisions-empty-pin-to-ledger-2`), and rollback staging misses them as well.
>
> The skeptics' agreed fix:
> - key the image to the `-2` id;
> - add a `down` verb to `conf_pins_home_dir.py`;
> - repoint the three kit.toml rows' down argv (`tools/memory-tree/kit.toml`, `tools/codebase-map/kit.toml`);
> - add a walk fixture and a rollback fixture that are red against the current step.
>
> Also fold in from the same record:
> - M1: no bar check runs `conf_pins_home_dir.py`.
> - M2: retiring the predecessor rows in `tools/govkit/registry.toml` refuses some rollbacks, and spec TOOL-dMendedShelf-5 is silent on it.
>
> Leave `conf_pins_to_ledger.py` at its frozen blob. Done means:
> - the new arms were observed red at the current tip and pass after the fix;
> - `python tools/govkit/step_gate.py` and `python tools/govkit/upgrade_steps.py frozen` exit 0;
> - the merge bar `bash tools/run-gates/run-gates.sh` is green.
>
> Upgrade-walk is a held slow suite: run it only on the owner's typed `slow suites:`, and otherwise say it is owed.

The prompt arrived from the coordinating session (dMendedShelf's) as this session's task. The base it names is dMendedShelf's branch, `branch/kits-adopter-highs-3f4bb4` at `8674b893e0`, which has not landed on main.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
The three counted pins' `-2` steps write their before-image at their own `-2` id, restore from it with their own down, and are run by an arm in every phase, so `govkit update --write` and `--rollback` stage what the step writes and restores; and the rollback refusal the predecessor's retirement causes is stated and fixtured.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
1. `conf_pins_home_dir.py up` writes the before-image at `<entry>/<pin>-pin-to-ledger-2`, reusing the frozen predecessor's helpers [planned TOOL-dKeyedImage-1]
2. `conf_pins_home_dir.py down` restores from the `-2` image only, and the three `-2` rows' `down` argv name it in `tools/memory-tree/kit.toml` and `tools/codebase-map/kit.toml` [planned TOOL-dKeyedImage-1]
3. An upgrade-walk fixture and a rollback fixture whose conf assigns the pin, red at `8674b893e0`, assert the staged paths, for a fresh adopter and for one whose receipt records the predecessor `applied` (H1) [planned TOOL-dKeyedImage-1]
4. A govkit selftest arm spawns every phase of `conf_pins_home_dir.py`, and its STEP_RUN_EXEMPT row goes (M1) [planned TOOL-dKeyedImage-1]
5. The rollback refusal for a receipt recording a retired predecessor `applied` is stated in the spec and the user-facing help page, and a fixture asserts it (M2) [planned TOOL-dKeyedImage-1]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
- A scratch probe of `conf_pins_home_dir.py up` over a conf assigning `ROW_DUPLICATE_PIN` finds no `-2.before.json` at `8674b893e0` and finds it after the fix; its `down` restores the conf from it.
- The new walk, rollback and selftest arms are observed red against the current program and green after the fix, or, where they sit in a held suite and the owner has typed no `slow suites:`, that run is named owed.
- `python tools/govkit/step_gate.py` and `python tools/govkit/upgrade_steps.py frozen` exit 0.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
The merge bar, `bash tools/run-gates/run-gates.sh`, green; `step-gate` and `step-rows-frozen` among its legs. The held `govkit selftest` and `upgrade-walk` legs run only on the owner's typed `slow suites:`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md@e11555239870 class=claimed -->

```
- No byte of `tools/govkit/steps/conf_pins_to_ledger.py` changes.
- No change to the walk's machinery in `tools/govkit/upgrade_steps.py`: the refusal in `derive_reverse_steps` stays.
- No edit to dMendedShelf's records or specs; its B1, M3 and L1 stay that build's.
- No new gate leg.
```

### task:reuse

<!-- gov:fact key=cmd:a813ff06c417:744b41bb2f36 class=witnessed -->

```
not searched — no reuse scout record of dKeyedImage names TOOL-dKeyedImage-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/d849f83e-d177-4dd7-8504-ea04db3c4322.md; it is neither copied nor pinned here.
```

### card:route

build dKeyedImage · unit TOOL-dKeyedImage-1 · spec -

### framing:population

The one unit TOOL-dKeyedImage-1.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

(1) The -2 up keys its before-image to the -2 row id. It does this by running the frozen predecessor's cmd_up while the module's derive_step_id answers '<entry>/<pin>-pin-to-ledger-2' for that one call, then restoring derive_step_id afterwards, so no predecessor byte moves. If the spec judges it narrower, it may instead name the route that writes the image through the predecessor's helpers. (2) The new down restores only from the -2 image and does nothing when that image is absent. It never falls back to the predecessor's image. The reason: a rollback to a commit between the two landings leaves the predecessor's work in place, as that commit's tree expects. (3) The witness argv stays the predecessor's. (4) step-rows-frozen grades against the push base, origin/main, where neither the -2 rows nor conf_pins_home_dir.py exist yet. So editing them in this unit is admitted only while dMendedShelf is unlanded. The spec states that this unit lands with or before dMendedShelf, and that otherwise the fix ships as -3 successors. (5) govkit selftest and upgrade-walk are held suites. The spec names their red-first runs as owed to the owner's typed `slow suites:`. It names a direct program probe over a scratch adopter clone as the red-first observation that is available without that opt-in. The driver already observed red at 8674b893e0: conf_pins_home_dir.py up, run over a clone of this tree with ROW_DUPLICATE_PIN="3" appended, wrote .governance/steps/memory-tree/row-duplicate-pin-to-ledger.before.json and no -2 image. (6) For M2, the refusal stays in derive_reverse_steps. The spec states the refusal with its remedy, and help/upgrade-steps.md says it.

### framing:no-stop

Stop when the spec for TOOL-dKeyedImage-1 holds every section its format requires and carries each of the six added decisions. Every criterion must name a gate-free observation and its command. Every new arm must sit on a `New arm:` line. Your four gates must pass with every finding fixed.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dKeyedImage/prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md]
