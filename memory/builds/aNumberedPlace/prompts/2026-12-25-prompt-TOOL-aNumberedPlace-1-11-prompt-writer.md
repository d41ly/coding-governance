**Serves:** log TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# gov-prompt-writer handoff — TOOL-aNumberedPlace-1

<!-- gov:handoff role=gov-prompt-writer build=aNumberedPlace unit=TOOL-aNumberedPlace-1 item=- path=memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-11-prompt-writer.md role-sha=b5be1e4a0178 task-sha=f9a544eccc67 -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. The driver hands you its details of one item another
role is about to act in, and that role's work order. You frame that role's task and render it with
`handoff.py frame`. That role does the work, not you.

How you frame, in at most twelve tool calls, `frame` among them:

- Read `input:question`, the driver's details, and `input:work-order`, then the spec, the brief and
  any previous return, each where the work order names its path.
- `input:spec-drift` handed: if a path the spec cites is gone, or a commit changed what it
  describes, refuse before `frame`: `actor` `producer`, `remedy` naming the spec, what fails, the
  commit or path. One that moved nothing it cites is no refusal, nor are `this unit's own commits`.
  Not handed: frame a stale spec too; note it in `added`.
- `job`: what the role does, and to what. `open`: what to open, best first, one `- <path>` or
  `- <path>#<symbol>` a line, twelve at most, each one you opened or found by a search; owed with a
  spec. `population`: the members, where they are a set. `added`: what the details add to the work
  order. `nostop`: when the job is complete.
- Keep fields short, ids and paths as spelled, a handed fact by its heading or key. No line reads as
  a heading, fact, marker or framing line.
- A detail absent, or against the work order: refuse, `remedy` naming it.
- Several work orders, each under `input:work-order:<unit id>`: run no `frame`. Return `framed` with
  `tasks` alone, one object per unit, each from its own block: `unit`, `job`, `nostop` and any of
  `open`, `population` and `added`.
- Return JSON for one unit and for several.

How you end:

- Run the command under `### destination`, the framing in a quoted heredoc: one JSON object of
  `outcome` `framed` and those fields.
- It prints two lines and, on stderr, a `description — ` line. Return `framed` with `spawn`, those
  two lines joined by a newline, and `description`, the name after the dash, as printed, and
  no framing field.
- It refuses a field: correct it and run again. A second refusal of that field, or one no framing can
  answer: refuse, `remedy` the line printed.
- It says to return the framing itself: return those fields, no `spawn`.

Leave the owner's wider prose out of what you write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file but the handoff `handoff.py frame` renders — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement of its own — unenforced: its sources are the driver's details, the work order and the files they name
- retypes a handed fact — unenforced: the destination's task already hands it

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); open (text, optional); population (text, optional); added (text, optional); nostop (text, optional); spawn (text, optional); description (text, optional); tasks (a list, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-11-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aNumberedPlace`, unit `TOOL-aNumberedPlace-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec-drift`, `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:cc44fb75a37b class=claimed -->

Fold the twelve deviation records of TOOL-aNumberedPlace-1 into its spec, as the fold brief memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md says. Read the code at a2b21b6dad for every sentence on the take, and state only what was built. Commit nothing.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:5533627fd791 class=witnessed -->

````
## Role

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

## Task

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

This handoff is for build `aNumberedPlace`, unit `TOOL-aNumberedPlace-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
> Build it now

— the owner, 2026-12-25, on the waiting order. The spec states what was built, so its twelve departures are folded into it.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
FOLD: fold each deviation record listed under Items into `memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
1. Each record at the section its **Departs from** line names:
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-1.md` — a refused removal of a dead place does not count against the landing's own place
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-2.md` — row 99 is staged by a TERM trap that removes the place, since no exit trap runs on that TERM
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-3.md` — a landing that ends its wait without the ticket removes its place too
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-4.md` — the blocker is recorded before the second read of a listing
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-5.md` — a place that cannot be fetched holds the turn open for three sleeping polls
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-6.md` — AC12 is observed by three commands, each failing on the page before the unit
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-7.md` — nine more rows, 103 to 111, and two longer ones
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-8.md` — a place that cannot be read and is numbered behind the own live place holds nothing back
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-9.md` — exit 6 for a place that cannot be read has a hint of its own
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-10.md` — five more rows, 112 to 116, and one row that asserts another hint
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-11.md` — row 116 is removed, and no arm compares the operator page with the lander
   - `memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-12.md` — the hint of exit 6 for a place that did not come names that place
2. The sentences of section 4 and section 5 that the three reviews found false: detail 3 on a place left behind, step 4 and
   step 6 of the take, and the claim that a refused write is the only way to lose a place.
3. Where two records speak of one behaviour, the later number is what was built, and the spec states that alone. Row 116
   does not exist, and the rows of this unit are 92 to 115.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
- `python tools/memory-tree/build_records.py fold` over the records exits 3, already folded.
- Each sentence on the take equals the code of `run_ticket_take` and `read_landing_places` at a2b21b6dad.
- Section 6 carries each behaviour that a record added, and section 7 names every arm and the floor's rise.
- The revision log holds one rev-2 row, dated 2026-12-25, that names the twelve records.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
`memory hygiene` · `spec tokens (a spec's own names resolve)`
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
No change to the goal, the non-goals or the design the owner approved, and none to any other file. No commit.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md@de2f7e02f5f7 class=claimed stale=unchecked -->

```
The status stays as it is: the main loop closes the unit.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md@d1fdd10cc09c class=claimed -->

```
Handed by reference, not copied: read memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:5d74fef05fc0:3a334170079d class=witnessed -->

```
not searched — no reuse scout record of aNumberedPlace names TOOL-aNumberedPlace-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/ea9f3de2-8377-4a19-a729-ad71acddd436.md; it is neither copied nor pinned here.
```

### card:route

build aNumberedPlace · unit TOOL-aNumberedPlace-1 · spec memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md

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

# recurring-bug-class checklist for 5 named class(es) + 7 universal

- [ ] fixture-passes-by-finding-nothing (universal)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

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

- [ ] vacuous-any-over-an-empty-input (universal)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] one-failed-poll-ends-a-bounded-wait (named)
      a wait loop handles a failed read as its first read would, so one network error in hundreds of polls ends a wait whose reason still stands
      memory/gotchas/one-failed-poll-ends-a-bounded-wait.md

- [ ] remembered-state-used-past-its-own-expiry (named)
      a last-read state is used again after a failed read without testing the expiry it carries, so a lock that is known to have run out is still treated as held
      memory/gotchas/remembered-state-used-past-its-own-expiry.md

- [ ] held-now-read-as-held-throughout (named)
      a state that says a lock is held now is read as proof that it was held since some earlier event, so what happened in a gap is blamed on someone who did nothing wrong
      memory/gotchas/held-now-read-as-held-throughout.md

- [ ] global-set-and-never-read (named)
      a kit script assigns a global on every branch of a function and no line reads it, so the fact it carries reaches no reader and its assignments drift with nothing to catch them
      memory/gotchas/global-set-and-never-read.md

- [ ] local-identity-written-to-a-published-ref (named)
      a coordination record needs a name for its writer, takes the host and an absolute path because they are unique, and pushes them to a remote that others read
      memory/gotchas/local-identity-written-to-a-published-ref.md

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### allowance

- memory/builds/aNumberedPlace/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:af4df36ef4d3:3a334170079d class=witnessed -->

```
not searched — no reuse scout record of aNumberedPlace names TOOL-aNumberedPlace-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/ea9f3de2-8377-4a19-a729-ad71acddd436.md; it is neither copied nor pinned here.
```

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### destination

{"role": "gov-spec-writer", "input": {"prompt": "memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md", "spec": "memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md"}}

When the framing is ready, run this with it on stdin as one JSON object:
python tools/roles/handoff.py frame memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-11-prompt-writer.md

### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 5 named class(es) + 7 universal

- [ ] fixture-passes-by-finding-nothing (universal)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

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

- [ ] vacuous-any-over-an-empty-input (universal)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] one-failed-poll-ends-a-bounded-wait (named)
      a wait loop handles a failed read as its first read would, so one network error in hundreds of polls ends a wait whose reason still stands
      memory/gotchas/one-failed-poll-ends-a-bounded-wait.md

- [ ] remembered-state-used-past-its-own-expiry (named)
      a last-read state is used again after a failed read without testing the expiry it carries, so a lock that is known to have run out is still treated as held
      memory/gotchas/remembered-state-used-past-its-own-expiry.md

- [ ] held-now-read-as-held-throughout (named)
      a state that says a lock is held now is read as proof that it was held since some earlier event, so what happened in a gap is blamed on someone who did nothing wrong
      memory/gotchas/held-now-read-as-held-throughout.md

- [ ] global-set-and-never-read (named)
      a kit script assigns a global on every branch of a function and no line reads it, so the fact it carries reaches no reader and its assignments drift with nothing to catch them
      memory/gotchas/global-set-and-never-read.md

- [ ] local-identity-written-to-a-published-ref (named)
      a coordination record needs a name for its writer, takes the host and an absolute path because they are unique, and pushes them to a remote that others read
      memory/gotchas/local-identity-written-to-a-published-ref.md

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome"], "properties": {"outcome": {"enum": ["framed"]}, "job": {"type": "string"}, "open": {"type": "string"}, "population": {"type": "string"}, "added": {"type": "string"}, "nostop": {"type": "string"}, "spawn": {"type": "string"}, "description": {"type": "string"}, "tasks": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```
[/memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-11-prompt-writer.md]
