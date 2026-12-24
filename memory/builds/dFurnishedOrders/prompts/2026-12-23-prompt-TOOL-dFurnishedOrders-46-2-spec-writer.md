**Serves:** log TOOL-dFurnishedOrders-46
**Caused-by:** TOOL-dFurnishedOrders-46

# gov-spec-writer handoff — TOOL-dFurnishedOrders-46

<!-- gov:handoff role=gov-spec-writer build=dFurnishedOrders unit=TOOL-dFurnishedOrders-46 item=- path=memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-2-spec-writer.md role-sha=8a69406df09f task-sha=5245fcd4b636 -->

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
[memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFurnishedOrders`, unit `TOOL-dFurnishedOrders-46`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Correct the one spec `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md` in place, against the code its parents landed at commit `59a8b7ad9f` and what specs 41 and 42 leave at that commit. Take the rows under `brief:goal` one by one, by the rules under `brief:items`: check each against the code first, then correct every section it touches or return it under `refused` with the line that shows it wrong.

Framed by: memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-1-prompt-writer.md task-sha=f607907bbb2b

### brief:prompt

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 46 against the tree after units 37, 38 and 39 landed in it and specs 41, 42 and 45 were corrected, and found the rows below.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md` against the code its parents landed, fourteen rows:

- `signature` (S3, S10, section 4 "The block" and "The roles runner", AC3, AC10): the landed `run_bounded` takes `stdin` and `text` too and turns both newline forms in its own decode, where S3 and an alternative rejected put that in `run_slot_reader`. The landed `run_slot_reader` already lays `env` over its child's environment, and `derive_attended` reads through it.
- `imports` (S9, S13, AC9, the resolver arm): `run_tree_kill` is a canonical block of its own, `run_tree_kill_py`, and the runner's block calls it. Say which block owes which import, and what the carriers of the kill block alone gain or lose.
- `census` (S13, AC13): its line numbers moved, and `census.py` still holds its own `run_bounded`. `tools/memory-tree/gotchas.py` and `tools/govkit/steps/unattended_dissolve.py` each define a `run_bounded` of their own as well, so AC13's first clause reds on files no item names.
- `miss` (S14, S7, AC14): unit 38 landed the helper as the kit's own spelling. AC14 finds it by a line number.
- `needle` (S16, AC16): unit 38's three arms pass the needle `for-diff HEAD~1`. Unit 42 AC1 counts them by their opening and that text.
- `walk` (S2, S18, AC2, AC18): spec 42 now admits seven named functions outside the runner's block, by spec 39's table and its F5. An observation that no line lies outside that block cannot hold.
- `self-containment` (S5, S19, AC5): by spec 29 F7 and spec 42 S7 the roles kit keeps named sibling imports, and unit 42's arm admits them by function and module. `check_self_containment` over `tools/roles` reds on each. Weigh what is left of S5, and whether the mode of S19, which the owner resolved in F7, still has the caller F7 gave it. F7 stays as the owner answered it.
- `pin` (S7, AC7): the pin and the measure at `59a8b7ad9f` are both in the tree, one apart, and the one arrival is `miss` of unit 38. Units 41, 42 and 45 land before the pass reads it.
- `guard` (S8, AC8): `tools/run-gates/leg_factory.py` is built, and the guard of the `govkit selftest` leg already holds some of the files S8 names. `check_selftest_guard_inputs` of `tools/govkit/selftest.py` grades that guard. Called alone it named four inputs outside it: `tools/lexicon/kit.toml`, `tools/runtime/dispatch.js`, `tools/runtime/harnesses/claude-code.toml` and `tools/unattended/resume-tick.sh`. Derive the rows again, those four included.
- `budget` (S4, AC4): the roles suite's row was re-priced by many units since, and its note says each is a proxy and no reading. S4's reading predates the arms those units added. Say what an honest row is while no suite runs in a pass.
- `stamp` (S1, S6, AC1, AC6): units 30 and 37 each re-stamped in their own commit, which the staged leg of `manifest-check.sh` requires, and unit 42 S3 reads it so. Say what this unit's own watched edits owe.
- `ledgers` (S1, S2, S4, S5, S6, S11, S14, S18): each asks a ledger of units 37, 38, 39 or 42 for an AMENDED answer to a text that was corrected before that unit was built. Read each ledger and keep only the answers a landed criterion still owes.
- `asks` (S15, AC15): both specs S15 names are CLOSED, so neither copies the runner from a stale line range any more.
- `versions` (section 4 Rollout and Files touched, F6, section 10): a pass moves no kit version line, since the lander mints them all at the landing; F6 calls built units unbuilt; the reuse lookup section 10 quotes is retired.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
1. Check each row against the code at commit `59a8b7ad9f` before you edit, with `git show 59a8b7ad9f:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it. Units 41 and 42 are building now and land before this unit's pass: read what they leave from their specs, at the rev that commit holds.
2. State each scope item as what is left to build over that commit and those two specs. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim the same way and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes.
4. The docstring of `tools/lib/run_tree_kill.py` says three files carry its block, and more do. The pass that edits the blocks corrects it: put it with the item that does.
5. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 29, 37, 38, 39 or 42, or one the owner resolved, yields to that fork.
6. One rev bump and one revision-log line. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
7. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
8. This unit is built side by side with TOOL-dFurnishedOrders-45 in a separate worktree. That one writes `tools/govkit/steps/retired_dispatch_args.py`, `tools/govkit/upgrade_steps.py` and `tools/govkit/selftest.py`, so this one names none of them under Files touched.
9. A probe runs over a scratch copy under `C:/Temp/claude/s/790062451389/scratchpad`, never over this worktree: check the directory a command writes in before it runs.
10. Edit the one spec file only, commit nothing and render no index: the main loop does both.
11. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
Every row is corrected or returned under `refused`, every scope item says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
The spec-token check of the acceptance. The bar runs once, at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-landed-block.md@5d789e8bd3e9 class=claimed stale=unchecked -->

```
No code, no new scope item or criterion, and no other spec.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md@c5ff42573fdd class=claimed stale=tools/lib/resolve-python.test.sh@978e35f7e8c3 -->

```
Handed by reference, not copied: read memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:c73e975e0e4d:78ca12d3a7f1 class=witnessed -->

```
not searched — no reuse scout record of dFurnishedOrders names TOOL-dFurnishedOrders-46

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/3590dc8b-dbe1-4ae6-a729-bd2101afed30.md; it is neither copied nor pinned here.
```

### card:route

build dFurnishedOrders · unit TOOL-dFurnishedOrders-46 · spec memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md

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

The fourteen rows of `brief:goal`: `signature`, `imports`, `census`, `miss`, `needle`, `walk`, `self-containment`, `pin`, `guard`, `budget`, `stamp`, `ledgers`, `asks`, `versions`. With them, scope items S1 to S19 and criteria AC1 to AC19 of the spec, each read by items 2 and 3 of `brief:items`.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

This is a correction of a spec that exists, so the unit goes under `authored`, not `alreadyPresent`.
For the `ledgers` row: units 37, 38 and 39 have acceptance ledgers in the build folder; unit 42 has none there yet, since it is still building, so read its landed criteria from its spec.
The byte-identical lines, the `gen:spec-records` region, the hands-off bullets and the files unit 45 owns are fenced by items 7 and 8 of `brief:items`.
F7 stays as the owner answered it, and a new pick yields to the forks item 5 names.
Place the `establishes` rows as item 11 says, outside the JSON.
Open these first, best first:
- memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md
- tools/lib/run_bounded.py
- tools/roles/roles_lib.py#run_slot_reader
- memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-42.md
- memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-39.md
- memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md
- memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-41.md
- tools/lib/run_tree_kill.py
- tools/govkit/selftest.py#check_selftest_guard_inputs
- memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-39-1-acceptance-ledger.md
- memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-38-1-acceptance-ledger.md
- memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-37-1-acceptance-ledger.md

### framing:no-stop

Complete when every row is corrected or refused with its evidence, every scope item says what its pass has left to build, no section still states what a corrected row replaced, the one rev bump and its one log line are in, and the spec-token check under `brief:acceptance` exits 0. Keep on until all of that holds, then return with nothing committed and no index rendered.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-46-2-spec-writer.md]
