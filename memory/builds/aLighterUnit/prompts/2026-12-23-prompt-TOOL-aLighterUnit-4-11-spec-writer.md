**Serves:** log TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

# gov-spec-writer handoff — TOOL-aLighterUnit-4

<!-- gov:handoff role=gov-spec-writer build=aLighterUnit unit=TOOL-aLighterUnit-4 item=- path=memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-4-11-spec-writer.md role-sha=53e72699b838 task-sha=291bd90c64b2 -->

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

Return one JSON object with these fields, in order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text).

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
[memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-4-11-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aLighterUnit`, unit `TOOL-aLighterUnit-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

FOLD: five deviation records of the fix pass 0f5725b109 go into the four specs of this build, and one header verb changes in spec 4. Rewrite by hand only the sentences the records name, the smallest edit that makes each spec true of that commit. No code, and no file beyond the four specs.

Framed by: memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-4-10-prompt-writer.md task-sha=037956461cfa

### brief:prompt

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-22, after the review aCountedHours. The session that holds that conversation gave this build its four asks.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
Four changes to how a build is run, so that a unit pays for one spec when it is due and for at most two commits. The first two
carry out owner rulings of 2026-12-22. The rows named below are in
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
They share the method text, so they build in this order, one after another.

1. **TOOL-aLighterUnit-1, order 1, Tier-2, closes TOOL-aCountedHours-17** (rows 15 and 47, RULED). A repair of a just-built unit,
   or a closing-review finding below a blocker, is a fix pass with a short record and no spec. A blocker still gets a unit.
   Scope that lands on main later joins a later build. The charter's `[spec]` practice and
   `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` say the same thing, and so does every
   other live text that states what becomes of a finding.
2. **TOOL-aLighterUnit-2, order 2, Tier-2, closes TOOL-aCountedHours-16** (row 14, RULED). Only units whose parents are built or
   being built are specced in full. A later unit keeps a short scope. The method and the harness follow it.
3. **TOOL-aLighterUnit-3, order 3, Tier-2, closes TOOL-aCountedHours-6** (row 3). One records commit per unit. The method, the
   verbs and the harness ask for at most two commits a unit outside its fix passes, and no gate forces a third.
4. **TOOL-aLighterUnit-4, order 4, Tier-2, closes TOOL-aCountedHours-20** (rows 25, 26, 27 and 36, the text part). One line in
   each role's Return section says that the answer is JSON. One co-author line everywhere. The status change the write guard
   refuses leaves the builder prompt. The kickoff note names the worktree route the harness uses. Each is checked against the
   tree first, because aCountedHours changed some of these texts this week, and a text already right is left alone.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
- Each unit's ask in `memory/builds/aCountedHours/BACKLOG.md` states its own observable end, and each is met.
- 1: a search of the live texts finds none that orders a unit or a spec for a finding below a blocker, or for a repair of a
  just-built unit.
- 2: over a fixture roster, the harness orders a spec for a unit whose parents are built or being built, orders none for a
  later unit, and still hands out the units that are ready.
- 3: every commit the texts order for one unit is listed, with the gate that needs it, and the list has two entries.
- 4: each corrected text is shown before and after, and each claim that a text was already right names the line.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
The legs over the files each unit touches run after each unit. The full bar runs once, at the end.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md@ce349b72fc64 class=claimed -->

```
- Reopening either ruling.
- `--check-specs` naming forked and deferred specs, which fix-driver builds, and `check-spec-tokens.py --help`, which
  fix-text-checks builds. The spec of unit 4 says that both are left to them.
- A new policy key, a new gate or a new record kind, unless a ruling cannot be carried out without one.
- The commits a fix pass makes, and the commits a landing makes.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md@5807d7c8e82c class=claimed -->

```
Handed by reference, not copied: read memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:cf7f0fc91ee4:48e1813b28b3 class=witnessed -->

```
not searched — no reuse scout record of aLighterUnit names TOOL-aLighterUnit-4

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/d72dccf9-e020-46a7-81f4-fc8787fe16ab.md; it is neither copied nor pinned here.
```

### card:route

build aLighterUnit · unit TOOL-aLighterUnit-4 · spec memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md

### framing:open

- memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-4-deviation-15.md
- memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-4-deviation-16.md
- memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-4-deviation-17.md
- memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-4-deviation-18.md
- memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-4-deviation-19.md
- memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md
- memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-2.md
- memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-3.md
- memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-1.md
- memory/builds/aLighterUnit/reviews/2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md
- tools/memory-tree/build_records.py#write_spec_fold

### framing:population

- spec TOOL-aLighterUnit-1: deviation 17, section 4, to rev-3
- spec TOOL-aLighterUnit-2: deviation 15, section 4, to rev-3
- spec TOOL-aLighterUnit-3: deviation 16, section 4, to rev-3
- spec TOOL-aLighterUnit-4: deviations 18 and 19, sections 4 and 7, to rev-4, and the verb change

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

- The work order hands the spec of unit 4 alone; the driver gives you all four, one writer for all.
- Each spec takes one rev bump in its header and one section 9 line naming its records by file stem.
- Spec 4: the header's `closes TOOL-aCountedHours-20` becomes `advances TOOL-aCountedHours-20`, and any sentence there saying the unit closes the ask says it advances it. Its section 9 line names M8 too: finding M8 of the review, two items of that ask stay with other sessions.
- Criteria stay as they are unless a record says one is false.
- Leave every status word alone: specs 1 to 3 read CLOSED, spec 4 reads INPROGRESS, and the main loop closes it after this fold.
- Do not commit, re-render indexes or touch the acceptance ledger.
- A figure beside a unit word carries PINNED or DERIVED on its own line; `python tools/playbook/writing_practice.py check` must read 0 red.
- Then run `python tools/memory-tree/build_records.py fold` on the five records; exit 3, already folded, is the wanted end.
- Read in that verb's code: it looks up one spec by the unit in the file names, so spec 4 for all five. It exits 3 only when spec 4's section 9 names all five stems, and exits 2 when it names some. So 15, 16 and 17 need naming there too, beside the lines in specs 2, 3 and 1.

### framing:no-stop

All four specs carry their records' After, their rev bump and their section 9 line, spec 4 reads advances, and both commands have run. The summary gives the lines changed and both exit codes.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aLighterUnit/prompts/2026-12-23-prompt-TOOL-aLighterUnit-4-11-spec-writer.md]
