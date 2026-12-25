**Serves:** log TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# gov-prompt-writer handoff — TOOL-aNumberedPlace-1

<!-- gov:handoff role=gov-prompt-writer build=aNumberedPlace unit=TOOL-aNumberedPlace-1 item=- path=memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-1-prompt-writer.md role-sha=b5be1e4a0178 task-sha=901ea73f3b3c -->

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

[memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aNumberedPlace`, unit `TOOL-aNumberedPlace-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec-drift`, `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c454de96d6a1 class=claimed -->

Fill the scaffolded spec memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md for this one-unit build. The brief memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md holds the design the owner approved; settle its open details and choose the smallest form. Run a small concept probe in a scratch repository with a scratch bare remote before you fix the design: two waiters, the later one polling first after a drop, against the lander at 465b13c464, and the numbered-place rule against the same case. Details to settle: how one listing reads the ticket and the places; how a place is renewed, removed and passed when expired, and what a place left behind by the landing that now holds or has dropped the ticket does to the others; whether a refused place write still lets the landing wait; what the wait bound and the exit-6 line say when a waiter and not a holder is ahead; what INT and TERM do to a place; which exits of --prepare, --land and the attended path touch a place. Name the test arms, one of them the overtaking case that fails on the old lander. Read the existing spec memory/builds/aQueuedLanding/spec/2026-12-23-spec-TOOL-aQueuedLanding-1.md for the ticket's own rules and do not edit that folder.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:3c8933ef125b class=witnessed -->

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

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
> Make waiting landings get the landing ticket in the order they started waiting, so one lander cannot be overtaken again and again.

— the task message of the session that started this one, 2026-12-25

> Build it now

— the owner, 2026-12-25, after reading why the order was left out, the evidence and the design below
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
A landing that waits for the landing ticket gets it before any landing that started to wait later. Take the smallest change
to `tools/push-main.sh` that prevents overtaking.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
1. **TOOL-aNumberedPlace-1** — a waiting landing takes a numbered place on the remote, and only the lowest live number may
   take a ticket that is free.

The design the owner approved:

- **The place.** One ref a waiter, `refs/gov/landing-place/<branch>/<n>`, created by compare-and-swap with an empty lease.
  `n` is one more than the highest number listed. A creation that loses reads again and takes the next number. The number
  is the order, so no two machines compare clocks to decide who came first. The commit names the holder as the ticket does,
  and an expiry.
- **Who takes one.** Only a landing that has to wait. A landing that finds the ticket free and no live place of another
  holder takes the ticket at once and writes no place, so a landing with no rival costs no extra write.
- **Who may take the ticket.** A landing that finds the ticket free takes it only where no live place of another holder has
  a lower number than its own. With no place of its own, any live place of another holder is ahead of it. The compare-and-swap
  on the ticket still decides a race.
- **A renewal** of a ticket that is live and this holder's reads no place. A holder whose ticket has expired takes it anew,
  so it waits its turn.
- **A dead waiter.** A place lives about 15 minutes and its waiter renews it well before that. An expired place counts for
  nobody. The rule for a wrong clock is the ticket's: an expiry further ahead than one life plus 300 s reads as expired.
- **Exit 6.** The place stays, renewed just before the exit, so the same command run again within its life finds the place of
  its own holder and keeps the number. The exit-6 line says so.
- **After the take** the landing removes its own place. Expired places are removed by somebody, so the refs do not pile up.
- **A lander from before this unit** reads no place and can still overtake until its checkout has the new version. Nothing
  here can stop it, and the help page says so.
- **What the wait line says.** Where the ticket is free and an earlier waiter is ahead, the line names that waiter.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
- Two landings wait for a third one's ticket. The one that started later polls first after the drop, and the one that started
  first still gets the ticket. This test fails on the lander as it is at 465b13c464, where the later one gets it.
- A landing that arrives while the ticket is free and an earlier waiter is alive waits behind it.
- A waiter that died is passed once its place expires, with no command from anybody.
- A landing that ended with exit 6 and is run again keeps its number, and gets the ticket before a landing that began to
  wait after it.
- A landing with no rival writes no place.
- With `RUN_CLAIMS` not `on` nothing changes, and a remote that refuses the place's ref costs one line and no landing.
- `help/landing.md` states the order, the place's life and what an older lander does, and no longer says there is no order.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
The legs over the files the unit touches after the pass, and the closing review. The full bar runs at the push boundary.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
- `landing.order` and the queue of verified builds of `DEPL-dShippedRelease-12`. This orders waits, not builds, and leaves
  `refs/gov/landing-queue/` free for that unit.
- No change to how long a ticket lives, who may renew it, or a build keeping it after a failed landing.
- No new conf key, no new kit file, no new verb.
- No edit to `memory/builds/aQueuedLanding/` or `memory/builds/dShippedRelease/`.
- No edit to `.githooks/pre-push` or `tools/unattended/unattended.sh`.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md@5bd2b9494d97 class=claimed stale=unchecked -->

```
- No agent of this build writes to this repository's origin, not even a test ref; the build lease that `/build` takes is the one exception. No ticket is released and no other worktree is touched.
- Suites run only on the owner's typed opt-in, so no builder runs one. A probe of the unit's own code in a scratch
  repository is allowed.
- A write to the remote runs the pre-push hook and costs about 3 to 8 s on node a, measured on 2026-12-23 by
  `TOOL-aQueuedLanding-1`, so the renewals of a place stay few.
- `branch/vigilant-albattani-7f2607`, unmerged, changes the same three files in other places. Keep the change compact.
- A place names no machine and no path, as the ticket does not.
- One failed poll must not end a wait, and a state remembered from an earlier read is not used past its own expiry.
- The kits ship to repositories without a memory-tree kit or a driver. There the lander lands as it does today.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md@011bca353aa9 class=claimed stale=unchecked -->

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

slot bug-classes · searched-empty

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

{"role": "gov-spec-writer", "input": {"prompt": "memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-brief.md", "spec": "memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md"}}

When the framing is ready, run this with it on stdin as one JSON object:
python tools/roles/handoff.py frame memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-1-prompt-writer.md

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome"], "properties": {"outcome": {"enum": ["framed"]}, "job": {"type": "string"}, "open": {"type": "string"}, "population": {"type": "string"}, "added": {"type": "string"}, "nostop": {"type": "string"}, "spawn": {"type": "string"}, "description": {"type": "string"}, "tasks": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```
[/memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-1-prompt-writer.md]
