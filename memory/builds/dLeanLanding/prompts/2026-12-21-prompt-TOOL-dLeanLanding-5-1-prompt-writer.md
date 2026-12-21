**Serves:** log TOOL-dLeanLanding-5
**Caused-by:** TOOL-dLeanLanding-5

# gov-prompt-writer handoff — TOOL-dLeanLanding-5

<!-- gov:handoff role=gov-prompt-writer build=dLeanLanding unit=TOOL-dLeanLanding-5 item=- path=memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-1-prompt-writer.md role-sha=05124eca6a8e task-sha=616253422cfa -->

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

[memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLeanLanding`, unit `TOOL-dLeanLanding-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:e1f456824c7b class=claimed -->

Spec TOOL-dLeanLanding-5, the one unit the closing diff review promotes: its three MEDIUM and two LOW items still standing, closed together. The review record is memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md; read its M1, M2, L1, L2 and L3 sections whole, since each names where, what is wrong, the fix the skeptic judged, and the left-shift. M3 is already closed by unit 3's fix pass; H1 too. The unit is already on the README roster as row 5; write memory/builds/dLeanLanding/spec/2026-12-21-spec-TOOL-dLeanLanding-5.md, status SPECCED, Tier-2 (a shipped-kit edit). One mechanism per item, at least one acceptance criterion per item, each with its Red when:
M1 load_ask_listing's two unarmed refusal branches (the examined-count check and the non-zero exit after printed rows) each get a FAKE_LISTING mode in the h9b arm of tools/unattended/unattended.test.sh, `count` and `late`, added to its AC4 loop, each seen red with its branch deleted alone while `fail` and `bad` stay green.
M2 every assertion floor the build's arms outgrew is raised by the count it added, with a RAISED comment naming the unit that added the arms: unattended.test.sh FLOOR_ASSERTIONS and FLOOR_SHARD_8 for h9b, run-gates.test.sh FLOOR_ASSERTIONS for 9e4; state each count by reading, plus this unit's own new arms.
L1 the selftest budget rows in tools/run-gates/selftest-budgets.txt of every suite this build's arms grew, shard 8 of the unattended driver and the run-gates canary at least, re-priced by the rows' RAISED form or a measured reading, your pick with the reason; no slow suite runs without the owner's typed opt-in, so a measurement the spec needs is a close-time item.
L2 one arm on the tLn fixture: `--close --override gates-green --reason r` with demo-item unattested asserts the `refused before the merge bar` line is absent and the check-13 line names demo-item exactly once, seen red with the one-pass guard deleted.
L3 spec 2 is CLOSED and frozen: this spec carries the corrected statement of how the warned subjects travel (on the process's stdin, one per line, answers back in $WORK/warn.units) as its own S-line naming spec 2's S3 as the line it corrects, and spec 2 is not edited.
Also record the new bug class timestamp-units-mixed-in-one-comparison, round 1's finding 3, under memory/gotchas/ with the codebase-map claim it owes. Writes stay inside tools/unattended/unattended.test.sh, tools/run-gates/run-gates.test.sh, tools/run-gates/selftest-budgets.txt, memory/gotchas/, memory/map/, the build's own folder and its generated indexes; never tools/roles/, tools/playbook/, tools/gate-lint/, or the product code of tools/unattended/unattended.sh and tools/run-gates/run-gates.sh, whose behaviour the review judged correct. Closed specs 1-4 stay frozen. Run your gates over the spec, then return its path and rev.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:62e010cdf3a7 class=witnessed -->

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

This handoff is for build `dLeanLanding`, unit `TOOL-dLeanLanding-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
The closing diff review of dLeanLanding converged at round 2 with five items of round 1 still standing: M1, M2, L1, L2 and L3 of `memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md`. M8 of the build method batches them into one unit. Spec it, then build it.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
Close the five standing items of the closing review together, so every refusal branch, floor, budget row and branch-naming S-line the build added is held by a check that fails when it breaks, and the one sentence that contradicts the code is corrected.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
1. `memory/builds/dLeanLanding/spec/2026-12-21-spec-TOOL-dLeanLanding-5.md`, a new spec, one mechanism per item [planned TOOL-dLeanLanding-5]
2. `tools/unattended/unattended.test.sh`: the h9b arm's two new fake-listing modes, the gates-green one-pass arm, and the raised floors [planned TOOL-dLeanLanding-5]
3. `tools/run-gates/run-gates.test.sh`: the raised floor for block 9e4 [planned TOOL-dLeanLanding-5]
4. `tools/run-gates/selftest-budgets.txt`: the re-priced rows of every suite the build's arms grew [planned TOOL-dLeanLanding-5]
5. `memory/gotchas/`: the bug class timestamp-units-mixed-in-one-comparison, with the codebase-map claim it owes [planned TOOL-dLeanLanding-5]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
- D1 Each of M1, M2, L1, L2 and L3 has at least one acceptance criterion with its Red when, and each new arm is seen red on its staged break and green on the shipped code.
- D2 No line of `tools/unattended/unattended.sh` or `tools/run-gates/run-gates.sh` changes: the review judged their behaviour correct.
- D3 Specs 1 to 4 are CLOSED and unchanged; the corrected statement of spec 2's S3 lives in this unit's spec.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
The spec writer's own gates over the spec; the builder's pass legs and checklist over the pass. No slow suite runs without the owner's typed `slow suites:` opt-in, so a measurement that needs one is owed at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md@944bbad6a2d6 class=claimed -->

```
- Any change to the shipped behaviour of the unattended driver or the bar runner.
- Anything under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`.
- A further review round: this unit is the review's exit and is not re-reviewed.
```

### task:reuse

<!-- gov:fact key=cmd:b2625ef5ee68:52d1ed2a36da class=witnessed -->

```
not searched — no reuse scout record of dLeanLanding names TOOL-dLeanLanding-5

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/71f0cd7d-d561-45a0-a406-8b6ec0bf1b80.md; it is neither copied nor pinned here.
```

### card:route

build dLeanLanding · unit TOOL-dLeanLanding-5 · spec -

### allowance

- memory/builds/dLeanLanding/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:0ceed0ac4295:52d1ed2a36da class=witnessed -->

```
not searched — no reuse scout record of dLeanLanding names TOOL-dLeanLanding-5

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/71f0cd7d-d561-45a0-a406-8b6ec0bf1b80.md; it is neither copied nor pinned here.
```
[/memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-1-prompt-writer.md]
