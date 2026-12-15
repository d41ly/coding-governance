**Serves:** log TOOL-dWellOiledMachine-48
**Caused-by:** TOOL-dWellOiledMachine-48

# gov-spec-writer handoff — TOOL-dWellOiledMachine-48

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-48 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-2-spec-writer.md role-sha=f481a5bda682 task-sha=ef3c92cf0e5d -->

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-48 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-48`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md to rev-9. After the revision, unit 48's builder builds the mailbox's per-post deadline itself, under F6's grant PLAY-dClosedLoop-3, and closes KICK-dKeptSession-91. Make every edit listed under brief:items, held to brief:goal and kept within brief:non-goals. Then run the checks under brief:acceptance and brief:gates over that spec, and fix every finding they print.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-1-prompt-writer.md task-sha=414cc71f30b3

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

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md@9e292ea85dab class=claimed -->

````
# TOOL-dWellOiledMachine-48 — owner items: a deadline on every question left to the owner, the silence rule past it, and the push to an absent owner

**Status:** INPROGRESS · rev-8 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 43 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0326@9cee3bd1 whole
**Carries:** node:item.life.notify
**Carries:** node:point.notification-adapters
**Carries:** node:policy-key.notify.channel
**Carries:** node:policy-key.notify.owner-items
**Carries:** node:policy-key.run.owner-deadline
**Carries:** node:policy-key.run.on-owner-silence

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-48-deviation-481.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-48-deviation-481.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-48-deviation-482.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-48-deviation-482.md) | deviation | — |
| [2026-12-04-build-TOOL-dWellOiledMachine-48-disposition-2.md](../build/2026-12-04-build-TOOL-dWellOiledMachine-48-disposition-2.md) | disposition | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-32-rung-sweep-brief.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-32-rung-sweep-brief.md) | journal | TOOL-dWellOiledMachine-32 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |

<!-- /gen:spec-records -->

## 1. Goal

A question gov leaves to the owner waits today until a person happens to read it: nothing carries a
deadline, nothing decides it when the owner stays silent, and no channel reaches an owner who has no
session open (gap-rt-18, gap-rt-38). This unit makes every such question an owner item carrying
`run.owner-deadline`, decided past it as `run.on-owner-silence` says, the recommended option by
default and recorded with the deadline as its witness, never deciding a ratification or an owner-only
write and never applying a loosening by silence; and it pushes each item through `notify.channel`
while no owner session is open, as `notify.owner-items` says, with a core-only install reporting that
it has no push channel instead of refusing the default. It also ships the lifecycle's
`life.notify` step, the notice a withdrawn or superseded build posts to its dependents (v2:1227-1230,
the stall-and-loop record's item 10, the owner's SL-4, SL-5, SL-6 and FK-4-1).

## 2. Scope (IN)

- **S1** — The owner item (I28),
  `raise_owner_item(kind, build, options, recommended, change=None, flow_change=False, attended=False, key="")` in
  `tools/runtime/owner_items.py`, and its verb
  `python owner_items.py raise <kind> <build> --option <name>… --recommend <name> [--change <key>=<value>] [--flow-change] [--attended] [--key <text>]`.
  It posts one mailbox `question` through
  `unattended.sh --mail post <build> --to project --kind question --subject "owner item <kind> <build> <key>" --item owner.<kind> --default <recommended> <body file>`
  (KICK-dKeptSession-5 S5, KICK-dKeptSession-24 S2, KICK-dKeptSession-28's `project` recipient), the
  body the `key: value` lines of §4 "The item". It prints the I28 line
  `owner item — <kind> · <build> · deadline <utc>`, the deadline the raise's time plus
  `run.owner-deadline` hours. A second raise with the same kind, build and key is the mailbox's
  duplicate (KICK-dKeptSession-22) and exits 0 printing `owner item — already open · <id>`. A kind
  outside `OWNER_ITEM_KINDS`, a `--recommend` not among the options, and no option are refused, exit
  2, before any post. Observed by AC1, AC4.
- **S2** — Which questions become items: `python owner_items.py ask <kind> <build> [--attended] …`
  runs `handoff.py owner-question --kind <kind> [--attended]` (TOOL-dBoundRoles-11 S5) and raises an
  item through S1 for every answer but `resolve`, so a question `run.on-owner-question` left open, and
  every question raised while the owner attends, is an item; under `best-effort-recorded` an away
  `fork` is the role's to resolve and raises none. `owner-question` can also refuse: a `get` exit 2,
  or no policy kit found, refuses naming the key and the reader's line or the kit
  (TOOL-dBoundRoles-11 S5, `tools/roles/roles_lib.py#resolve_owner_question`), exit 2 with
  `handoff: owner-question: …` on stderr. On its non-zero exit `ask` raises nothing, prints the
  refusal line it read and exits 2. As built the verb answers `resolve`, `park-item`, `park-build`,
  `stop-run` or `owner`, never `choose-ending`, since it passes no `budget_spent`; the reader also
  answers the kind `refusal`, an ordinary item `OWNER_ITEM_KINDS` ships (§8 F5). Observed by AC4.
- **S3** — The loosening rule, `check_loosening(change, flow_change, repo)`: an `approval` loosens
  when its `--change <key>=<value>` names a key whose catalogue row declares `direction =
  "raise-loosens"`, read by running `policy.py get <key> --row`, the flag this unit adds (§8 F4), and the value exceeds the key's value, read by running
  `<sys.executable> <policy kit>/policy.py get <key>` as a bounded subprocess, the policy kit found
  through the inline `resolve_kit_dir` (PLAY-dOrderedCharter-7:202-205, :379-380); a refusal of either
  read, exit 2, reads as a loosening, deny by default. Or it loosens when it is raised with
  `--flow-change`, a change to the build's own flow awaiting approval because `flow.adapt` reads
  `owner-approves`, as the presets `strict` and `guarded` set it (v2:1585). A loosening item's
  recommended option is `decline` whatever `--recommend` said, printed `recommendation — decline ·
  loosens <key or flow>`; an item whose options lack `decline` is refused. Observed by AC1, AC5.
- **S4** — The decision past the deadline, `decide_owner_items(repo, build=None)` and `python
  owner_items.py decide [--build <slug>]`, run at the node tick by `resume-tick.sh` after its worktree
  scan. As built, every post records a `deadline`, the hours `flow.wait-ceiling` reads, and
  `read_mailbox` reads an `open` row past it as `expired`, the asker's `default` its answer
  (`tools/unattended/unattended.sh#write_mail_post`, `#read_mailbox`; KICK-dKeptSession-24 S5), so an
  item stops reading `open` at `flow.wait-ceiling` with its recommended option as the mailbox's answer,
  whatever `run.owner-deadline` says. So the raise posts `run.owner-deadline` as the record's own
  `deadline`, through the per-post deadline asked of dKeptSession, and this step reads an `expired`
  row as past it (§8 F6). As built the word `project` reaches no reader (§8 F9), so S13 makes it one,
  and this step reads, acks and answers as `project` (§8 F8). For each `open` row of `--mail read project` whose
  subject opens `owner item`, it calls
  `check_deadline_passed <ref> <commit> <run.owner-deadline × 3600>` (TOOL-dPlacedRequest-17 S4): rc 1
  and rc 2 leave the item open, so an unsighted item is never decided; rc 0 applies §4 "The silence
  table" under `run.on-owner-silence`, read by a `policy.py get` subprocess as S3 reads, whose refusal,
  exit 2, decides nothing that tick and prints its line. A decision posts `--mail answer`
  (KICK-dKeptSession-25) with the body `decided <option> · witness deadline <utc> ·
  run.on-owner-silence <value>`. A park runs `unattended.sh --park <build>` (`verb_park`,
  `tools/unattended/unattended.sh@cd7be729:12872`), releases the build's lease as a hand-over through `--lease
  release build <build>` (TOOL-dPlacedRequest-16 S1), and posts `--mail ack`, body-less, so the item
  reads `held` and stays unanswered for the owner, the witness `parked at deadline <utc>` carried by
  `verb_park`'s line and S8's push (§8 F7). As built,
  `--mail ack <slug> [<id> ...]` takes ids alone and posts each ack with its subject and an empty body,
  refusing the batch, exit 2, for an id that is no row addressed to `<slug>`
  (`tools/unattended/unattended.sh#write_mail_ack`), and `--mail answer <slug> <id> <body file>`
  answers only a question addressed to `<slug>`, printing `answer — <id> · <state>` and exiting 1 for
  one reading `answered`, `acked` or `expired` (`#write_mail_answer`, KICK-dKeptSession-25). The ack,
  the decision and the owner's answer are all posted as `project`, and S13 lets an acked or expired
  item still take an answer (§8 F8). Observed by
  AC1, AC2, AC5, AC7.
- **S5** — Owner-only kinds. `OWNER_ONLY_KINDS = ("ratification", "owner-write")`: under every value of
  `run.on-owner-silence` such an item is never decided; under `apply-recommendation` it parks its build
  as `remind-then-park` does. Observed by AC7.
- **S6** — The owner's answer, `python owner_items.py answer <id> <option>`, through the terminal proof
  `check_terminal_proof` (TOOL-dDeclaredLoop-2 S5): with it, it posts `--mail answer` with the body
  `owner <option>`; without it, it prints the proposal and posts nothing, exit 2. An option the item
  does not offer is refused. Observed by AC8.
- **S7** — The notification point and channel. `point.notification-adapters` is a `[[point]]` row of
  `tools/runtime/points.toml` (I4): its contract is that each `[[adapter]]` row at it declares `run`,
  an argv taking the item's text on stdin, beside the `grant` TOOL-dWellOiledMachine-17 enforces.
  `notify.channel` (`tools/policy/catalogue.toml@e2b2532a:549`) names `terminal`, which prints the I28 line where
  the raising verb runs, or a registered row. `push_owner_item(item, repo)` runs `secret_scan.py
  payload adapter` (TOOL-dWellOiledMachine-57 S1) over the text first; a refused scan pushes nothing
  and prints its refusal line. Observed by AC3, AC9.
- **S8** — The push rule: `notify.owner-items` (the `[[key]]` row of `tools/policy/catalogue.toml`) read by a `policy.py get`
  subprocess as S3 reads, a refusal, exit 2, taking the catalogue default with its line printed.
  `push-when-away`, the default, pushes each owner item through the channel while
  `check_owner_present(repo)` answers `no`; `turn-end-only` never pushes; `push-items-and-parks` also
  pushes each S4 park while away. `check_owner_present` answers `yes` when an I17 session binding
  (TOOL-dWellOiledMachine-12 S1) with `owner: yes` names a `transcript` file modified within
  `OWNER_PRESENT_SECONDS` (600, the node tick's period). S1 pushes at the raise, and S4 pushes the
  reminder of §4's table. Observed by AC3.
- **S9** — The core-only report: `python owner_items.py channel` prints `notify — <channel> ·
  <owner-items value>`, and when the value pushes and no non-terminal row is registered at the point it
  prints `notify — terminal · push-when-away: no push channel registered at
  point.notification-adapters` and exits 0; S1 and S4 print the same line once per run where a push
  had nowhere to go. No `[[selects]]` row of `tools/loop/loop.toml` (TOOL-dDeclaredLoop-2 S8) names
  `notify.owner-items`, so the core-only preset load never refuses the default. Observed by AC6.
- **S10** — `help/runtime.md` gains an owner-items section: the four keys, the silence table, the
  owner-only kinds, the loosening rule, the answer command and the core-only report. Observed by AC10.
- **S11** — The fixture, `tools/runtime/owner_fixture.py --case <name>`: a bare remote and one clone
  under `%TEMP%` with short names, the unattended kit resolved through `resolve_kit_dir`, a planted
  policy file per case, `run.owner-deadline` planted at `0.0003` hours, a recording channel row at the
  point, and a planted owner binding whose transcript is fresh or stale. It prints the verbs' last lines
  and their exit codes. Observed by AC1 to AC9, AC11, AC12.
- **S12** — `item.life.notify`, the lifecycle's notice to dependents (flow-steps' `[lifecycle]` row
  `life.notify`, "command, idempotent"): `notify_dependents(slug, verb, by)` and `python owner_items.py
  notify-dependents <slug> withdrawn|superseded [--by <slug>]` post one mail of that kind to
  `build:<dependent>` for each build whose README `parents:` front matter names `<slug>`, the subject
  `<slug>` and, for `superseded`, the body `by: <slug>`. The mailbox's duplicate check makes a re-run
  post nothing new; it prints `notify — <slug> · <verb> · <n> dependent(s)`. Observed by AC11.
- **S13** — The mailbox reads the item's recipient (§8 F8). Two edits to
  `tools/unattended/unattended.sh`. `read_mailbox` tests its `who` against the recipient word
  `project` before `check_slug_shape`, so `--mail read project`, `--mail ack project` and `--mail answer
  project` read the rows addressed to `project`, never to `build:project`; a build whose slug is
  `project` reads its own mail as `build:project`. `write_mail_answer` refuses a question reading
  `answered` alone, exit 1 as today, so a question reading `acked`, an item a park held, or `expired`,
  an item past its per-post deadline (§8 F6), takes S4's decision and S6's later answer, and then reads
  `answered`, since `read_mailbox` ranks an answer over an ack. `derive_mail_answer_outcome` is
  unchanged. The posts' own refs, `refs/gov/mail/project/…`, pass `check_slug_shape` as built. The
  `--mail` verbs' section of `tools/unattended/VERBS.template.md`, rendered to
  `memory/guides/UNATTENDED-VERBS.md`, and of `help/loop.md` say both. Observed by AC12.

## 3. Non-goals (OUT)

- No owner item for any particular cause: each producer raises its own and adds its kind to
  `OWNER_ITEM_KINDS` in its own unit; TOOL-dWellOiledMachine-3, -47, -50 and -18 are four of them.
- No `run.on-owner-question` resolution: TOOL-dBoundRoles-11 S5 answers it, and S2 only raises.
- No notification adapter beyond the terminal: a registered channel is an integration's row.
- No `progress —` line or `notify.owner`: KICK-dKeptSession-11's, and progress is never pushed.
- No `owner item —` row in the charter's micro-format fence: the line is a verb's output, and the
  owner's turn-end lines stay KICK-dKeptSession-11's.
- No resumption of a parked build when the owner answers later: the producer reads the answer.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-57` — `scan_payload`, which `push_owner_item` runs under `adapter` before any channel sees the text
- **consumes-from** `TOOL-dWellOiledMachine-12` — `session-bindings`, whose `owner` and `transcript` fields `check_owner_present` reads
- **consumes-from** `TOOL-dWellOiledMachine-20` — `points.toml`, where S7 adds the `point.notification-adapters` row
- **hands-off** `TOOL-dWellOiledMachine-3` — `raise_owner_item`, which the pause past `flow.wait-ceiling` raises as an `owner-write` item, and `notify_dependents`, the `life.notify` step of a withdrawal or supersession
- **hands-off** `TOOL-dWellOiledMachine-47` — `raise_owner_item`, which the hold ceiling, the restarts cap and `invalid-input` raise
- **hands-off** `TOOL-dWellOiledMachine-50` — `raise_owner_item`, which a cycle across builds raises once
- **hands-off** `TOOL-dWellOiledMachine-18` — `raise_owner_item`, which the wait sweep calls for a wait whose declared outcome is an owner item
- **consumes-from** external — KICK-dKeptSession-5's `--mail post`, `--mail read` and `--mail ack`, -22's duplicate check, -24's `--default`, -25's `--mail answer` and -28's `project` recipient
- **consumes-from** external — TOOL-dBoundRoles-11 S5's `owner-question`, TOOL-dPlacedRequest-17 S4's `check_deadline_passed`, -16 S1's hand-over and TOOL-dDeclaredLoop-2 S5's `check_terminal_proof`

## 4. Design

### Evidence

- No owner item exists: `git grep -n "owner item" -- tools` finds no producer, and the only owner hold
  is `run_hold`'s `owner-decision` code (`tools/unattended/unattended.sh@cd7be729:1029`), which waits for a person
  with no deadline.
- The four keys are rows already: `notify.channel` (`tools/policy/catalogue.toml@e2b2532a:549`, an enum of
  `terminal` with `registry = "another registered channel"`), `notify.owner-items` (:555),
  `run.owner-deadline` (:561, `direction = "raise-loosens"`) and `run.on-owner-silence` (:568);
  `run.on-owner-question` (:574) is dBoundRoles'.
- `read_catalogue_row` (`tools/policy/policy.py@53d36877:219`) reads a row's `direction` inside the policy kit,
  and `get`, its one seam to a sibling kit, prints only the value and, under `--explain`, the source and
  reason (`:1330-1360`), so the row's `direction` reaches this unit through the `get --row` flag §8 F4 adds; `check_direction`
  (:307) holds every loop bound and deadline to `raise-loosens` (TOOL-dGroundRules-11), so a raise of
  such a key is the loosening v2:1230 names.
- `verb_park` (`tools/unattended/unattended.sh#verb_park`) prints `already parked, unchanged` on a second park (:12904), so
  a park repeated by a second node changes nothing.

### The item

The question's body, one `key: value` line each, then a blank line and the free text:

```
kind: <a member of OWNER_ITEM_KINDS>
build: <slug>
options: <name>+<name>…
recommended: <name>
loosens: yes | no
change: <key>=<value> | none
attended: yes | no
deadline-hours: <run.owner-deadline at the raise>
```

`OWNER_ITEM_KINDS` ships `fork`, `owner-gate`, `ratification`, `owner-write`, `refusal` and
`approval`, the kinds `owner-question` reads plus an approval of a change: the reader's five kinds,
`tools/roles/roles_lib.py#OWNER_QUESTION_KINDS`, include `refusal` for an `owner`-actor refusal
(TOOL-dBoundRoles-26 S5), an ordinary item the silence table decides (§8 F5). The item's states are the mailbox's
(KICK-dKeptSession-5 S7) read through this unit: `open`, `held` when acked by a park, `answered` with
the owner's answer, and `decided` with an answer whose body opens `decided`. As built the mailbox's
states are `reply`, `answered`, `acked`, `expired` and `open` (`tools/unattended/unattended.sh#read_mailbox`),
and an ack carries no body, so `held` reads as `acked` and `decided` as `answered` with a reply whose
body opens `decided` (§8 F7).

### The silence table

Past `run.owner-deadline`, for an item still `open`:

| `run.on-owner-silence` | An ordinary item | An owner-only kind | A loosening approval |
|---|---|---|---|
| `apply-recommendation` (default) | decided: its recommended option | one reminder through the channel, then park | decided: `decline` |
| `remind-then-park` | one reminder through the channel, then park | the same | the same |
| `wait` | park, no reminder | park, no reminder | park, no reminder |

A park keeps the item unanswered and releases the build's lease, so a later owner answer is still
read. One reminder is the push of S7 with the line `owner item — reminder · <id> · parked at
deadline`, sent whatever `notify.owner-items` says unless its value is `turn-end-only`.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `raise_owner_item` | function | `raise`, none |
| `decide_owner_items` | function | `decide`, none |
| `check_loosening` | function | `check`, OK |
| `check_owner_present` | function | `check`, OK |
| `push_owner_item` | function | `push`, none |
| `notify_dependents` | function | `notify`, none |
| `OWNER_ITEM_KINDS`, `OWNER_ONLY_KINDS` | constants | none |
| `OWNER_PRESENT_SECONDS` | constant | none |
| `raise`, `ask`, `decide`, `answer`, `channel`, `notify-dependents` | `owner_items.py` verbs | none |
| `owner_fixture.py` | fixture script | none |
| `--row` | `policy.py get` flag | none |

### Files touched (estimate)

- `tools/runtime/owner_items.py`: the module and its six verbs
- `tools/runtime/owner_fixture.py`: the fixture
- `tools/runtime/points.toml`: the `point.notification-adapters` row
- `tools/unattended/resume-tick.sh`: one `owner_items.py decide` call per tick
- `tools/policy/policy.py`: `get --row`, printing the matched catalogue row (§8 F4)
- `help/runtime.md`: the owner-items section
- `tools/unattended/unattended.sh`: `read_mailbox`'s recipient word and `write_mail_answer`'s guard (S13)
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`, and
  `help/loop.md`: the `--mail` verbs as S13 leaves them

### Alternatives rejected

- **A new ref namespace for owner items.** It would repeat the mailbox's append-only commits, states,
  sightings and duplicate check, and open a write surface the record door does not cover.
- **Deciding at the raise when the owner is away.** FK-4-1 holds every item until its deadline, and
  an item raised while attended is held the same way.

## 5. Production-readiness checklist

- security — the owner's answer needs the terminal proof; every push is secret-scanned under
  `adapter` first; a loosening is never applied by silence; an owner-only kind is never decided. S13
  widens the mailbox: an `acked` or `expired` question takes one answer, and an `answered` one still
  refuses a second.
- perf / scale — one `--mail read project` and one `check_deadline_passed` per open item per tick.
- error / empty / loading states — an unsighted item is never decided; a channel with no row reports
  and never refuses; a refused scan pushes nothing and says so.
- observability — the I28 line at the raise, the `decided` answer with its witness, the `held` ack.
- risks — an owner who works with no transcript write for ten minutes reads as away and gets a push;
  the cost is one notification. A build whose slug is `project` reads its mail only as `build:project`.
- testing — the fixture cases under AC1 to AC9 and the arm in §7.
- migration — none: no item exists to migrate, and the four rows are already catalogued.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

Each case runs `python owner_fixture.py --case <name>` in a scratch clone, never against this
repository's mailbox.

- **AC1** — When `--case loosening-silent` raises an `approval` with `--change runtime.act-ceiling=3`
  recommending `apply`, the raise prints `recommendation — decline · loosens runtime.act-ceiling`, and
  `owner_items.py decide` past the deadline posts an answer reading `decided decline · witness deadline`.
  Red when: the planted silent loosening is decided `apply`, or decided before its deadline.
- **AC2** — When `--case silence-<value>` runs a silent `fork` item past its deadline under each value
  of `run.on-owner-silence`: `apply-recommendation` answers `decided <recommended>`; `remind-then-park`
  records exactly one push of the reminder, a `held` ack and a `released` build lease; `wait` records
  the ack and the release and no push. A second `decide` changes nothing.
  Red when: any value decides differently, a second reminder is pushed, or the lease is still held.
- **AC3** — When `--case push-<value>` raises an item under each value of `notify.owner-items` with
  the owner binding's transcript stale, `push-when-away` and `push-items-and-parks` push it once and
  `turn-end-only` pushes nothing; with the transcript fresh, none pushes; under `push-items-and-parks`
  the park is pushed too.
  Red when: a planted silent owner receives no push under `push-when-away`, or a present owner does.
- **AC4** — When `--case question-<value>` asks a `fork` under each value of `run.on-owner-question`,
  away, `best-effort-recorded` raises no item and the other three raise one; asked `--attended`, every
  value raises one, and `decide` before its deadline leaves it `open`.
  With the policy kit hidden from the roles kit's `resolve_kit_dir`, `ask` prints `owner-question`'s
  refusal line, exits 2 and posts nothing.
  Red when: an attended item is decided before its deadline, `best-effort-recorded` raises one, or a
  refused `owner-question` raises an item.
- **AC5** — When `--case guarded-approval` plants `preset = "guarded"`, whose `flow.adapt` cell is read
  from KICK-dKeptSession-1's preset store, and leaves an `owner-approves` `approval` raised with `--flow-change`
  unanswered past its deadline, the answer reads `decided decline`.
  Red when: the approval is applied.
- **AC6** — When `--case core-only` runs `owner_items.py channel` with no channel row registered, it
  prints `push-when-away: no push channel` and exits 0, and `python presets.py load standard`, the
  preset store's loader (KICK-dKeptSession-1 S4), exits 0 in the fixture.
  Red when: a `[[selects]]` row naming `notify.owner-items` is planted and the load refuses.
- **AC7** — When `--case owner-only` leaves a `ratification` item silent past its deadline under
  `apply-recommendation`, one reminder is pushed and the build is parked with its lease released, and
  no answer carries `decided`.
  Red when: the ratification is decided for the owner.
- **AC8** — When `--case answer-no-tty` runs `owner_items.py answer <id> fix` with standard error
  redirected, it exits 2 printing the proposal and the item stays `open`.
  Red when: an answer is posted without the terminal proof.
- **AC9** — When `--case push-token` raises an item whose text carries a planted token shape with the
  owner away, the channel row records no push and the run prints the `scan — refused · adapter` line.
  Red when: the planted token reaches the recording channel.
- **AC10** — When `grep -n "run.on-owner-silence" runtime.md` runs over the help page, it names the
  section, and the page names `notify.owner-items`, `notify.channel`, `run.owner-deadline` and the
  `answer` command.
  Red when: any of the four keys or the command is absent.
- **AC11** — When `--case notify-dependents` runs `owner_items.py notify-dependents fx superseded --by
  fy` twice over two builds whose README `parents:` names `fx`, each dependent's mailbox holds exactly
  one `superseded` message naming `fy`.
  Red when: a dependent gets no notice, or two.
- **AC12** — When `--case project-recipient` raises a `fork` item, `unattended.sh --mail read project
  --open` prints its row, `--mail ack project <id>` posts and the row reads `acked`, `--mail answer
  project <id> <body file>` then exits 0 and the row reads `answered`, and a second answer prints
  `answer — <id> · answered` and exits 1; a second item left past its planted deadline reads `expired`
  and takes an answer the same way.
  Red when: `--mail read project` prints no row addressed to `project`, an acked or expired item
  refuses an answer, or an answered one takes a second.

## 7. Gates

`unattended kit gate` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `runtime selftest` · `runtime points registry`

The broad guards `{prefix}/` and `{prefix}/lib/` leave the line by the checker's floor. The unattended
kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/owner_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC11 AC12 · each planted case staged against an `owner_items.py` whose silence table always applies the recommendation and whose push ignores presence, and against the base mailbox, which reads `project` as `build:project` and refuses an answer to an acked or expired question · none

## 8. Open questions

- **F1 — Where does an owner item live?** (a) A mailbox `question` to `project`, its states, sightings
  and duplicate check the mailbox's; (b) a new `refs/gov/owner-items/` namespace; (c) a record file in
  the build folder. (b) repeats the mailbox and opens a write surface the door does not cover, and (c)
  has no first sighting for `check_deadline_passed`. Rung 3, I28's own spelling, with the recipient
  `project` because KICK-dKeptSession-28's grammar has no owner form. RESOLVED (agent, 2026-10-26,
  delegated): (a). widens: none · relaxes: none
- **F2 — How is "no owner session is open" read?** (a) An I17 binding with `owner: yes` whose
  transcript moved within the node tick's period; (b) a SessionEnd pack writing an end stamp; (c) the
  `attendance` value. (b) never fires on a killed session, so a crashed owner reads present for ever,
  and (c) says how the owner wants to be met, not whether a session is open. Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — How is a park kept from repeating at every tick?** (a) An `ack` posted with the park, so the
  item reads `held` and stays unanswered; (b) a node-local reminder ledger. (b) lets a second node
  remind again. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — Through which surface does `check_loosening` read a catalogue row's `direction`?** The one
  matcher is `read_catalogue_row` (`tools/policy/policy.py@53d36877:219-223`, "the module's one key-to-row
  matcher"), and `get` prints the value and, under `--explain`, `policy: <key> · <source> · <reason>`
  alone (`:1333-1336`, `:1358-1359`). Options: (a) this unit adds `--row` to `policy.py get`, printing
  the matched catalogue row as one line of sorted JSON, run by S3 as a subprocess, as
  TOOL-dWellOiledMachine-43 S9 edits the same file; (b) an ask to dGroundRules for that flag, a CLOSED
  build whose `get` is TOOL-dGroundRules-2 S7's; (c) `owner_items.py` reads `catalogue.toml` as TOML
  data through the inline `resolve_kit_dir`, matching a key's exact `name` and reading a key with no
  exact row as a loosening, a second matcher beside the one the policy kit keeps; (d) a declared `requires_if` row on
  `tools/runtime/kit.toml` naming `policy`, importing `read_catalogue_row`, against
  PLAY-dOrderedCharter-7:379-380, which makes `get` "the one seam a sibling kit may reach". (a) keeps
  one matcher behind the one seam and waits on no build. Recommendation (a).
  RESOLVED (owner, 2026-10-29): (a) this unit adds `policy.py get --row`, `tools/policy/policy.py`
  joining Files touched. widens: none · relaxes: none
- **F5 — Is `refusal` an owner-item kind?** As built `owner-question` reads five kinds, `refusal`
  among them for an `owner`-actor refusal (`tools/roles/roles_lib.py#OWNER_QUESTION_KINDS`, added by
  TOOL-dBoundRoles-26 S5), and §4 "The item" ships `OWNER_ITEM_KINDS` without it, so `ask refusal`
  is refused, exit 2. Options: (a) `OWNER_ITEM_KINDS` gains `refusal`, an ordinary item the silence
  table decides; (b) it stays out: the refusal's route is TOOL-dBoundRoles-26's `route-refusal`, and
  §3's first non-goal leaves a producer to add its kind in its own unit; (c) `refusal` joins
  `OWNER_ONLY_KINDS`, never decided by silence. Recommendation (a): S2 raises an item for every
  answer but `resolve`, and a kind the reader answers that `ask` refuses leaves that question with no
  deadline, the gap §1 closes, while its producer, TOOL-dBoundRoles-26, has landed with no unit left to
  add it. Open for the owner. RESOLVED (agent, 2026-12-04, delegated): (a), rung 3, (b) leaves a
  question `run.on-owner-question` left open with no item, against the carried clause; (c) holds from
  silence a kind `tools/roles/roles_lib.py#resolve_owner_question` groups with `fork`; (a) ships every
  kind the reader answers, as the other four ship. widens: none · relaxes: none
- **F6 — How do S4 and S5 meet the mailbox's own expiry?** As built a question's `deadline` is
  `flow.wait-ceiling`'s hours (72 by default) and `read_mailbox` reads it `expired` past them, its
  `default`, the recommended option, its answer (`tools/unattended/unattended.sh#write_mail_post`,
  `#read_mailbox`); S4 reads `open` rows alone, so an item outliving `flow.wait-ceiling` is never
  decided by this unit and reads as defaulted, an owner-only kind included. Options: (a) S4 reads
  `open` and `expired` rows alike and the item's deadline is the earlier of `run.owner-deadline` and
  `flow.wait-ceiling`, the raise printing when the mailbox's is the earlier; (b) an ask to
  dKeptSession for a per-post deadline, the raise posting `run.owner-deadline` as the record's
  `deadline`, and S4 reading `expired` rows as past it; (c) leave S4 on `open` rows and document an
  item outliving `flow.wait-ceiling` as decided by the mailbox's default. Recommendation (b): one
  deadline per item, the key the owner sets, where (a) caps that key silently and (c) decides an
  owner-only kind by silence, against S5. Open for the owner; an ask it needs is the main loop's to
  file. RESOLVED (agent, 2026-12-04, delegated): (b), rung 3, (c) fails AC7 and (a) the carried
  clause's "each carrying `run.owner-deadline`" where `flow.wait-ceiling` is shorter; (b) alone
  survives, its deadline the clause's. grants: PLAY-dClosedLoop-3 the mailbox's post takes a per-post
  `deadline`, asked of dKeptSession by the main loop. widens: none · relaxes: none
- **F7 — Where does a park's witness live, and how do the item's states map onto the mailbox's?**
  This names F3, resolved (agent, 2026-10-26) to an ack with the body `held · parked at deadline
  <utc>`: as built an ack takes ids alone and carries an empty body
  (`tools/unattended/unattended.sh#write_mail_ack`, KICK-dKeptSession-62 to -64), and the mailbox's
  states are `reply`, `answered`, `acked`, `expired` and `open`. Options: (a) keep F3's ack, body-less,
  `held` read as `acked` and `decided` as `answered` with a reply whose body opens `decided`, the
  witness `parked at deadline <utc>` carried by the park's own outputs, `verb_park`'s line and S8's
  push; (b) an ask to dKeptSession for an ack body, restoring F3's premise; (c) the park writes its
  witness to a build-folder record beside the ack. Recommendation (a): it keeps F3's purpose, one ack
  that stops the park repeating at a second node, with no ask and no new record. RESOLVED (agent,
  2026-12-04, delegated): (a), rung 3, none fails a criterion; (c) opens a write F1 refused, and (b)
  leaves an ask open where (a) has none; the ack's slug stays F8's. widens: none · relaxes: none
- **F8 — As which `<slug>` are an item's ack, decision and owner answer posted, and how is an acked
  or expired item still answered?** As built both verbs read the rows addressed to the `<slug>` they
  take, and `--mail answer` refuses a question reading `answered`, `acked` or `expired`, exit 1
  (`tools/unattended/unattended.sh#write_mail_answer`), so an item the park acked or the mailbox
  expired cannot take S6's later owner answer, which §4 "The silence table" says is still read.
  Options: (a) both are posted as `project`, the word the item is addressed to, and a park posts no
  ack, its repeat stopped by `verb_park`'s `already parked, unchanged`, so the item stays open for the
  owner, at the cost of F3's guard against a second node's reminder; (b) both are posted as `project`, and
  an ask to dKeptSession lets `--mail answer` answer an `acked` or `expired` row, an owner's answer
  superseding a park's ack or a mailbox default; (c) the owner's later answer is a new item raised by
  `answer`, answering the old one by reference; (d) this unit's S13 makes `read_mailbox` test the
  recipient word `project` before the slug shape and `write_mail_answer` refuse `answered` alone, all
  three posted as `project`. Re-read at HEAD under F9's answer: `read_mailbox` turns a slug-shaped
  `who` into `build:<who>` before it asks `check_mail_recipient`
  (`tools/unattended/unattended.sh#read_mailbox`), so (a) and (b) fail AC1's answer and AC2's ack and
  (c) has no slug that reads the item (veto 1); and under F6's per-post deadline an item past it reads
  `expired`, so S4's own decision needs the answer guard (d) moves. (d) meets every criterion, keeps
  F3's ack and S6's later answer, and leaves the parked item open to the owner's answer as the carried
  clause's park leaves it; it changes the landed mailbox verbs of KICK-dKeptSession-25 and -28, a public
  surface none of this build's `[chain]` clauses names (veto 2 outside the grant). Rung 6 does not
  reach it: the bounds (a) to (c) fail are AC1 and AC2, the carried clause's decided and parked cases,
  the strongest tier, and relaxing no weaker bound makes `project` readable. Recommendation (d).
  RESOLVED (agent, 2026-12-04, delegated): (d), rung 5, ruling ER:388, the one option passing veto 1,
  failing only veto 2 outside the grant; S4 and S13 carry it. widens: the mailbox's `read_mailbox`
  reads the word `project` as its recipient before the slug shape, and `write_mail_answer` takes an
  answer to an `acked` or `expired` question · relaxes: none
  options: (d) · pick: (d) · admitted-by: principle.p18
- **F9 — Does the word `project` reach the `project` recipient? UNKNOWN UNTIL BUILT; the build run
  settles it before this unit is dispatched.** `project` is a legal recipient for a post
  (`tools/unattended/unattended.sh#check_mail_recipient`), but `read_mailbox` tests `check_slug_shape`
  first and reads a slug-shaped word as `build:<who>`, and `write_mail_ack`'s `sent` read refuses a
  word that is no slug. The slug grammar is the repository's policy, so the build run shows
  `--mail read project`, `--mail answer project` and `--mail ack project` reach the rows addressed to
  `project` under gov's slug grammar and a default adopter's. RESOLVED (agent, 2026-12-04,
  delegated): no, rung 2, `BUILD_SLUG_RE` of `tools/memory-tree/id_grammar.py#derive_slug_grammar`
  over gov's tree, and the default adopter's legacy class `[a-z][A-Za-z]{2,}`, both match `project`,
  so `read_mailbox` reads it as `build:project` and the three verbs never reach a row addressed to
  `project`; a grammar refusing the word would have answered yes. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · S2 · S3 · S4 · S8 · §4 Evidence · AC4 · §8 F4 · §10 · re-grounded on the
  cross-check record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 122 and 123:
  a refused `owner-question` raises nothing and `ask` exits 2; the run keys are read by `policy.py get`
  subprocesses, and the row's `direction` through F4.
- rev-3 · 2026-10-29 · §8 F4 RESOLVED (owner) to (a), as it recommends: this unit adds `policy.py get --row`. S3, §4 Evidence, Inventory and Files touched moved: S3 and the Evidence read the row through the added flag, which joins Inventory and Files touched. Source: the owner-forks brief `2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer`.
- rev-4 · 2026-12-03 · §2 S2, S4 · §4 The item · §6 · §8 F5 to F9 · S2 re-cited to TOOL-dBoundRoles-11
  S5 and `resolve_owner_question`; S2, S4 and The item state the mailbox as built: the reader's five
  kinds, the expiry at `flow.wait-ceiling`, the body-less id-only ack, the answer's refusal of an acked
  or expired row and the five states; AC10 moved before AC11, every label kept; forks F5 (`refusal` as a
  kind), F6 (the mailbox expiry), F7 (the park's witness, naming F3) and F8 (the slug and a late answer)
  opened for the owner, and F9 (`project` as a word) added for the build run, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 54, 55, 56, 57, 58.
- rev-5 · 2026-12-04 · §2 S2, S4 · §4 The item · §8 F5 to F9 · F5 to (a), F6 to (b) grant-lifted, F7 to (a), F9 by its probe, all agent, delegated; F8 parked, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-6 · 2026-12-04 · §2 S4, S11, S13 (added) · §4 Files touched · §5 · §6 AC12 (added) · §7 · §8 F8 · §10 · F8 resolved (d) under rung 5: the mailbox reads `project` as its recipient and answers an acked or expired item, built by this unit, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-32-rung-sweep-brief.
- rev-7 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-8 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/owner_items.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are the mailbox (KICK-dKeptSession-5 S5 to S8, -22, -24, -25), which holds every
item, its states and its duplicate check; TOOL-dBoundRoles-11 S5's `owner-question`, which decides
which questions become items; `check_deadline_passed` (TOOL-dPlacedRequest-17 S4), the one deadline
judgment; `verb_park` (`tools/unattended/unattended.sh@cd7be729:12872`) and the hand-over release
(TOOL-dPlacedRequest-16 S1); the mailbox's own reader and answer guard, `read_mailbox` and
`write_mail_answer` (`tools/unattended/unattended.sh`), which S13 extends in place rather than beside
them; the policy kit's `get` and `read_catalogue_row`
(`tools/policy/policy.py@53d36877:219`), through §8 F4, for the loosening
direction; and TOOL-dWellOiledMachine-57's `scan_payload`. The probe `python
tools/codebase-map/reuse_lookup.py "raise an owner item with a deadline and push it to the owner when
away"` ranked `owners_of`, `build_owner_positions` and `write_claim_push_lock` by name stem only; none
holds a question, a deadline or a channel, so no existing seam fits the push channel, which this unit
adds as a point. Scout B's row cites `park` at `tools/unattended/unattended.sh#verb_park`, which holds at this base.

Recall terms used: `python tools/memory-recall/query.py "what happens to an owner question when the
owner stays silent past its deadline" --terms "owner item deadline silence recommendation park remind
notify channel push away loosening decline"`
````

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

### framing:population

Unit TOOL-dWellOiledMachine-48 alone.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Use the brief as the rev-9 mandate. F6 stays resolved to (b): only the builder of the per-post deadline changes.

### framing:no-stop

The job is complete when spec 48 holds every edit under brief:items at rev-9, dated 2026-12-15 and still INPROGRESS, with its §9 revision line citing the brief. The three checks under brief:acceptance must also pass. Until both hold, keep going.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-48-2-spec-writer.md]
