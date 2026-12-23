**Serves:** log TOOL-dFurnishedOrders-29
**Caused-by:** TOOL-dFurnishedOrders-29

# gov-spec-writer handoff — TOOL-dFurnishedOrders-29

<!-- gov:handoff role=gov-spec-writer build=dFurnishedOrders unit=TOOL-dFurnishedOrders-29 item=- path=memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-2-spec-writer.md role-sha=8a69406df09f task-sha=ed9cfafe14ac -->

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
[memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFurnishedOrders`, unit `TOOL-dFurnishedOrders-29`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Correct two existing specs in place, 2026-10-26-spec-TOOL-dFurnishedOrders-29.md and 2026-10-26-spec-TOOL-dFurnishedOrders-30.md under memory/builds/dFurnishedOrders/spec/, so each states what its pass still has to build over the code its parents landed. The nine rows are in brief:goal and the rules in brief:items. Check each row at commit 02ecf7d9f0 before editing it.

Framed by: memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-1-prompt-writer.md task-sha=efa3eba6bf55

### brief:prompt

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 29 and 30 against the tree after their parent units landed in it, and found the rows below.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
Correct the specs of the two units that close the audit's minor findings, `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md` and `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-30.md`, against the code their parents landed, nine rows:

- `item-states` (29 S1 to S32, 30 S1 to S10): each scope item states the built tree's end state, and the parents were unbuilt when it was written. For each item, say whether the landed code already holds it, holds part of it or holds none, and state the part left to build. An item already held keeps its label and says the pass owes its observation alone, as 29 S30 does.
- `reader` (29 S10, S24, F1, Inventory, AC8, AC17): `tools/roles/roles_lib.py#run_slot_reader` and `tools/roles/handoff.py#read_item_seed` landed with unit 11 and are not minted here. The reader takes `refusal`, `program` and `stdin` too, and each caller passes a bound of its own. The house-index, map, problems and bundle reads run past the default S24 gives, so that default would expire them. Some slot subprocesses still run outside the reader, under `CHECKER_BOUND_S` or `ITEM_MATRIX_BOUND_S`: name each, and say which S24 moves.
- `symbol-anchor` (29 S21, AC11): the refusal worded `dTotalRecall's code record has not landed` is false, since `code_record.py` is in the tree and unit 17 reads it.
- `signature` (29 S29, AC20): the landed `derive_attended` takes `session`, `build` and `since`. Unit 28 gives its turn half an `except` and a bound of its own before unit 29 builds.
- `retired-keys` (30 S1, S2, AC1): `tools/workflows/unattended-unit.js` already refuses both retired keys before any spawn, naming their steps, and its machinery for the second key is gone.
- `cold-carriers` (30 S3, section 4 "S3's carriers", AC2): the harness's prompts now live in its table of texts, unit 5 landed part of the withholding, and none of the five cited lines is where the table says. Find every text and every composed line that still tells a cold run to read the author's commit messages, or says the lenses had them.
- `skill-room` (30 S5, AC4, F3): unit 16 already paid for its line by its own trim, and the row of `tools/template-size-limits.txt` for the rendered Skill was raised since. The ceiling AC4 states is not the row's.
- `card-cell` (30 S6 to S8, AC5, AC6): the card's own words for the absent renderer are in `CARD_MAP_ABSENT` of `skills/session-kickoff/manifest-check.sh`, and `check_card_map` lifts the cell there. State S6 to S8 over that function as landed.
- `versions` (29 and 30, section 4 Rollout): a pass moves no kit version line, since the lander mints them all at the landing.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
1. Check each row against the code at commit `02ecf7d9f0` before you edit, with `git show 02ecf7d9f0:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. For `item-states`, read the landed code each item names, one item at a time, and write what is left in that item. Where an acceptance criterion observes a state that already holds, keep the criterion and say in it that it holds at that commit.
3. For `reader`, extend `run_slot_reader` and mint no second reader. State the bound of each read that moves under it, and leave the landed bounds as they are.
4. For `symbol-anchor`, decide by the build method's M3 rung order whether a symbol anchor resolves through unit 17's reader or stays refused, and reword the refusal to a true cause where it stays.
5. For `skill-room`, state what is left of S5 when the render already fits its row. Read the ceiling from the row and quote no number for it.
6. Read every other claim of the two specs against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the `New arm:` lines and section 10. Cite by symbol, not by line.
7. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in that spec's section 8.
8. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes.
9. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay.
10. Edit the two spec files only, commit nothing and render no index: the main loop does both. Keep spec 29 under the size ceiling the spec-token check warns at.
11. Units TOOL-dFurnishedOrders-27 and TOOL-dFurnishedOrders-28 build in this same tree, so their uncommitted files are not the landed state: read the code at the commit of item 1, and their specs for what they add.
12. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
Every row is corrected in each spec it names or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
The spec-token check of the acceptance. The bar runs once, at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md@7652b96f18e1 class=claimed -->

```
No code, no new scope item or criterion, and no spec but the two.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md@1f00b6cb5de2 class=claimed stale=help/roles.md@8a36893e684e -->

```
Handed by reference, not copied: read memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:18b0af5147df:2d97c8b6361c class=witnessed -->

```
not searched — no reuse scout record of dFurnishedOrders names TOOL-dFurnishedOrders-29

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/3590dc8b-dbe1-4ae6-a729-bd2101afed30.md; it is neither copied nor pinned here.
```

### card:route

build dFurnishedOrders · unit TOOL-dFurnishedOrders-29 · spec memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md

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

Spec 29: scope items S1 to S32, and rows item-states, reader, symbol-anchor, signature, versions. Spec 30: scope items S1 to S10, and rows item-states, retired-keys, cold-carriers, skill-room, card-cell, versions.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

Both specs already exist and are to be corrected, though the work order lists input:spec as not supplied and its route shows no spec.
The unit of this handoff is TOOL-dFurnishedOrders-29; the brief also hands you the spec of TOOL-dFurnishedOrders-30, so account for both unit ids in the return.
Read landed code with git show at 02ecf7d9f0, never from the working tree, which units 27 and 28 also write.
A row the code contradicts goes under refused with the line that shows it, its text left alone.
Item 12 of brief:items places the establishes rows after the JSON, not in it.
Open these first, best first:
- memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md
- memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-30.md
- tools/roles/roles_lib.py#run_slot_reader
- tools/roles/handoff.py#read_item_seed
- tools/roles/roles_lib.py#derive_attended
- tools/playbook/code_record.py
- tools/workflows/tier2-review.template.js#renderIntent
- tools/workflows/unattended-unit.js#RETIRED_KEY
- skills/session-kickoff/manifest-check.sh#check_card_map
- tools/template-size-limits.txt
- memory/guides/BUILD-METHOD.md
- memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-28.md

### framing:no-stop

Complete when brief:acceptance holds for both specs: every row corrected in each spec it names or returned under refused, every scope item of both saying what is left to build, no section still stating what a corrected row replaced, and the spec-token check exiting 0 for each. One spec done, or the named rows done without the item-by-item pass and the read of every other claim, is not complete.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dFurnishedOrders/prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-2-spec-writer.md]
