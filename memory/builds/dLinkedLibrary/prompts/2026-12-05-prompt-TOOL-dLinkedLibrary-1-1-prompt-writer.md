**Serves:** log TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-1

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-1 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md role-sha=05124eca6a8e task-sha=a22ed3284f85 -->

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
- unit: TOOL-dLinkedLibrary-1 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:955e26a01f10 class=claimed -->

Frame the gov-spec-writer's revision of TOOL-dLinkedLibrary-1 to rev-7 per its revision brief K1 to K5: S9 as F5 resolved it, the kit bump dropped, every bare citation re-cited, re-grounded on units 22, 13, 6 and 4 F8 as built, and the live routing and the selftest's cost settled.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:0eaaa695cc9f class=witnessed -->

`````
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
- unit: TOOL-dLinkedLibrary-1 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md` (rev-6, base
`5fede642`) so it can be built as written at HEAD. Since its base this run has CLOSED
TOOL-dLinkedLibrary-25, -18, -12, -43, -45, -22, -48, -55, -24, -62, -65, -13, -49, -6 and -61, each named on
its spec's status line. Fold each item below, and re-read every other claim the spec makes about code at
HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
- **K1 — S9 as F5 resolved it.** §8 F5 is RESOLVED (a), a row appended by hand, yet S9 still reads "How
  the row lands is §8 F5, open" and still spells a `record_kinds.py new` call that exits 2. Restate S9 as
  the hand-appended row in the registry's column order, `schema = { form = "rows", fields = [] }` as the
  registry's existing `rows` rows spell it, the `not-records` entry for `memory/DECISIONS.md` deleted in
  the same pass, and `python tools/memory-tree/record_kinds.py --write` re-rendering what it renders.
  Re-read AC9's command against `tools/memory-tree/record_kinds.py` as built.
- **K2 — the kit version.** S13 moves `KIT_MEMORY_TREE_VERSION`: drop it, since the lander mints versions
  (`tools/push-main.sh` head comment), and touch no `gov:kit` marker. Trim Files touched to match.
- **K3 — bare line citations.** §1, S2, S4, S5, S7, S9, S10 and S11 cite bare `:NNN` and `file:NNN`
  spans (layer-memory `:620-715` and `:703-708`, `gen_build_index.py` `:2865`, `row_grammar.py` `:598`,
  `catalogue.toml` `:340` and `:364`, `check-memory-hygiene.sh` `:850`, the template `:36`, `AGENTS.md`
  `:37`, `memory/DECISIONS.md:5-6`). Re-cite each as `path#symbol`, a check number, a quoted line or
  blob-pinned at its base; every one has moved since base.
- **K4 — what this run built.** `tools/memory-tree/library_views.py` (TOOL-dLinkedLibrary-6) and
  `tools/memory-tree/research_returns.py` (TOOL-dLinkedLibrary-13) now sit in `gen_build_index.py`'s
  `cmd_check` and `--selftest` beside where S2 and S12 land, and both joined `DELEGATES` in
  `tools/memory-tree/check-verdict-epoch.sh`: `reuse_entries.py` and `decision_rubric.py` are modules
  `gen_build_index.py` newly imports or runs, so say which join `DELEGATES` and add that file to Files
  touched (TOOL-dLinkedLibrary-13's red-fix 7 is the class). Re-read the consumes-from edge to
  TOOL-dLinkedLibrary-22 against the `decides=` segment as unit 22 built it. TOOL-dLinkedLibrary-4's §8 F8
  resolved that a `gov:feature` anchor carries the full tag `feature.<name>`
  (`tools/playbook/record_extract.py#FEATURE_RE`): make S1's `anchors` strings and every example follow
  it. Re-derive §1's and F4's live-row count of `memory/DECISIONS.md` at HEAD by
  `python tools/memory-tree/decision_rubric.py rows`'s own selector (`row_grammar.parse_row`), marked
  DERIVED.
- **K5 — the live routing, and the suite's cost.** S6 and S8 describe two raters routing the live log,
  but every criterion is a fixture. Say whether this pass routes the live log or lands the tooling with
  the live routing owed to a named later step, which roles the raters are under the no-gate pass rule, and
  what the pass commits either way; a choice the records do not settle is a fork. The new fixture cases
  run under `gen_build_index.py --selftest`, whose `build-index selftest` leg's manifest `ceiling`,
  350 s (DERIVED: that leg's row in `tools/gate-legs.json`), already owes the arms of TOOL-dLinkedLibrary-13
  and -6: state this unit's arms' cost against it, and the remedy if the sum passes it.
- Re-derive §7's leg line from the guards `tools/gate-legs.json` declares for Files touched. Check every
  new function name with `python tools/lexicon/lexicon.py --suggest <name> --as py.function`
  (TOOL-dLinkedLibrary-6's red-fix 8 is the class). Cite code as `path#symbol` or blob-pinned, never a
  bare `path:line`. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.
  List each folded item in the §9 rev-7 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
- The spec is at rev-7, with a §9 line naming K1 to K5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-1` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md@29999449bf50 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-4, -5 and -19 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K5 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md@a128765b8ae3 class=claimed -->

````
# TOOL-dLinkedLibrary-1 — decisions split by kind: reuse entries as level-3 units, the major-decision log, its rows routed by two raters, and the `[records]` rule reworded

**Status:** DEFERRED · rev-6 · 2026-11-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 8 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0238@b2c1827b whole
**Carries:** node:policy-key.decisions.major
**Carries:** node:policy-key.reuse.propose
**Carries:** node:record-kind.decision

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md) | deviation | — |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-1-departures-spec.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-1-departures-spec.md) | journal | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-1-deviation-12.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-1-deviation-12.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-deviation-13.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-deviation-13.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-deviation-14.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-deviation-14.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck.md](../build/2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck.md) | research | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-1-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-1-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-2-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-2-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-3-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-3-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-4-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-4-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-5-spec-writer.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-5-spec-writer.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-review-until-no-high.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-review-until-no-high.md) | research | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-stop-chain.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-stop-chain.md) | research | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-54 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-86 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-87 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-2-reviewer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-2-reviewer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-5-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-5-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-asbuilt-crosscheck-a.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-asbuilt-crosscheck-a.md) | research | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

The decision index holds the wrong things and instructs no one: 213 rows at `82a392696`, a few of (PINNED, rev-6 text)
them major decisions or features others must reuse, none carrying a reuse instruction, and recall
opened the file 0 times in 121 opens (gap-mem-02). No reuse instruction reaches an agent: each
dossier's `## Reuse affordance` block holds the facts and no instruction carries them (gap-mem-03).
Layer-memory `[decisions]` (:620-715) splits the index by what each row is: a reuse entry becomes a
level-3 instruction unit beside its dossier, the log keeps major product decisions only, every other
row goes to its true home after two raters agree on it at kappa 0.8 or better, and the charter's
`[records]` rule says so. This unit lands those four, with `decisions.major` and `reuse.propose` and the
`decision` record kind.

## 2. Scope (IN)

- **S1** — The reuse entry (shared interface I1). A part file `memory/map/features/<feature>.reuse.toml`
  beside the dossier `<feature>.md`, or `memory/map/conventions/<name>.reuse.toml` for a convention
  that crosses features, holding one `[[unit]]` table in PLAY-dOrderedCharter-9 S1's field set and
  its `[unit.reuse]` table (§4 "The entry"): `tag` `unit.reuse.<stem>`, `level` 3, `type` `directive`,
  `budget` `line`, `text` opening `MUST`, `owner` the build that made it; and in `reuse` the six facts,
  `tag` (`feature.<name>`), `needs`, `anchors`, `date`, `build` and `decision`. One reader,
  `read_reuse_entries(root)` in `tools/memory-tree/reuse_entries.py`, returns every entry with its state
  (S3) for every later reader. Observed by AC1.
- **S2** — The entry check, `check_reuse_entries(root)`, run as `python reuse_entries.py check` and
  called once from `cmd_check` in `tools/memory-tree/gen_build_index.py` (:2865), its findings under
  `build-index VERDICT — reuse entry`: a part that does not parse, holds other than one `[[unit]]`, or
  whose `tag` is not `unit.reuse.<file stem>`; a `level` other than 3, a `type` other than `directive`
  or a `text` not opening `MUST`; a `reuse` table missing one of the six keys; a feature part whose
  `reuse.tag` is not `feature.<stem>` or with no dossier `<stem>.md` beside it; a `build` naming no
  build folder; a `decision` naming no row of the log or its archive and not reading `none — <why>`.
  Observed by AC2.
- **S3** — Proposed with the build, rendered once accepted. `python reuse_entries.py propose --name
  <n> (--feature | --convention) --text "<MUST …>" --need <phrase>… --anchor <site>… --build <slug>
  --unit <id> [--decision <id>]` composes the part, runs PLAY-dOrderedCharter-15 S2's `instructions_edit.py
  propose` over it, and writes the proposal record
  `memory/builds/<slug>/build/<date>-build-<unit id>-reuse-proposal-<n>.md` (`**Serves:** log <unit
  id>`, the value every writer writes, `journal` its read-only alias, TOOL-dTotalRecall-18 S7, S8)
  with the line `**Caused-by:** <unit id>` directly under the Serves line, as `tools/roles/handoff.py`
  writes its `log` heads: `tools/memory-tree/record_causes.py#check_causes` reds a new record of a
  kind with no `root` that names no cause, and `#check_cause_writers` reds a tool file whose
  `**Serves:** ` literal has no `Caused-by` within three lines. The record holds
  the part in a `toml` fence and the apply command `propose` printed; it writes nothing
  under the map. The module writes the record itself, as `handoff.py` writes its `log` heads
  (TOOL-dTotalRecall-18 S8): TOOL-dTotalRecall-2's door renders only the `**Serves:**` line and one
  `- **<Key>:** ` line per field (its S3), so it cannot write the fence. `python reuse_entries.py accept <proposal>` runs that apply command, whose write
  `instructions.edit` admits only with the owner's proof (PLAY-dOrderedCharter-15 S3), and only on its
  success appends `- **Disposition:** accepted <date>` to the proposal; `reject <proposal> --why
  "<reason>"` appends `- **Disposition:** rejected <date> — <why>` and writes no part. An entry's state
  is `accepted` for a part on disk, `proposed` for a proposal with no disposition and `rejected` for a
  rejected one; only an accepted part is an instruction unit, so only it renders into work orders.
  Observed by AC3.
- **S4** — `reuse.propose`, read by `read_policy_value("reuse.propose", root)`, the memory-tree
  kit's one policy read, `tools/memory-tree/tree_lib.py#read_policy_value`, which TOOL-aNimbleMend-8
  landed and which runs `policy.py
  get` as a subprocess, since a kit imports no sibling kit (PLAY-dOrderedCharter-7 §4 "The policy reads").
  It returns the one token `get` prints, raises `LookupError` where no policy kit resolves beside the
  kit and `ValueError` where the reader refuses. On `LookupError` each reader of this unit takes its
  key's catalogue default and says so on stderr, as `tools/memory-tree/ratchet.py` reads
  `retrofit.widen`; a `ValueError` is the verb's refusal, exit 2:
  `derive_owed_units(root, slug)` and `python reuse_entries.py owed <slug>` print the units of a
  build that owe a reuse line when they close: under `new-seam`, the default, each unit whose
  spec's §10 records `no existing seam fits`; under `every-unit`, every unit of the build's roster; under `owner-asks`, none, (PINNED, rev-6 text)
  with the line `reuse.propose: owner-asks — the owner names the features to enter`. Its catalogue row
  (`tools/policy/catalogue.toml@79782691:340`) gains `summary` and `usage`. Observed by AC4.
- **S5** — The rubric and the agreement (shared interface I2), `tools/memory-tree/decision_rubric.py`:
  `CLASSES`, the six classes of §4 "The rubric" with each one's home; `RUBRIC`, the questions a rater
  answers per row; `derive_kappa(rows_a, rows_b)`, Cohen's kappa over the class labels of two raters,
  refusing two label sets over different row ids or an empty set; `python decision_rubric.py rows`,
  printing each live row of `memory/DECISIONS.md` as `<id>\t<text>` through `row_grammar.parse_row`
  (`tools/memory-tree/row_grammar.py@1ecef3a0:598`); and `python decision_rubric.py agree <labels-a> <labels-b>`,
  printing `kappa <k> over <n> rows · pass` at 0.8 or above and exiting 0, else `· revise` and exiting
  1, then one line per split row. Observed by AC5.
- **S6** — The re-run. On `revise`, the pass revises `RUBRIC` in a commit, draws one row through
  TOOL-dDeclaredLoop-30 S3's `python tools/loop/budget.py draw --build dLinkedLibrary --cause
  re-dispatch --item TOOL-dLinkedLibrary-1`, and re-runs both raters; `decision_rubric.py redraw` is
  that draw, printing the budget line, and on `exhausted` (exit 3) it prints `rework budget spent`
  and the driver verb `unattended.sh --exhausted dLinkedLibrary`, and exits 3, so the run ends as
  `flow.on-exhausted` says, the ending TOOL-dDeclaredLoop-31 S3's.
  No row moves until `agree` prints `pass`. Observed by AC6.
- **S7** — `decisions.major`, read through the same adapter by `decision_rubric.py route`: under
  `author-rubric`, the default, the raters' agreed class settles a row; under `author-owner-ratifies`,
  an agreed `major` row is settled only by the owner's `ratified` mark on its line of the routing
  record; under `owner-only`, a row the raters class `major` or split on is settled only by the
  owner's ruling there. A split row is the owner's under every value (layer-memory :703-708). Its
  catalogue row (:364) gains `summary` and `usage`. Observed by AC7.
- **S8** — The move. `python decision_rubric.py route <labels-a> <labels-b> [--rulings <file>]`,
  refused unless `agree` passes, writes the routing record
  `memory/builds/dLinkedLibrary/build/<date>-build-TOOL-dLinkedLibrary-1-decision-routing.md`: one
  table row per log row, its two labels, its settled class or `awaiting the owner`, and its home. Each
  settled row of a class other than `major` whose home the raters both named leaves the log by the
  existing rotation, byte-identical, into `memory/archive/DECISIONS.<date>.md`, with the rotation note
  at the log's head that check 10 reads; the log gains one row, `TOOL-dLinkedLibrary-1`, naming the
  archive and the routing record, carrying one `decides=record-kind.decision` segment in
  TOOL-dLinkedLibrary-22's form (I6) and at most 300 characters. Major rows, unsettled rows and rows
  whose home the raters disagree on stay. Observed by AC8.
- **S9** — The `decision` record kind: a row appended to `tools/memory-tree/record-kinds.toml`
  through TOOL-dTotalRecall-1 S9's factory, `python record_kinds.py new decision --tag record.decision
  --writer hand --check "memory hygiene" --purpose "the log of major product decisions; every other
  decision row lives in its own home"`, the `--purpose` TOOL-dTotalRecall-16 S2 requires, with every
  column TOOL-dTotalRecall-18 S1 requires, as TOOL-dTotalRecall-25 S1 spells its row: layer
  `layer.memory`, home `memory/DECISIONS.md`, id-rule `""`, schema `{ form = "rows" }`, lifecycle
  `append-only` (a landed row is never edited, `memory/DECISIONS.md:5-6`), and `readers = []` with
  `readers-none = "no work-order read key hands the log; recall and TOOL-dLinkedLibrary-5's views
  read it"`. As built there is one verb, `tools/memory-tree/record_kinds.py#add_record_kind`: it
  requires `--home`, `--layer`, `--lifecycle` and one of `--reader` or `--readers-none`, has no
  `id-rule` flag, and refuses a `--form` outside `tools/memory-tree/record_kinds.py#NEW_FORMS`, which
  holds `fields`, `fence` and `generated`. The call above therefore exits 2 and writes nothing, and
  no flag set lands a `rows` row; TOOL-dTotalRecall-1 S9's own text still shows the older flag list.
  How the row lands is §8 F5, open. The registry's `not-records` list declares `memory/DECISIONS.md`
  no record at HEAD (TOOL-dTotalRecall-53), and the pass that lands the row deletes that entry. Node `record-kind.decision`; its writer
  stays `hand`, which TOOL-dTotalRecall-2 S9 keeps on a row whose form is not `fields`, until
  dScopedBuild's `build.distill` appends a major fork's row. Observed by AC9.
  **Readers:** by name: `tools/memory-tree/record_kinds.py`, whose `read_not_record_globs` reads the
  `not-records` list whole · by value: `check_homeless_records` in that module, which counts a file a
  row's home admits as homed before it reads the list, so the entry's removal moves the log from the
  no-record share to the homed share and changes no verdict.
- **S10** — The map root admits the conventions folder: check 3's map arm in
  `tools/memory-tree/check-memory-hygiene.sh` (:850) adds `D:conventions`, and the "Codebase-map
  interop" prose of `tools/memory-tree/HYGIENE.template.md` names it, re-rendered into
  `memory/HYGIENE.md`. Observed by AC10.
- **S11** — The `[records]` rule reworded in `coding-governance-agents.template.md` (:36), rendered
  into `AGENTS.md` (:37) by `tools/playbook/render_playbook.py`: "Record each decision in its build as
  it is made, log a major one, make a reusable feature or convention a reuse entry, record each
  experiment's instruments beside its results, and commit them before the push and the wrap-up."
  Observed by AC11.
- **S12** — The fixtures: `python reuse_entries.py --fixture [--plant <case>]`, cases `entry`,
  `bad-tag`, `no-dossier`, `bad-decision`, `propose`, `accept-unproven`, `reject`, `owed-new-seam`,
  `owed-every-unit`, `owed-owner-asks`; and `python decision_rubric.py --fixture [--plant <case>]`,
  cases `kappa`, `kappa-perfect`, `revise`, `exhausted`, `route`, `ratifies`, `owner-only`. Each builds
  a throwaway repository with stub `instructions_edit.py` and `budget.py` answering as their specs
  state, and a planted `.governance/policy.toml`, committed, where a case sets a key, since `get`
  reads the landed policy and never the working tree (PLAY-dOrderedCharter-7 §4). `gen_build_index.py
  --selftest` runs every case. Observed by AC1 to AC8.
- **S13** — The docs: `tools/memory-tree/README.md` names both modules and their verbs;
  `KIT_MEMORY_TREE_VERSION` moves. NOT OBSERVED by a criterion: prose, graded by `memory hygiene`.

## 3. Non-goals (OUT)

- The holds-now and reuse views: TOOL-dLinkedLibrary-5 renders both from S1's reader and the log.
- `build.distill`, `build.ratify` and `deploy.distill`, which append and confirm a major fork's row
  at landing: dScopedBuild's and dShippedRelease's, reading `decisions.major` there.
- The witness that a closing unit carries its reuse line: dScopedBuild's `build.unit-pass`, which
  calls S4's `derive_owed_units`.
- The `gov:feature` anchors and their both-ways check with entries: TOOL-dLinkedLibrary-4.
- Seeding proposals from the dossiers' seam lines: TOOL-dLinkedLibrary-19, through S3's verb.
- Rewriting the charter's facts line about `memory/DECISIONS.md`, which the layer names and the clause
  does not.
- Copying a routed row's text into its home: a row moves only where its home already holds the fact
  (§4 "The move").

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-22` — `decides`, the segment S8's pointer row carries in the form unit 22 gives every decision row
- **hands-off** `TOOL-dLinkedLibrary-5` — `reuse.toml`, the entries `read_reuse_entries` returns for the reuse view
- **hands-off** `TOOL-dLinkedLibrary-4` — `reuse.toml`, the entries whose `anchors` the both-ways check joins to `gov:feature` anchors
- **hands-off** `TOOL-dLinkedLibrary-2` — `reuse.toml`, the entries the house index digests
- **hands-off** `TOOL-dLinkedLibrary-8` — `derive_kappa`, the two-rater agreement `adopt.decisions` calls
- **hands-off** `TOOL-dLinkedLibrary-19` — `reuse.toml`, the `propose` verb each dossier's `seam:` line seeds an entry through
- **consumes-from** external — PLAY-dOrderedCharter-9 S1 and S4, -15 S2 and S3, -20 S1 (the unit row, `propose`, `add`, `instructions.edit`, the schema check); TOOL-dDeclaredLoop-30 S3 and -31 S3 (the draw and the ending); TOOL-dTotalRecall-1 S9 (the kind factory), -16 S2 and -18 S1 (its purpose and columns), -18 S7 and S8 (the `log` value), -19 and -36 S3 (the cause checks S3's head answers) and TOOL-aNimbleMend-8 (the memory-tree policy read, `tools/memory-tree/tree_lib.py#read_policy_value`); each DEFERRED at base and built before this build run
- **hands-off** external — §8 F1's ask to dOrderedCharter, without which S3's `accept` refuses naming it
- **hands-off** `TOOL-dLinkedLibrary-38` — `check_reuse_entries` and `propose`, whose feature rule unit 38 keys on the part name's stem before its first dot (id 1 of the round-1 spec audit)
- **hands-off** `TOOL-dLinkedLibrary-52` — `decision_rubric.py`, whose labels reader and settler unit 52 exports for the adopt program, and the pointer row whose segment lead it fixes (ids 38, 19)
- **hands-off** `TOOL-dLinkedLibrary-59` — `decision_rubric.py` and S8's routing record, which unit 59's `log-diff` reads to class the log's removed lines (id 1 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-60` — `propose` and `--feature`, whose valued form unit 60 adds before unit 19's pass (id 2 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `accept`, which unit 64 guards with `--anchor-absent-ok` (id 6 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `memory/DECISIONS.md` holds 213 `- ` rows under four family sections at `82a392696` (PINNED), one
  rotation note (:3), and the rule that a landed row is never edited (:5-6). The clause says 200: the
  departure is `2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md`.
- The map root is sanctioned by name (`tools/memory-tree/check-memory-hygiene.sh@ed45f60d:850`), so `conventions/` reds today.
  `load_map_tree` reads `features/*.md` only (`tools/codebase-map/map_lib.py@f0f575eb:1143`), so a `.reuse.toml`
  part beside a dossier is never read as one.
- The facts to carry: each dossier's `## Reuse affordance` block, parsed by `parse_affordance`
  (`tools/codebase-map/map_lib.py@f0f575eb:1290`), and its `decisions = [...]` key (`parse_dossier`, :1022).
- `decisions.major` (`tools/policy/catalogue.toml@79782691:364`) and `reuse.propose` (:340) are owned by dLinkedLibrary and
  listed in `tools/policy/unsummarised-keys.txt`.

### The entry

```toml
# memory/map/features/media-picker.reuse.toml
[[unit]]
tag = "unit.reuse.media-picker"
level = 3
type = "directive"
scope = ["reader.every"]
trigger = "always"
budget = "line"
text = "MUST reuse the media picker wherever an image, video or media selector is needed."
owner = "dExampleBuild"

[unit.reuse]
tag = "feature.media-picker"
needs = ["media selection", "a new page"]
anchors = ["gov:feature media-picker"]
date = "2026-10-26"
build = "dExampleBuild"
decision = "none — the build's own spec settles it"
```

`needs` is what `reuse.delivery` matches a build's needs against (TOOL-dLinkedLibrary-2); `anchors`
the sites TOOL-dLinkedLibrary-4 joins both ways; `decision` the log row that made it, or `none — <why>`.

### The rubric

| Class | Home | A row moves when |
|---|---|---|
| `major` | the log | never: it stays |
| `reuse` | a reuse entry, S1 | its proposal is recorded |
| `owner-ruling` | the policy value it set, `policy:<key>` | the key's catalogue row or policy file holds it |
| `process-rule` | the method or protocol text, a path | that text states it |
| `waiver` | the gate's row registry, a path | the registry holds the row |
| `minor` | the build's own records, or a gotcha | the named record holds it |

A rater's labels file is a record under this build, `…-decision-labels-a.md` or `-b.md`, holding in a
fence one line per row, `<id>\t<class>\t<home>`. The raters are two `gov-researcher` agents the
pass dispatches, each handed `RUBRIC` and `rows`'s output, neither the other's file.

### The agreement

`derive_kappa` computes `(p_o - p_e) / (1 - p_e)`, `p_o` the share of rows with one class from both
raters and `p_e` the sum over classes of the product of each rater's share; where `p_e` is 1 and the
labels agree it returns 1.0. A row two raters class alike but home differently is agreed on class
and stays in the log (S8).

### The move

```
- **TOOL-dLinkedLibrary-1** — the log keeps major decisions only: <n> rows rotated to archive/DECISIONS.<date>.md, each row's home in builds/dLinkedLibrary/build/<routing record>. decides=record-kind.decision
```

Rotation keeps every id resolvable: check 18 resolves a gotcha's `decision:` over the corpus, archive
included (`tools/memory-tree/gotchas.py@87ca3de6:416`), and the rotation is byte-identical, as the 2026-08-10
rotation of 79 rows was. `ROTATION_MODE` is `cut` here, so check 24 grades that no rotated id stays in (PINNED, rev-6 text)
the live index.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `reuse_entries.py`, `decision_rubric.py` | modules, `tools/memory-tree/` | none |
| `read_reuse_entries`, `check_reuse_entries`, `derive_owed_units` | functions, `reuse_entries.py` | `py.function`, asked at the pass |
| `propose`, `accept`, `reject`, `owed`, `check` | verbs of `reuse_entries.py` | none |
| `CLASSES`, `RUBRIC`, `derive_kappa` | names in `decision_rubric.py` | `py.function`, asked at the pass |
| `rows`, `agree`, `redraw`, `route` | verbs of `decision_rubric.py` | none |
| `<name>.reuse.toml`, `memory/map/conventions/` | file grammar and folder | none |
| `- **Disposition:**` | proposal record field | none |
| the pointer row | a log row under this unit's id | none |
| `decision` | registry row, node `record-kind.decision` | none |

### Migration

The routing is the migration, run in this unit's pass: `rows`, the two raters, `agree`, any
re-runs, `route`, the rotation and the pointer row, committed with the labels and the routing record.

### Rollout

Live at landing. A tree with no map has no entries and S2 reads none; `propose --convention` and
`--feature` refuse there, naming the map.

### Files touched (estimate)

- `tools/memory-tree/reuse_entries.py`: new, S1 to S4, S12
- `tools/memory-tree/decision_rubric.py`: new, S5 to S8, S12
- `tools/memory-tree/gen_build_index.py`: S2's call in `cmd_check`, S12's selftest arm
- `tools/memory-tree/record-kinds.toml`: S9's row, landed as §8 F5 settles, and the `not-records` entry for `memory/DECISIONS.md` deleted
- `tools/memory-tree/check-memory-hygiene.sh`: S10, `KIT_MEMORY_TREE_VERSION`
- `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S10
- `tools/memory-tree/README.md`: S13
- `tools/policy/catalogue.toml`: the two rows' `summary` and `usage`
- `tools/policy/unsummarised-keys.txt`: drained by `policy.py lists --write`
- `coding-governance-agents.template.md` and its render `AGENTS.md`: S11
- `memory/DECISIONS.md`: the rotation note and the pointer row
- `memory/archive/`: the new archive file of the rotated rows

### Alternatives rejected

- **A pointer row per routed row.** Each would need its own id in a family that mints one per unit,
  and the log would grow by the rows it sheds; one row naming the archive and the routing record keeps
  every id resolvable.
- **The entry's facts as top-level unit keys.** PLAY-dOrderedCharter-20 S1 reds an unknown key; one
  nested table is one admission to ask for.
- **The proposal written straight into the part.** It would put an unaccepted instruction where the
  instruction layer reads, bypassing `instructions.edit`'s one door.

## 5. Production-readiness checklist

- security — the one new instruction write goes through PLAY-dOrderedCharter-15's command and its
  owner proof; an agent's `accept` writes nothing. A rater reads rows and writes its labels record only.
- perf / scale — `rows` reads one file; `derive_kappa` is linear in the rows; S2 reads the parts, 0
  at base.
- error / empty / loading states — `agree` refuses mismatched or empty label sets; `route` refuses
  before `pass`; `accept` refuses naming §8 F1's ask while the instruction layer lists no part.
- observability — the routing record lists every row, its labels and its fate; every budget draw is
  a transition row.
- risks — a mis-rated row leaves the log for the archive, where its id still resolves and the routing
  record names its home; the owner rules on every split.
- testing — S12's fixture cases, run by `gen_build_index.py --selftest`.
- migration — the routing, §4 "Migration".
- user docs — the memory-tree README; `help/policy.md` lists policy keys from the catalogue.

## 6. Acceptance criteria

- **AC1** — When `python reuse_entries.py --fixture --plant entry` runs over a feature part, a
  convention part and a proposal record, `read_reuse_entries` returns three entries with states
  `accepted`, `accepted` and `proposed`, each carrying the six `reuse` facts.
  Red when: an entry's state or a fact is lost.
- **AC2** — When the plants `bad-tag`, `no-dossier` and `bad-decision` run, `python reuse_entries.py
  check` exits 1 naming the part and the finding of S2 each plants; with no plant it exits 0.
  Red when: a part whose tag misnames its file, a feature part with no dossier, or a decision naming
  no row passes.
- **AC3** — When the plant `propose` runs `propose` against the stub `instructions_edit.py`, the build
  folder gains the proposal record and no file under the map changes; under `accept-unproven`, with
  the stub refusing the write as an unproven caller, `accept` leaves the proposal without a
  `Disposition` line and writes no part; under `reject`, the record gains `rejected` and no part.
  Red when: an unproven `accept` writes a part or marks the proposal accepted.
- **AC4** — When the plants `owed-new-seam`, `owed-every-unit` and `owed-owner-asks` each set
  `reuse.propose` in a planted, committed `.governance/policy.toml` over a build of three units, one of whose
  §10 records `no existing seam fits`, `python reuse_entries.py owed tFix` prints that one unit, all (PINNED, rev-6 text)
  three, and the `owner-asks` line in turn.
  Red when: a value's selection differs, or an unset key reads other than `new-seam`.
- **AC5** — When `python decision_rubric.py --fixture --plant kappa` runs `agree` over four rows
  labelled `major minor minor waiver` and `major minor waiver waiver`, it prints `kappa 0.636 over 4
  rows · revise`, names the third row, and exits 1; under `kappa-perfect` it prints `kappa 1.000` and
  `pass`.
  Red when: the kappa differs from Cohen's, or a split row is not named.
- **AC6** — When the plant `revise` runs `redraw` against a stub budget with draws left, the stub
  records one `re-dispatch` draw for `TOOL-dLinkedLibrary-1`; under `exhausted`, `redraw` prints `rework
  budget spent` naming `--exhausted dLinkedLibrary` and exits 3, and `route` still refuses.
  Red when: a re-run draws nothing, or rows move after the budget is spent.
- **AC7** — When the plants `ratifies` and `owner-only` set `decisions.major` to
  `author-owner-ratifies` and `owner-only` over a routing whose raters agree a row is `major`, `route`
  lists that row `awaiting the owner` until the rulings file marks it; with the key unset the same row
  is settled `major`.
  Red when: a value other than `author-rubric` settles a major row without the owner.
- **AC8** — When the plant `route` runs `route` over six rows, two `major`, two `waiver` with one home,
  one split and one `minor` with two homes, the archive holds the two waiver rows byte-identical, the
  log keeps the other four and gains one pointer row of at most 300 characters carrying
  `decides=record-kind.decision`, and the routing record lists all six with their fates.
  Red when: a major, split or home-disputed row leaves the log, or a moved row's bytes change.
- **AC9** — When `python record_kinds.py --check` runs at this unit's tip, it passes with the
  `decision` row present, carrying S9's purpose and six columns.
  Red when: the row is missing, names no leg, or lacks a column TOOL-dTotalRecall-16 or -18 requires.
  fixture: the registry is TOOL-dTotalRecall-1's, absent at base until it lands.
- **AC10** — When `bash tools/memory-tree/check-memory-hygiene.sh --only 3` runs at this unit's tip
  with a convention part tracked, it prints no `unexpected entries` line naming `conventions`.
  Red when: check 3 refuses the folder.
- **AC11** — When `grep -n "^- \[records\]" AGENTS.md` runs after `python
  tools/playbook/render_playbook.py` renders the template, it prints S11's sentence, and the template's
  line at `coding-governance-agents.template.md` reads the same.
  Red when: the rendered rule differs from the template or keeps the old wording.
- **AC12** — When `python tools/policy/policy.py get decisions.major` and `get reuse.propose` run with
  no policy file setting them, they print `author-rubric` and `new-seam`, and after `policy.py lists
  --write` neither key is in `unsummarised-keys.txt`.
  Red when: a row lacks `summary` or `usage`.

## 7. Gates

`memory hygiene` · `build-index selftest` · `tier2-review self-test` · `policy fixtures` · `policy check` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `playbook render wiring` · `playbook parity` · `charter size` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `playbook render selftest` · `branch-guard self-test`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the `--selftest` arm running both modules' `--fixture` cases, its failing case the `accept-unproven` plant writing a part · none

## 8. Open questions

- **F1 — How does a reuse entry beside its dossier become a unit the instruction layer reads?**
  Options: (a) an ask to dOrderedCharter that `read_manifests` list every `*.reuse.toml` part under
  `memory/map/features/` and `memory/map/conventions/` as an overlay part, that `instructions_edit.py
  add --manifest` take a part's path, and that the schema check admit the `reuse` table on a row whose
  tag opens `unit.reuse.`; (b) the unit row in the overlay `.governance/instructions.toml` and only
  the facts beside the dossier; (c) a writer of this unit's own that writes the part after its own
  proof test. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich survivor:
  (b) puts the unit away from its dossier, failing the clause's "beside their dossiers" (veto 1), and
  (c) is a second door beside `instructions.edit` and a copy of its proof (veto 3, and `[core]`). The
  ask, for dOrderedCharter's `BACKLOG.md`: accept `python instructions_edit.py add --manifest
  memory/map/features/<f>.reuse.toml` writes a part whose row `instruction_units.py schema` passes and
  `derive_unit_selection` selects, seen on a fixture part. widens: none · relaxes: none
- **F2 — Where does a routed row go?** Options: (a) rotated byte-identical into an archive with one
  pointer row naming the archive and the routing record; (b) a pointer row per routed row; (c) the row
  left in place with a status. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: layer-memory
  :687-689 says a row "leaves only by the existing rotation" and "a routed row is superseded by a
  pointer row"; (b) needs an id per pointer in a family minted per unit, and (c) edits a landed row,
  which the log's rule refuses (`memory/DECISIONS.md:5-6`). widens: none · relaxes: none
- **F3 — How is the `[records]` rule reworded?** Options: (a) the layer's point 4 folded into the one
  rule; (b) a second rule for reuse entries. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3:
  one rule keeps one fact in one place and adds about 60 bytes to `AGENTS.md` (16,732 bytes against (PINNED, rev-6 text)
  its 20,480 ceiling, PLAY-aOrientedCast-3); a governance-carrier change the clause names, lifted by
  the README's grant.
  grants: PLAY-dClosedLoop-3 the `[records]` rule reworded · widens: none · relaxes: none
- **F4 — Which population do the raters route?** Options: (a) every live row at the routing's base,
  213 at `82a392696`; (b) the clause's 200, the first 200 rows. RESOLVED (agent, 2026-10-26, (PINNED, rev-6 text)
  delegated): (a), rung 3: (b) leaves 13 rows unrouted with no rule for them, and the clause's "today's (PINNED, rev-6 text)
  200" names the live population at the time it was written; the departure is recorded as deviation
  11. widens: none · relaxes: none
- **F5 — How does the `decision` row land, now that the factory refuses a `rows` row?** S9 assumed
  `record_kinds.py new` would write the row and a second verb its other columns. As built,
  `tools/memory-tree/record_kinds.py#add_record_kind` is the one verb and refuses every `--form`
  outside `fields`, `fence` and `generated`. Options: (a) the row is appended by hand to
  `tools/memory-tree/record-kinds.toml` in the registry's column order, form `rows`, and
  `python record_kinds.py --write` re-renders the HYGIENE view from it; (b) `NEW_FORMS` gains `rows`
  as a scope item of this unit, with `tools/memory-tree/record_kinds.py` under Files touched and a
  plant for the new arm, and S9's call then runs with the landed flags. Recommendation: (a). Every
  `rows` row the registry holds at HEAD was written by hand, and (b) builds a factory arm for one row
  (`[yagni]`). Under either option AC9's observation is unchanged. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 1, layer-memory `[decisions]`,
  layer-library LB-2, LB-3, `[reuse-proposal]` and `[log]`, PLAY-dOrderedCharter-9, -15 and -20,
  TOOL-dDeclaredLoop-30 and -31, and scout A's row 1.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-38, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-59, TOOL-dLinkedLibrary-60, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 S3, S4, S7, S9, S12 · §3 Edges · §6 AC4, AC9 · §10 · re-grounded on the parents at `1a61f21a2` per the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md`, rows 1, 4 and 5: the `decision` row's call spells its purpose and every column; the proposal record serves `log`; both keys are read through the memory-tree policy adapter, the fixture's policy committed.
- rev-5 · 2026-11-05 · §2 S9 · the cite of TOOL-dTotalRecall-1's verb taking no flag for the other columns names its section, `TOOL-dTotalRecall-1 S9`, not `:101-102`, which that spec's rev-5 moved onto its S8; cross-check row 3, no design change, by the brief prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md
- rev-6 · 2026-12-03 · §2 S3, S4, S9 · §3 Edges · §4 Files touched · §7 · §8 F5 added, open · §10 · the leg line gains `playbook render selftest` and `branch-guard self-test`, whose guards two Files touched paths trip; the policy read is cited as `tools/memory-tree/tree_lib.py#read_policy_value` with its `LookupError` fallback; the proposal record's head names its `Caused-by` line; S9 states the factory as built and the `not-records` entry it deletes, and how a `rows` row lands is the open fork F5, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 1, 2 and 3.

## 10. Reuse audit

The seams extended are PLAY-dOrderedCharter-9 S1's unit row and -15 S2's `propose` and `add`, which an
entry is a row of and is written through; `row_grammar.parse_row` (`tools/memory-tree/row_grammar.py@1ecef3a0:598`)
for the rows; the log's existing rotation and its note, which check 10 and check 24 already grade;
TOOL-dDeclaredLoop-30's `budget.py draw` and -31's `--exhausted` for the re-run; TOOL-dTotalRecall-1
S9's factory; and the memory-tree kit's one policy read, `tools/memory-tree/tree_lib.py#read_policy_value`
(TOOL-aNimbleMend-8), the policy kit's `get` reached by subprocess. `python tools/codebase-map/reuse_lookup.py
"split decision log rows into major decisions and reuse entries rated by two raters with agreement"`
ranked test helpers first (`rows` with fan-in 128, `row` 123) and then `extract_row` and
`read_catalogue_row`; none rates or routes a row, and `git grep -i kappa` over `tools/` finds no
agreement measure, so no existing seam fits the rubric or the agreement and S5 adds them. Scout A
stated that no rule governs the map root's files (its disagreement 6, after layer-memory :638-639):
source disagrees, since check 3's map arm admits six names (`tools/memory-tree/check-memory-hygiene.sh@ed45f60d:850`), so S10
admits the folder. Its "today's 200 rows" is 213 at `82a392696`. (PINNED, rev-6 text)

Recall terms used: `python tools/memory-recall/query.py "how are decision rows split into major decisions and reuse entries" --terms "decision log major decisions reuse entry kappa raters rubric routing records rule decisions.major reuse.propose"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@4b77708a5a57 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@4b77708a5a57 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-1 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md]
