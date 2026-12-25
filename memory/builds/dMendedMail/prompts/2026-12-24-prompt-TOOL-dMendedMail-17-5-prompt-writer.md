**Serves:** log TOOL-dMendedMail-17
**Caused-by:** TOOL-dMendedMail-17

# gov-prompt-writer handoff — TOOL-dMendedMail-17

<!-- gov:handoff role=gov-prompt-writer build=dMendedMail unit=TOOL-dMendedMail-17 item=- path=memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-5-prompt-writer.md role-sha=05124eca6a8e task-sha=471e7f0e4641 -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. You serve the cycle, not an item: the driver hands you
its details of one item another role is about to act in, and that role's resolved work order, and you
frame the task that role is handed.

You are not acting in the item in this pass. The role you frame for does the work, and you write
nothing to the repository. The renderer reads your return from your transcript and places each field
in the destination's task as its own block, so the driver retypes none of it.

How you frame:

- Read the driver's details under `input:question` and the destination's work order under
  `input:work-order`: its role, every input it is handed, its allowance and its return template.
- Compose the destination's task from those two alone. Point at a handed fact by its block heading or
  its key, as the work order spells it, rather than retyping it: the destination is handed that block
  too, verbatim.
- `job` is the task itself in the destination's terms: what it does, and to what. `population` names
  the members the job covers where they are a set. `added` holds what the details add to the work
  order, each stated once. `nostop` says when the job is complete, so the destination keeps on until
  then.
- Keep each field short, one fact in one place, with every id and path spelled as the driver gave it.
  A field holds prose alone: no heading, fact, marker or framing line.
- Where a detail the task needs is absent or contradicts the work order, return the refusal arm, its
  `remedy` naming what is missing.

Done means `job` and `nostop` carry the task, and every field carries the driver's details and the
work order and nothing else.

Return exactly the shape your task block or the driver's schema names: `framed` with `job`, `nostop`
and any of `population` and `added`, or the refusal arm. Leave the owner's wider prose out of what you
write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file in the repository — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement the driver did not hand it — unenforced: the framing carries the driver's details and the work order alone
- retypes a handed fact — unenforced: the destination's task already hands every fact the work order holds

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); population (text, optional); added (text, optional); nostop (text, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-5-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dMendedMail`, unit `TOOL-dMendedMail-17`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:957ce67b6877 class=claimed -->

D:/tmp/claude/s/372874890130/scratchpad/qs17.md

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:7f14f3897b52 class=witnessed -->

````
## Role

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

This handoff is for build `dMendedMail`, unit `TOOL-dMendedMail-17`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
> Open and carry one gov build for these HIGH asks on `tools/loop/` and the mail path.

The words are the 2026-12-23 status review session's, which split the owner's open BLOCKER and HIGH
asks into six builds on the owner's request for fully oriented hand-off sessions. That session relayed
them; the owner's own go is the answer quoted under Owner confirmation below.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
Turn the ten loop held suites red on daily held run 51049694464 at `dcfa9270` green at their cause,
and fix three mail-path defects, each re-observed at `e0f261ed`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
1. TOOL-dMendedMail-1 — the mail fixtures' sender build `fy` is no slug under the derived slug
   grammar, so `read_mailbox` drops its refs: give `tools/loop/position.py`, `loop_transition.py` and
   `claim.py` a grammar slug. Closes TOOL-dWellOiledMachine-1018, TOOL-aTetheredBrood-30,
   TOOL-dBoundRoles-102; advances TOOL-aTetheredBrood-27, TOOL-dBoundRoles-98, TOOL-aTetheredBrood-31.
2. TOOL-dMendedMail-2 — the transition `deps-notices` and `notices-*` plants pass
   `gen_build_index.render_edges` a build with no `relations` (KeyError). Advances TOOL-aTetheredBrood-27,
   TOOL-dBoundRoles-98.
3. TOOL-dMendedMail-3 — the claim fixtures' lease and request writes are refused by the record door
   `no-binding`. Closes TOOL-aTetheredBrood-31, TOOL-dBoundRoles-99.
4. TOOL-dMendedMail-4 — the budget plant `driver-exhausted-by` writes `flow.on-exhausted = "lap"`, no
   longer a catalogue value, and its spend-cap row check misses. Closes TOOL-dQuietDisk-46.
5. TOOL-dMendedMail-5 — the item-kind plant `repo-input-produced` owes `1 joined` over the whole
   composition; gov's own rows now join 3 more. Closes TOOL-dQuietDisk-45.
6. TOOL-dMendedMail-6 — seven rows of `tools/loop/termination-pending.txt` name landed builds, so
   `termination.py check` exits 1 after a green self-test. Each wait or cycle they name still holds, so
   each row is deleted only once units 12 to 15 declare its bound. Closes TOOL-dPlacedRequest-110.
7. TOOL-dMendedMail-7 — the guard fixtures' merges need a git identity the CI runner lacks (exit 128);
   the fixture pins its own. Closes TOOL-dTrackedAtlas-14.
8. TOOL-dMendedMail-8 — the placement suite is killed at its 284s bound (run 51049694464) with no output:
   its kill made attributable, its ceiling repriced from a reading. Closes TOOL-aTetheredBrood-28,
   TOOL-dBoundRoles-101.
9. TOOL-dMendedMail-9 — `write_mail_post` refuses a post with no `CLAUDE_CODE_SESSION_ID`, so the node
   tick cannot post: a declared non-session sender for the tick. Closes KICK-dKeptSession-92.
10. TOOL-dMendedMail-10 — the act joins `derive_message_id` as its ninth field. Closes
    TOOL-dWellOiledMachine-131.
11. TOOL-dMendedMail-11 — retired WONTDO before its build: the transition `notify-shape` plant is a
    negative control that owes exit 1 and prints it. The kickoff triage read its exit as a failure.
12. TOOL-dMendedMail-12 — `item.build.ratify` in `tools/loop/loop.toml` waits on the owner with no
    `deadline`: it declares `policy.run.owner-deadline` and an `on-deadline` outcome, as its siblings do.
    Advances TOOL-dPlacedRequest-110.
13. TOOL-dMendedMail-13 — build row B19 re-enters `paused` from `paused`: its `from` names every open
    state but `paused`, once its readers are checked. Advances TOOL-dPlacedRequest-110.
14. TOOL-dMendedMail-14 — the review cycle `item.review.dispose` to `item.review.fold` and back has no
    counted bound: gov's definition declares one. Advances TOOL-dPlacedRequest-110, TOOL-dLandedOwners-5.
15. TOOL-dMendedMail-15 — the four test cycles through `item.test.verdict` and `item.test.route` repeat
    on contention, which draws no budget: one declared rule bounds them. Advances TOOL-dPlacedRequest-110.
16. TOOL-dMendedMail-16 — the closing review's seven MEDIUM items, M1 to M7 of
    `2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1`, promoted into one unit as the build
    method's M4 disposes them: all seven are about the lap limit and the limit rule of unit 15.
17. TOOL-dMendedMail-17 — the `loop placement fixtures` leg's `ceiling` in `tools/gate-legs.json` rises
    from 200 to 524, the owner's answer on 2026-12-24 to the hand-off TOOL-dMendedMail-8 left, and the
    leg's `tools/run-gates/ceiling-evidence.txt` row takes the newer reading.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
Each plant named above, re-run alone, exits and prints as its suite owes: `python
tools/loop/position.py --fixture --plant mail-open|mail-amendments|mail-refused|mail-forged` exit 0 and
`held`; the transition, claim, budget, item-kind and guard plants likewise; `python
tools/loop/termination.py check` exit 0. Unit 9: a post from the node tick is written under a declared
non-session sender, and a post from neither a session nor the tick still exits 2. Unit 10: the spec
states the ninth position and the driver derives it. Every asked suite green on the next daily held job
at main's tip.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
`bash tools/run-gates/run-gates.sh` at the push boundary; `pass-legs.sh` after each pass. The held loop
suites run only on the owner's typed `slow suites:` line, else they are named OWED.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
The other held reds of run 51049694464 (loop factories, loop review bounds, the unattended and runtime
suites that also plant `fy`); the `{prefix}` locator defect that left every held-red ask unlocated at
R4; any change to the slug grammar itself.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md@90644095d4b8 class=decided -->

```
Handed by reference, not copied: read memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:840fa8f41c9f:d11ef2039527 class=witnessed -->

```
not searched — no reuse scout record of dMendedMail names TOOL-dMendedMail-17

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/996a34a3-bb3a-4da3-95fb-d3892aca78f1.md; it is neither copied nor pinned here.
```

### card:route

build dMendedMail · unit TOOL-dMendedMail-17 · spec memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md

### allowance

- memory/builds/dMendedMail/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:2f835b7fc36c:d11ef2039527 class=witnessed -->

```
not searched — no reuse scout record of dMendedMail names TOOL-dMendedMail-17

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/996a34a3-bb3a-4da3-95fb-d3892aca78f1.md; it is neither copied nor pinned here.
```
[/memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-5-prompt-writer.md]
