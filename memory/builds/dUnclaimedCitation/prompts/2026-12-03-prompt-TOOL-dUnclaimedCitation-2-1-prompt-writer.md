**Serves:** log TOOL-dUnclaimedCitation-2
**Caused-by:** TOOL-dUnclaimedCitation-2

# gov-prompt-writer handoff — TOOL-dUnclaimedCitation-2

<!-- gov:handoff role=gov-prompt-writer build=dUnclaimedCitation unit=TOOL-dUnclaimedCitation-2 item=- path=memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-1-prompt-writer.md role-sha=05124eca6a8e task-sha=85ae0ce1d3b1 -->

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
- build: dUnclaimedCitation
- unit: TOOL-dUnclaimedCitation-1 · spec memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md
- brief: memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dUnclaimedCitation`, unit `TOOL-dUnclaimedCitation-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:98502d2b2ba4 class=claimed -->

Write the Tier-2 spec TOOL-dUnclaimedCitation-2 into its scaffold (20 fill slots, untracked on disk). It closes the four items of the closing diff review of TOOL-dUnclaimedCitation-1 (memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md, ## Items), each with its left-shift gate: (1) record_kinds.check_row denies claims on every row but the citation kinds, today log, with a record-kinds plant such as claims-on-spec seen red first; (2) for each AC6 arm of the corpus-ids self-test, a declared staged break that reaches its path in corpus_ids.read_claim_homes (no-column: absent claims read as own-slug; no-registry: the prompts glob returned on the no-row path; unreadable: the same glob returned on the parse-error path; no-registry note: a note returned on the no-row path; the main loop has already read each red by probe at ec543e4b9); (3) every non-gating walk note, the unreadable-registry note and the older unarmed-asks note, opts out of add_offender_keys 13-16 (the advisory prefix filter in check-memory-hygiene.sh), with an --offenders arm on the unreadable fixture, and the self-test and HYGIENE text quoting the notes kept in step; (4) the kit README admitted-columns sentence and the record_kinds.py module docstring name claims, own-slug and the absent case, with a parity arm against LATER_COLUMNS. TOOL-dUnclaimedCitation-1 is CLOSED and frozen: do not edit its spec. Name every leg the files touched trip (python tools/check-spec-tokens.py --list) and the acceptance ledger and symbols.json in Files touched, as -1 rev-2 learned. Out of scope: the anchor grammar, defs, checks 14 and 15, any dispatched record, a records check for seen-red arm labels.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:813bc6bd1f45 class=witnessed -->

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
- build: dUnclaimedCitation
- unit: TOOL-dUnclaimedCitation-1 · spec memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md
- brief: memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dUnclaimedCitation`, unit `TOOL-dUnclaimedCitation-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
> Build -2 here now (Recommended)

— the owner, 2026-12-03, answering how the promoted unit should run, after the closing diff review of
TOOL-dUnclaimedCitation-1 read CLEAN WITH FIXES.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
The closing diff review of TOOL-dUnclaimedCitation-1, round 1
(`memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md`),
confirmed six findings in four items: no blocker or high, three medium and three low. The build method
promotes every one into ONE unit (`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`, "At a DIFF exit"). This is that unit. It closes all
four items in the memory-tree kit, and each item's left-shift gate is part of the unit. TOOL-dUnclaimedCitation-1's
spec is CLOSED and stays frozen; this unit is its correction on top.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
1. Review item 1 (MEDIUM): `record_kinds.check_row` admits `claims` on any registry row, so
   `claims = "own-slug"` on the `spec` row reads green and switches check 13's collision grading off
   for spec records. Deny by default: `claims` is admitted only on the kinds where a foreign anchor is a
   citation, today the `log` row, and `check_row` reds it on any other row with one line naming the
   row. A record-kinds plant (for example `claims-on-spec`) is seen red before the fix lands.
2. Review item 2 (MEDIUM): TOOL-dUnclaimedCitation-1's AC6 `New arm:` line names one break, an absent
   `claims` read as `own-slug`, for three arms, and that break cannot reach the no-registry or
   unreadable-registry paths of `corpus_ids.read_claim_homes`. This unit's spec declares, for each AC6
   arm of the corpus-ids self-test, the staged break that does reach it, so its own `New arm:` lines
   and its ledger's seen-red lines stand on a break that can red them.
3. Review item 3 (LOW): the unreadable-registry note `corpus_ids` adds to `walk`'s notes is meant to
   be non-gating, but does not open with `advisory `, so `add_offender_keys 13-16` keys it as an
   offender carrying the TOML parser's position text. The same holds for the older unarmed-asks note.
   Every non-gating walk note opts out of offender keying, and an `--offenders` arm shows no 13-16
   key holds either note.
4. Review item 4 (LOW): the kit README's admitted-columns sentence and `record_kinds.py`'s module
   docstring omit the `claims` column that `LATER_COLUMNS` carries. Both name it, its one value
   `own-slug` and what an absent value means, and a parity arm reds any `LATER_COLUMNS` name either
   description omits.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
- The record-kinds plant putting `claims = "own-slug"` on a non-citation row reds at this unit's base
  and is refused with a line naming the row at its head; the `log` row's `claims` still reads green.
- Each AC6 arm of the corpus-ids self-test has a declared break that reaches its path, and each is seen
  red on that break and green restored.
- With an unparseable registry, `corpus_ids.py --offenders` keys no line holding either walk note,
  and both notes still print.
- The parity arm reds a `LATER_COLUMNS` name missing from the kit README paragraph or the docstring,
  and reads green at the head.
- TOOL-dUnclaimedCitation-1's behaviour is unchanged: probe P2 over the 21 re-ground files still reads
  `files 21 foreign 318 claimed 0`, and `corpus_ids.py --check | grep -c 'is claimed by'` still prints 0.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
memory hygiene · corpus-ids selftest · record-kinds · code record · brief-recorded; the memory-hygiene
self-test and the held kit self-tests only on the owner's `slow suites:` opt-in.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md@ab00c185dd7a class=claimed -->

```
- No edit of TOOL-dUnclaimedCitation-1's spec, ledger or any dispatched record.
- No change to the anchor grammar, `defs`, check 14 or check 15.
- No `claims` value on any row but `log`.
- No new records check for seen-red arm labels: review item 2's class is already the gotcha
  `observed-by-claim-no-arm-discharges`.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-2.md@479b13783bf3 class=claimed -->

```
# TOOL-dUnclaimedCitation-2 — <fill: title>

**Status:** OPEN · rev-1 · 2026-12-03 · node d · Tier-2 · base 0db9b58a · streams tooling

## 1. Goal

<fill: the change and why it is worth building, in one or two sentences>

## 2. Scope (IN)

- **S1** — <fill: what this unit builds, verifiable at done>. Observed by AC1.

## 3. Non-goals (OUT)

- <fill: what an eager builder might include but must not>

### Edges

none

## 4. Design

<fill: the mechanism: data shapes, contracts, flows>

### Files touched (estimate)

- <fill: each path this unit writes, backticked>

## 5. Production-readiness checklist

- security — <fill: what is needed, or N/A and why>
- perf / scale — <fill: what is needed, or N/A and why>
- error / empty / loading states — <fill: what is needed, or N/A and why>
- observability — <fill: what is needed, or N/A and why>
- risks — <fill: what is needed, or N/A and why>
- testing — <fill: what is needed, or N/A and why>
- migration — <fill: what is needed, or N/A and why>
- user docs — <fill: what is needed, or N/A and why>

## 6. Acceptance criteria

- **AC1** — When `<fill: the command or file that observes it>` runs, <fill: the observable result>.
  Red when: <fill: the break that turns it red>.

## 7. Gates

`<fill: leg>`

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 10. Reuse audit

<fill: the seam this unit extends by path and the probe that named it, or no existing seam fits with the evidence>

Recall terms used: <fill: the query and its 8-14 terms, verbatim>
```

### task:reuse

<!-- gov:fact key=record:card/59a8d66a-3407-459f-8987-730bf5eff5fd@e2d6259986e4 class=claimed -->

```
the D12-g ask-cutoff carve-out in `corpus_ids.walk` (touches `def_builds`, never `defs`); the `log` row of `tools/memory-tree/record-kinds.toml` (home `memory/builds/*/prompts/*.md`) read through `record_kinds.read_record_kinds`.
```

### card:route

<!-- gov:fact key=record:card/59a8d66a-3407-459f-8987-730bf5eff5fd@e2d6259986e4 class=claimed -->

```
- build: dUnclaimedCitation
- unit: TOOL-dUnclaimedCitation-1 · spec memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md
- brief: memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md
```

### allowance

- memory/builds/dUnclaimedCitation/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-1-prompt-writer.md]
