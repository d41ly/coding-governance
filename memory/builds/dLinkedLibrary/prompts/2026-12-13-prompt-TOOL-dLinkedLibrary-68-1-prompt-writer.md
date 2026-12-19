**Serves:** log TOOL-dLinkedLibrary-68
**Caused-by:** TOOL-dLinkedLibrary-68

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-68

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-68 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-1-prompt-writer.md role-sha=05124eca6a8e task-sha=71435721d6aa -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-68`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:0b622c3db321 class=witnessed -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-68`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-68.md` (rev-2) at the run branch's
head `4f7382255`. The unit re-points unit 59's `log-diff` onto the row grammar, and unit 59 is retired, so the
expected arm is retirement as WONTDO, recorded in section 8, as unit 57 was. Keep it `DEFERRED` at rev-3 only if a
row stands without `log-diff`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
- **R1 — unit 59 is WONTDO.** `TOOL-dLinkedLibrary-59` retired at rev-3 (`3459c2c0e`) by its section 8 F2: unit
  52's AC4 already reads the decision log's rotation and was observed at `b2bd268da`, so `log-diff`,
  `derive_log_departures` and the `log-diff` plant are never built. Read spec 59 rev-3 and say, row by row, whether
  any row of this unit holds without them.
- **R2 — the Edges.** Spec 59 rev-3 kept its hands-off bullet to this unit; name in the return whether that mirror
  moves, and do not edit spec 59.
- The spec format's checks apply as for any revision; a choice the items leave open is a fork in section 8, resolved
  under the delegated mandate, its mark `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 and R2 and this brief in the section 9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
- Unit 68 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-68` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md@25339e9deb05 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 68, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-68.md@a120f49e11a0 class=claimed -->

```
# TOOL-dLinkedLibrary-68 — `log-diff` reads the decision log's rows and archives through the kit's row grammar

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 29 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-68-deviation-681.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-68-deviation-681.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-74 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 18 at HIGH**, report item **H3**. No other id shares the item. Item M3 (ids 4 and 38) is the
same defect at medium, batched in `TOOL-dLinkedLibrary-74`.

`TOOL-dLinkedLibrary-59` S1 and its §4 table class a removed line `rotated` only when it is "a row `<id>
· …`" whose bytes sit in the literal archive `memory/archive/DECISIONS.<date>.md`. At base 213 lines (PINNED) of
`memory/DECISIONS.md` open `- `, and 72 of them are bold-led, `- **<id>** —` or `- **<id>** -`; the
literal also drops the same-day suffix (`DECISIONS.2026-08-17b.md`) that check 10 admits. Every bold row
`TOOL-dLinkedLibrary-1` S8 rotates then reads `departure`, so 59's AC1 is red on a correct build, and a
builder chasing it restores rotated rows and undoes unit 1. `tools/memory-tree/row_grammar.py` already
exports the row regex and the rotated-archive name.

This unit re-points `derive_log_departures` onto those two readers and plants the bold, suffixed case.
It repairs `TOOL-dLinkedLibrary-59` and builds one step after it (order 29).

## 2. Scope (IN)

- **S1** — The row. `derive_log_departures` (`tools/memory-tree/decision_rubric.py`, 59 S1) reads the id
  of each line the diff shows at base and not now with `row_grammar.derive_row_re(conf)`, `conf` from `row_grammar.load_conf(root)`, so a
  line is a row in either spelling the log holds, and classes it `rotated` on the conditions 59 S1 states.
  No row or id pattern is written in `decision_rubric.py`. Observed by AC1 and AC2.
- **S2** — The archives. The rotated population is every file of the memory root's archive directory
  whose name `row_grammar.build_rotated_re(conf)` matches and whose stem is `DECISIONS`, same-day suffix
  included; the literal `DECISIONS.<date>.md` is not spelled. Observed by AC2.
- **S3** — The plant. The `log-diff` case of `decision_rubric.py --fixture --plant` (59 AC2) gains a tip
  that rotates a `- **<id>** — …` row into a `DECISIONS.<date>b.md` archive with the routing record naming
  the id, and that tip reads `rotated` with 0 departures. Observed by AC2.

## 3. Non-goals (OUT)

- S2's order check, the docstring's classes and the real-tree count: `TOOL-dLinkedLibrary-74`'s items for
  ids 4 and 38.
- The `note` class and the verb's output and exits: `TOOL-dLinkedLibrary-59` S1 and S3, unchanged.
- `row_grammar.py`: read, never edited.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-59` — S1's `derive_log_departures`, its §4 table and AC2's `log-diff` plant, which S1 and S2 re-point onto the row grammar and S3 widens (id 18)
- **hands-off** `TOOL-dLinkedLibrary-74` — the classification's `derive_row_re` read, which unit 74 extends to 59's order check (id 4 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-80` — the row-grammar read of `derive_log_departures` and the `log-diff` plant, which unit 80 completes (ids 24, 39 of the spec audit of units 65 to 74)

## 4. Design

### Evidence

- `tools/memory-tree/row_grammar.py@d7b2630c:204-212`: `derive_row_re(conf)`, "the ONE row regex: a dash,
  optional emphasis, then an id of this tree's families", its selftest counting copies of the literal.
- `tools/memory-tree/row_grammar.py@d7b2630c:225-240`: `build_rotated_re(conf)`, one fullmatch over `<STEM>.<iso
  date><suffix>.md`, the suffix a same-day disambiguator.
- `tools/memory-tree/row_grammar.py@d7b2630c:141`: `load_conf(root)`, which refuses an absent conf rather than
  defaulting.
- `memory/DECISIONS.md` at base: 213 lines (PINNED) opening `- `, 141 in the `<id> · ` form and 72 bold-led
  (figure PINNED, counted at `5fede642` with `grep -c '^- \*\*'` and `grep -c '^- [A-Z]'`).

### Files touched (estimate)

- `tools/memory-tree/decision_rubric.py`: S1 to S3

### Alternatives rejected

- **Widening 59's own predicate to admit emphasis.** It is a second row regex, the copy
  `derive_row_re`'s selftest counts against.
- **Matching archives by `startswith("DECISIONS.")`.** The shape `build_rotated_re`'s comment records
  as admitting a date anywhere after the stem, refused by check 10.

## 5. Production-readiness checklist

- security — read-only, as 59 priced.
- perf / scale — one compiled regex and one directory listing.
- error / empty / loading states — an absent conf raises from `load_conf` and the verb exits 2 naming it,
  59 S3's argument refusal.
- observability — unchanged from 59.
- risks — a row in a spelling the row grammar refuses is a departure, the safe side.
- testing — AC2's plant.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `grep -n 'derive_row_re\|build_rotated_re'` runs over `decision_rubric.py` (its path in
  Files touched) at this pass's tip, it prints a call of each, and no `re.compile` line of the module
  spells a family id or a `DECISIONS` archive name.
  Red when: the module keeps its own row or archive predicate beside the row grammar's.
- **AC2** — When `python decision_rubric.py --fixture --plant log-diff` runs, the tip rotating a bold row
  into a `b`-suffixed archive reads `rotated`, and the output's line for that tip reads `0 departure(s)`.
  Red when: a bold row or a same-day archive reads `departure`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/decision_rubric.py · covers AC2 · the bold-row, `b`-suffixed tip of the `log-diff` plant, the failing case staged by 59's middot-only predicate · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 1 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 18 (HIGH, item
  H3).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-80, promoted from the spec
  audit of units 65 to 74; nothing else moved.

## 10. Reuse audit

The seams extended are `row_grammar.derive_row_re` and `row_grammar.build_rotated_re`
(`tools/memory-tree/row_grammar.py@d7b2630c:204`, :237), the one row regex and the one rotated-archive name the
hygiene checks already share. `python tools/codebase-map/reuse_lookup.py "match a decision log row id
with optional emphasis"` ranked `rows`, `row`, `extract_row`, `match_expr` and `read_id_list`; it missed
both seams, found by reading `row_grammar.py`, and the miss is recorded here as M5 asks.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
```

### task:reuse

<!-- gov:fact key=cmd:b15231c4d6f7:490983cc4034 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-68

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@4a23a24aaf12 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:4881879cfbe5:490983cc4034 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-68

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-1-prompt-writer.md]
