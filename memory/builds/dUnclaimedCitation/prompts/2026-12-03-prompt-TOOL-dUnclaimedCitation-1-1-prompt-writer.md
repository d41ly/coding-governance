**Serves:** log TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-1

# gov-prompt-writer handoff — TOOL-dUnclaimedCitation-1

<!-- gov:handoff role=gov-prompt-writer build=dUnclaimedCitation unit=TOOL-dUnclaimedCitation-1 item=- path=memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-1-prompt-writer.md role-sha=05124eca6a8e task-sha=e7ef1b3e45b7 -->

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
[memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dUnclaimedCitation`, unit `TOOL-dUnclaimedCitation-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:4191ee400fa8 class=claimed -->

Write the Tier-2 spec TOOL-dUnclaimedCitation-1 into its scaffold (20 fill slots, untracked on disk). The mechanism the brief points at: corpus_ids.walk stops adding an anchor from a build's prompts/ record (the log record kind of tools/memory-tree/record-kinds.toml, home memory/builds/*/prompts/*.md) to def_builds where it is a citation, and leaves defs untouched, the same shape as the D12-g ask-cutoff carve-out in walk. Decide, with evidence measured on the real tree, what keeps a genuine claim in a prompts record graded: for example an anchor whose id's slug segment equals the folder's own slug still claims, while a foreign-slug anchor does not. The dClosedLoop session requires a RED-first arm proving a genuine own-id collision reaching def_builds through a prompts record still reds after the change. Prefer a declared field on the record kind read through record_kinds.read_record_kinds over a path literal; the rule must hold on an adopter tree with no prompts folder and with no log row. Acceptance must name: a planted foreign population list in a prompts record reds at BASE d44a3aa46 and greens after; the genuine-collision arm reds before and after; the scratchpad-free probe over the 21 re-ground files of 2026-12-03 reads 0 foreign claims (318 at BASE); corpus_ids.py --check drops the 78 check-13 lines; defs unchanged. Name every leg the files touched trip (python tools/check-spec-tokens.py --list). Out of scope: spec/ and build/ foreign anchors, the anchor grammar, check 14 and 15, any dispatched record.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:3df57695c0db class=witnessed -->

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

This handoff is for build `dUnclaimedCitation`, unit `TOOL-dUnclaimedCitation-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
> Go

— the owner, 2026-12-03, answering the READY question for this build. The task itself was handed to this
session by the dClosedLoop session, quoted under "Drawn from the session".
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
Memory-hygiene check 13 (`tools/memory-tree/corpus_ids.py`, `walk`'s `def_builds`) reds when one id is
claimed by two build folders. A claim is any anchor the id grammar reads. A brief's cited-population list, a
list item opening with a parent unit's id such as ``- `<parent id>`: specs 2, 6``, is such an anchor, and
`roles/handoff.py render` copies the brief verbatim into every prompt-writer and reviewer handoff. So a
child build's prompts records read as claiming its parents' ids. Make check 13 credit an anchor in a build's
`prompts/` record (the `log` record kind) to that build only where it is a genuine claim, without editing
or re-rendering any dispatched record.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
1. A prompts record that cites another build's ids as anchors no longer adds that id to its folder in
   `def_builds`.
2. The rule is declared where the record kinds are declared, not spelled as a path literal in `walk`.
3. A genuine collision still reds: an id that two build folders both mint, one of them through a prompts
   record, stays a check-13 finding after the change.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
- A RED-first arm planting a foreign cited-population list in a prompts record reds check 13 at BASE
  `d44a3aa46` and reads green at the build head.
- A second arm planting a genuine own-id collision that reaches `def_builds` through a prompts record reds
  both before and after the change.
- Over the 21 re-ground files of 2026-12-03 under dFurnishedOrders, dLinkedLibrary, dRankedPlan and
  dWellOiledMachine, the anchor probe reads 0 foreign claims, where it read 318, and `corpus_ids.py --check`
  no longer prints the 78 check-13 lines they caused.
- `defs`, and so check 14's orphans, is unchanged by the rule.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
memory hygiene · corpus-ids selftest · code record · brief-recorded; the memory-hygiene self-test only on the
owner's `slow suites:` opt-in.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md@ddaa782c4bfb class=claimed -->

```
- No edit or re-render of any dispatched handoff or brief record.
- No change to the anchor grammar (`tools/memory-tree/id_grammar.py`, `tools/memory-recall/extract.py`).
- No change to `defs`, check 14 or check 15.
- Foreign anchors in `spec/` and `build/` records stay graded as today (33 across the tree at BASE, the
  member table of dPardonedBriefs' unit-1 spec among them).
- No change to the brief renderers' emitted form, unless the reading rule cannot reach 0 on its own.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md@bcb71bd6b18c class=claimed -->

```
# TOOL-dUnclaimedCitation-1 — <fill: title>

**Status:** OPEN · rev-1 · 2026-12-03 · node d · Tier-2 · base d44a3aa4 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md) | research | — |

<!-- /gen:spec-records -->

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

<!-- gov:fact key=record:card/59a8d66a-3407-459f-8987-730bf5eff5fd@9c2dccbbea3a class=claimed -->

```
the D12-g ask-cutoff carve-out in `corpus_ids.walk` (touches `def_builds`, never `defs`); the `log` row of `tools/memory-tree/record-kinds.toml` (home `memory/builds/*/prompts/*.md`) read through `record_kinds.read_record_kinds`.
```

### card:route

<!-- gov:fact key=record:card/59a8d66a-3407-459f-8987-730bf5eff5fd@9c2dccbbea3a class=claimed -->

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
[/memory/builds/dUnclaimedCitation/prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-1-prompt-writer.md]
