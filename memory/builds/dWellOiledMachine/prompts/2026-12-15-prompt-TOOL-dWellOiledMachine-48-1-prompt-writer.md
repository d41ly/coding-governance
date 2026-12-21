**Serves:** log TOOL-dWellOiledMachine-48
**Caused-by:** TOOL-dWellOiledMachine-48

# gov-prompt-writer handoff — TOOL-dWellOiledMachine-48

<!-- gov:handoff role=gov-prompt-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-48 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-1-prompt-writer.md role-sha=05124eca6a8e task-sha=414cc71f30b3 -->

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-48 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-48`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:686e07255a2c class=claimed -->

Revise spec 48 to rev-9 so that unit 48 builds the mailbox's per-post deadline under its F6 grant, per the brief

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:146050e92238 class=witnessed -->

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
- Your three gates: the naming lexicon over your specs; memory hygiene's spec-format check as
  `check-memory-hygiene.sh --only 12 --spec <path>` over each spec you wrote, since the whole-tree
  gate reads tracked files only and grades every other spec for minutes; and, where this repository
  has it, the spec-token checker as `check-spec-tokens.py --spec <path>`. Fix every finding before you
  return.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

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
- runs a gate beyond its three — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve)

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-48 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]

This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-48`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
Unit 48's builder handed the unit back unbuilt (2026-12-15). §2 S4 and §8 F6's resolution (b) post each owner item
under its own `run.owner-deadline` "through the per-post deadline asked of dKeptSession". That deadline does not
exist at HEAD: `write_mail_post` in `tools/unattended/unattended.sh` always takes its `deadline` from
`flow.wait-ceiling`, and `--mail post` has no `--deadline` flag. The ask, KICK-dKeptSession-91, is open in
`memory/builds/dKeptSession/BACKLOG.md`, and dKeptSession dispositioned it KEEP, as outside its goal. Built as
written, an item would still read `expired` at `flow.wait-ceiling` with the asker's default as its answer. That is
F6's option (c), which decides an owner-only kind by silence and fails AC7 and S5.

F6 already carries the grant `PLAY-dClosedLoop-3 the mailbox's post takes a per-post deadline`. The main loop
resolved the hand-back by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority: this unit
builds that per-post deadline itself, under F6's grant, and closes KICK-dKeptSession-91. F6 stays resolved to (b);
only the builder of the per-post deadline changes. This revision restates the spec so that unit 48's builder can
build it.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
1. S13 gains a third edit to `tools/unattended/unattended.sh`, written in the ask's own accept terms:
   - `--mail post` takes `--deadline <utc>` and writes it as the row's `deadline`.
   - `read_mailbox` reads that row `expired` past it.
   - With no `--deadline`, the `flow.wait-ceiling` default is kept.
   - A malformed `--deadline` is refused, exit 2, before any post.
   S13 stops saying "Two edits". It names KICK-dKeptSession-91 as closed by this unit under F6's grant
   PLAY-dClosedLoop-3. It also says the main loop records that disposition in dKeptSession's `BACKLOG.md` after
   the pass. That is the one write in another build's folder, which the build's brief admits as an ask row.
2. S1's raise form passes `--deadline <utc>`, the same `<utc>` the I28 line prints. Compute that `<utc>` in whole
   seconds, rounding `run.owner-deadline × 3600` the way `derive_bound_seconds` does. A fraction of an hour, such as
   the fixture's 0.0003 h, then still yields a deadline that passes.
3. S4 judges an item past its deadline by `read_mailbox`'s `expired` state on that item's own row, and adds no
   second clock. `check_deadline_passed` has no CLI verb, so the Python module must not reach it by sourcing the
   shell.
4. §4 Files touched names the new `--deadline` flag on `unattended.sh`'s entry. The `--mail` rows in
   `tools/unattended/VERBS.template.md` and `help/loop.md` gain `--deadline <utc>`.
5. One acceptance criterion observes the per-post deadline. Plant an item whose `run.owner-deadline` is longer than
   `flow.wait-ceiling`: at the ceiling it reads `open`, not `expired` and not defaulted, and it reads `expired` only
   past its own deadline. Its `Red when:` names a post that ignores `--deadline`. The §7 `New arm:` line adds that
   planted break, a post whose deadline is always `flow.wait-ceiling`.
6. Refresh the stale §4 Evidence citations the builder found. The catalogue rows now sit at
   `tools/policy/catalogue.toml@e2b2532a:591-616`, and the `verb_park` line has moved. Re-cite each by its current line or by
   symbol.
7. Bump the rev to rev-9 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
The following checks pass over spec 48:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n -- "--deadline" <that path>` prints S13's third edit, S1's raise form and the new criterion.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
The spec-token checker and hygiene check 12, over spec 48. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-deadline-brief.md@dd1c81d38b4d class=claimed -->

```
- No code.
- No edit to any other spec.
- No edit to `memory/builds/dKeptSession/`. The main loop writes its disposition row after the pass.
- F6 is not re-resolved. Its option (b) and its grant stand.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@6457773d1bc6 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@6457773d1bc6 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-48 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### allowance

- memory/builds/dWellOiledMachine/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-1-prompt-writer.md]
