**Serves:** log DEPL-dBlankedReceipt-4
**Caused-by:** DEPL-dBlankedReceipt-4

# gov-spec-writer handoff — DEPL-dBlankedReceipt-4

<!-- gov:handoff role=gov-spec-writer build=dBlankedReceipt unit=DEPL-dBlankedReceipt-4 item=- path=memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-4-spec-writer.md role-sha=727020cd4553 task-sha=3e8bd27742d1 -->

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
- runs a gate beyond its three — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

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
[memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dBlankedReceipt`, unit `DEPL-dBlankedReceipt-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise the unbuilt spec handed under input:spec for DEPL-dBlankedReceipt-4 as brief:goal directs. Read the review record it names whole, including its M1 and L1 sections. Then add each finding in brief:items to the existing spec as new scope, new design steps and new acceptance criteria numbered after the existing ones. Take the record's class-level fixes, and name every file the guard widening touches. Run your three gates over the revised spec and fix every finding.

Framed by: memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-3-prompt-writer.md task-sha=aa6a7bec75f9

### brief:prompt

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
The closing diff review of dBlankedReceipt, round 2, converged with no blocker and no high, and confirmed one MEDIUM item (ids 1, 2) and one LOW item (id 3) against DEPL-dBlankedReceipt-3's fix. Under M4 they join the one batched minors unit, DEPL-dBlankedReceipt-4, which is specced and not yet built. Revise its spec, and return.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
REVISION: the closing diff review `memory/builds/dBlankedReceipt/reviews/2026-12-14-review-DEPL-dBlankedReceipt-3-closing-diff-round2.md` confirmed R2-M1 (ids 1, 2): the `govkit selftest` leg's guard in `tools/govkit/registry.toml`, widened by DEPL-dBlankedReceipt-3 to four catalog files, misses inputs of the new arm `check_descriptor_catalog_arms` (the plant fixture `tools/drift-audit/kit.toml`, `tools/run-gates/regen.py` and `tools/run-gates/product_tests.py` reached through `leg_factory.py`, and the `tools/lib` siblings `legacy_ledger.py` imports); and R2-L1 (id 3): two new comments in `tools/govkit/govkit.py` overstate the catalog join. Add both to the spec of DEPL-dBlankedReceipt-4 as new scope, new design steps and new acceptance criteria numbered past the existing ones, taking the record's class-level fixes (its skeptics judged the finders' fixes instance-only); widening the guard re-renders `tools/gate-legs.json` and re-stamps `memory/guides/SESSION-KICKOFF.md`'s `last-audit`, so its files touched name both. One rev bump and one section 9 line naming the review record by its file stem. Change no status, and no existing criterion's label or number. Read the review record's M1 and L1 sections whole.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
1. R2-M1 (ids 1, 2) of the closing diff review round 2: the `govkit selftest` guard misses inputs of the catalog-join arm [planned DEPL-dBlankedReceipt-4]
2. R2-L1 (id 3) of the closing diff review round 2: two govkit.py comments misstate what the catalog join checks [planned DEPL-dBlankedReceipt-4]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
Definition of done:
- D1 `govkit apply` into a fixture target records both memory-tree files with role `seed`; after the kit's adopter blanks the ceilings, `tools/run-gates/check-receipt.py` exits 0. At the base the same fixture records `engine` and the check reds.
- D2 A fixture target whose receipt records the ceilings file `engine` with gov's sha256 while the copy on disk is blanked: after `govkit update` the receipt row reads `seed`, the file's bytes are unchanged, and `check-receipt.py` exits 0. At the base it stays red.
- D3 `govkit selfcheck` over the base tree reds naming each memory-tree rule's `path` key; over a planted rule spelling an unknown key in any declared table it reds naming the table and key; over the fixed tree it is green.
- D4 The three further keys the orientation probe found quoted by no reader — top-level `why_two_ids`, `[adopt] requires_config_first`, `[[files]] delegate` — are each declared with the reader that reads it, or removed; none is left undecided.
- D5 The descriptor key documentation in `WIRE-INTO-PROJECT.md` (and any `help/` page naming rule keys) is current; every touched kit's version is bumped.
- D7 A cited reader that is missing at the tool root or under a misspelled kit segment is reported `does not exist` and never counted ungraded; over gov the ungraded list is asserted empty; an undeclared table-valued key reports once; the comment states what the reader check proves; the owed writers grep is on record; the `govkit selftest` guard covers every file the catalog-join arm reads or loads, and govkit.py's catalog-join comments state what the join checks.

Testing criteria, each observed red on the base first, then green:
- T1 The D1 fixture, at base and after unit 1.
- T2 The D2 fixture, at base and after unit 1.
- T3 The D3 selfcheck runs, the base tree and a planted unknown key.
- T5 The D7 staged breaks, each observed red before the change and green after.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `bash tools/push-main.sh`, and the suites of every kit touched run directly as each kit documents, outside any pass: `govkit selftest`, `govkit selfcheck`, `check-receipt.py --selftest`, the memory-tree hygiene suite. The held self-tests are not run (no `GATE_SELFTESTS=1`).
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md@2ebdd0936696 class=claimed -->

```
- Any write into an adopter repository; an adopter heals through its own `govkit update`.
- govkit blanking values at install: the seed contract leaves the copy the target's, and the kit's adopter blanks it.
- `check-receipt.py`'s role scope, which already skips `seed` rows.
- The install semantics of any other kit beyond the keys its descriptor spells.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-4.md@f6566bb3b7d5 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-4.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/ea2bf7e0-7438-4486-bdab-37cf14ce1d12.md; it is neither copied nor pinned here.

### card:route

build dBlankedReceipt · unit DEPL-dBlankedReceipt-4 · spec memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-4.md

### framing:population

The two findings listed in brief:items: R2-M1 (ids 1, 2), the govkit selftest guard that misses inputs of the catalog-join arm, and R2-L1 (id 3), the two govkit.py comments that misstate what the catalog join checks.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

Done when both findings in brief:items are in the spec as scope, design steps and acceptance criteria numbered after the existing ones. The spec must also carry exactly one rev bump and one section 9 line naming the review record by its file stem, with no status and no existing criterion's label or number changed. Its three gates must run clean over it, and DEPL-dBlankedReceipt-4 must be returned under authored.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-4-spec-writer.md]
