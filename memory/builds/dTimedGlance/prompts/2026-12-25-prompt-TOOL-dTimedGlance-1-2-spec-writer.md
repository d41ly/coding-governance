**Serves:** log TOOL-dTimedGlance-1
**Caused-by:** TOOL-dTimedGlance-1

# gov-spec-writer handoff — TOOL-dTimedGlance-1

<!-- gov:handoff role=gov-spec-writer build=dTimedGlance unit=TOOL-dTimedGlance-1 item=- path=memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-2-spec-writer.md role-sha=61e3da998111 task-sha=dac69231266d -->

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
[memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dTimedGlance`, unit `TOOL-dTimedGlance-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fold deviation record 4 into the spec of TOOL-dTimedGlance-1, as brief:goal and brief:items say, in one rev bump to rev-3. The sources of the new text are the record's After and the runner and evidence suite at c4df6069.

Framed by: memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md task-sha=04f4a8d25cd9

### brief:prompt

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
> Start on its branch

— the owner, 2026-12-24, starting the build whose brief is `memory/builds/dTimedGlance/prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
FOLD: fold the deviation record of TOOL-dTimedGlance-1 that main's merge made into its spec as one rev bump with a revision-log line naming it: `memory/builds/dTimedGlance/build/2026-12-25-build-TOOL-dTimedGlance-1-deviation-4.md`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
1. Rewrite S3, S4, S5 and S6 of the Scope to the record's After. The code to read is `tools/run-gates/run-gates.sh` at c4df6069: `read_ps_table`, `print_process_rows`, `read_process_rows`, `scan_group`, `remove_descendants`, `check_residue_gone`.
2. Bring every other line of the spec that S6's removal or `read_process_rows` made untrue to the same state: S8 and S9, the design section's code and arms, and the criteria's texts. The evidence suite's block at c4df6069 is the text the design section holds; it has 21 cases since TOOL-dTimedGlance-3 and the merge, and the floor is 447 there. No criterion changes its label or number, and one whose observation the merge removed says so.
3. Take one rev bump to rev-3, dated 2026-12-25, keeping the status word CLOSED, with a revision-log line citing this fold record and the deviation record by their file stems.
4. Every line stating a figure with a unit carries PINNED or DERIVED on that same line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
The spec reads at rev-3, names no function the runner at c4df6069 lacks except where it says the function is gone, and its revision log names the record.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
The merge bar, at the owner's landing; the legs run-gates evidence and run-gates canary. Held suites run only on the owner's typed `slow suites:` opt-in.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
Any code; any other spec; the review's findings, which TOOL-dTimedGlance-3 carries.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md@3b0374ea125d class=claimed stale=unchecked -->

```
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). dSteadyBar has landed, and main at 1416e63c is merged into this branch; no record of that build is touched. Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents. Run no named suite whole: probe an arm with the suite's own setup. Delete only a scratch folder the pass itself made, by its full name and never by a wildcard over the shared temp folder.

- The unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in the unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
- The kit's version line is minted at the landing, not on this branch.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-1.md@c592aea3a652 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:ba0d12eb4326:2b0083259830 class=witnessed -->

```
not searched — no reuse scout record of dTimedGlance names TOOL-dTimedGlance-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/fd3aa413-1249-4828-9aa9-a640ae3b569f.md; it is neither copied nor pinned here.
```

### card:route

build dTimedGlance · unit TOOL-dTimedGlance-1 · spec memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-1.md

### framing:open

- memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-1.md
- memory/builds/dTimedGlance/build/2026-12-25-build-TOOL-dTimedGlance-1-deviation-4.md
- tools/run-gates/run-gates.sh#read_process_rows
- tools/run-gates/run-gates.sh#remove_descendants
- tools/run-gates/run-gates.sh#scan_group
- tools/run-gates/run-gates.sh#remove_group_residue
- tools/run-gates/run-gates.sh#check_residue_gone
- tools/run-gates/run-gates.evidence.test.sh#run_tg_case
- tools/run-gates/run-gates.evidence.test.sh#read_tg_want
- tools/run-gates/run-gates.test.sh
- tools/run-gates/README.md
- memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-3.md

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

Places in the spec found to differ from c4df6069, a starting list and not a proof of completeness:
- Scope S3 to S6, S8 and S9
- Design, The one read: the bullet on the second ps form, and the bullet naming the start-up read
- Design, The callers: the code of remove_descendants, scan_group, remove_group_residue (it now sets RESIDUE_LEFT and RESIDUE_ENDED) and check_residue_gone, the resolve_procmon_scope block and the prose around each
- Design, What a breach can cost: the row for the start of a bar
- Design, The arms, and the table probe: the block, its stub notes and the probe driver, since the suite now uses ps-lastfail in place of ps-failrows there and has no start case
- Design, What was observed: its runs are of the earlier block and runner
- Design, Inventory, and the checklist's observability line: resolve_procmon_scope and its process-monitor line
- AC1 to AC4: stub and case names, and the steady:start fixture of AC2
- AC7 and AC9: grep -c read_ps_table over run-gates.test.sh prints 4 in this tree, where the spec says 3; and the floor
- Gates: the New arm line and the paragraph under it
- Reuse audit: the stub names

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

- Edit that one spec and nothing else, and commit nothing.
- Before returning, run python tools/playbook/writing_practice.py check pinned-facts and python tools/playbook/positional.py check; neither may name a line of the spec.

### framing:no-stop

Complete when the spec meets brief:acceptance, every brief item is done, and both checks name no line of it.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-2-spec-writer.md]
