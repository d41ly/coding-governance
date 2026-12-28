**Serves:** log TOOL-aHonedEdge-14
**Caused-by:** TOOL-aHonedEdge-14

# gov-spec-writer handoff — TOOL-aHonedEdge-14

<!-- gov:handoff role=gov-spec-writer build=aHonedEdge unit=TOOL-aHonedEdge-14 item=- path=memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-2-spec-writer.md role-sha=61e3da998111 task-sha=7342a3bf738c -->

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
[memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aHonedEdge`, unit `TOOL-aHonedEdge-14`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fold three deviation records into the spec of TOOL-aHonedEdge-14, as `brief:goal` and `brief:items` say. Rewrite the three places of section 4 to what each record's `After` states, move the status header to rev-2 with its date, and add one section 9 line that names the three records by file stem.

Framed by: memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-1-prompt-writer.md task-sha=8f418dc9970d

### brief:prompt

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
> open the build, run it unattended.

— the owner, 2026-12-27, on the whole build. The spec states what was built, so the unit's three departures are folded into it.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
FOLD: the spec states what was built, in one rev bump and one revision-log line that names these three records, each read whole first:
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-26.md`,
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-27.md` and
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-28.md`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
1. Section 4, "A drop that prints nothing dangerous": the printed command names the staged files alone, a rename as both its names
2. Section 4, "What the pages say": the list also names one of Python's own names in place of another, and the local name, parameter or argument a number is given to
3. Section 4, "Constants by construction", item 5: the key of several imports holds their depth and then their line, and one source gives one key
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
Each of the three `After` lines is what the spec says, and every other sentence is byte for byte as it was.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
Memory hygiene, the spec tokens and writing practice over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
Any code, any other spec, any new scope, and the spec's status, which the main loop sets.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md@17b347e93741 class=claimed stale=unchecked -->

```
The status header moves to the next rev with its date; the base stays as it is.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-14.md@063b3d96d221 class=claimed -->

```
Handed by reference, not copied: read memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-14.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:e31959e9d18e:21596f87cef6 class=witnessed -->

```
not searched — no reuse scout record of aHonedEdge names TOOL-aHonedEdge-14

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/a061112a-d378-4b0c-862f-f634d7fd3fd3.md; it is neither copied nor pinned here.
```

### card:route

build aHonedEdge · unit TOOL-aHonedEdge-14 · spec memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-14.md

### framing:open

- memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-14.md
- memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-26.md
- memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-27.md
- memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-28.md
- memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md
- tools/improve/improve.py#run_drop
- tools/improve/prove.py#scan_constant

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 9 named class(es) + 5 universal

- [ ] guard-above-a-fold-makes-its-fallback-dead (universal)
      a guard added above a fold settles the predicate the fold's own fallback re-tests, leaving a dead arm that reads as coverage
      memory/gotchas/guard-above-a-fold-makes-its-fallback-dead.md

- [ ] heredoc-escape-reaches-the-regex (universal)
      source written through a shell heredoc into a non-raw string turns an escape into a control byte, and the symptom never looks like a quoting problem
      memory/gotchas/heredoc-escape-reaches-the-regex.md

- [ ] inline-fence-swallows-the-rest-of-the-file (universal)
      a triple-backtick written inline in prose opens a fence the reader never closes, so every section after it silently disappears from the checker's view
      memory/gotchas/inline-fence-swallows-the-rest-of-the-file.md

- [ ] staged-break-substitutes-a-synthetic-value (universal)
      an arm that proves a mechanism by replacing the shipped value with a simpler one proves the mechanism for the simpler value
      memory/gotchas/staged-break-substitutes-a-synthetic-value.md

- [ ] two-answers-to-one-question (universal)
      a fact stated in two places drifts, and the copies need not disagree loudly to be wrong
      memory/gotchas/two-answers-to-one-question.md

- [ ] values-compared-without-their-place (named)
      a change detector compares values as a set or a count, so an exchange, a reorder or a rebinding reads as no change
      memory/gotchas/values-compared-without-their-place.md

- [ ] composed-name-escapes-a-name-search (named)
      a search for a whole word decides that code is unused, while the caller builds the name at run time
      memory/gotchas/composed-name-escapes-a-name-search.md

- [ ] vacuous-any-over-an-empty-input (named)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] printed-remedy-discards-unchecked-work (named)
      a refusal prints a destructive command as the way out without checking that what it discards is only what the message names
      memory/gotchas/printed-remedy-discards-unchecked-work.md

- [ ] swallowed-delegate-reads-as-clean (named)
      a gate that discards its delegate's exit status reads a delegate that never ran as a clean population
      memory/gotchas/swallowed-delegate-reads-as-clean.md

- [ ] filter-term-no-fixture-reaches (named)
      a selector term added to a row filter has no arm feeding the filter a row that the term alone excludes, so the term can be dropped with every arm green
      memory/gotchas/filter-term-no-fixture-reaches.md

- [ ] refinement-replaces-the-rule-it-refines (named)
      a finer rule added for part of a population is applied to the whole of it, so the coarse rule's answer is discarded for every member the finer rule never named
      memory/gotchas/refinement-replaces-the-rule-it-refines.md

- [ ] fixture-passes-by-finding-nothing (named)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

- [ ] predicate-designed-without-a-run-over-the-tree (named)
      a design states a new check's predicate without running it over today's population, so the check reds on hundreds of existing sites the day it arms, or ships with an exemption written by hand
      memory/gotchas/predicate-designed-without-a-run-over-the-tree.md

### framing:population

Three places in section 4, one for each record: deviation-26 in the `Nothing` bullet of `A drop that prints nothing dangerous (M2, M3)`; deviation-27 in the list of what the check on constants does not see, under `What the pages say`; deviation-28 in item 5, `One key for one source`, of `Constants by construction (H4 to H7, M1)`.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The details add that this one spec is the only file changed.

### framing:no-stop

The job is complete when section 4 says each of the three `After` lines, the header and section 9 carry the one rev bump, `brief:acceptance` holds for every other sentence, and your four gates are clean over the revised spec.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-2-spec-writer.md]
