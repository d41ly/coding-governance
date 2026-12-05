**Serves:** log TOOL-dLinkedLibrary-24
**Caused-by:** TOOL-dLinkedLibrary-24

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-24

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-24 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-3-prompt-writer.md role-sha=05124eca6a8e task-sha=ae60faeea161 -->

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
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:291806636f0a class=claimed -->

Frame the rev-5 revision of TOOL-dLinkedLibrary-24: drop the branch-side memory-tree kit-version bump the lander mints, keep only the section 7 legs the remaining touched files trip, and state whether this unit adds the gotchas.py usage row and help anchor or records the gap.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:674cb41d2a73 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md` (rev-4, `6b5d392e5`) so
its builder can build it as written. The builder's pass at `0d2df5f36` returned a DIVERGENCE: the spec
bumps the memory-tree kit version on the branch, which the lander mints instead. Fold the two items below
and nothing else. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
- **K1 — the kit-version bump leaves the branch.** `tools/push-main.sh`'s head comment
  (TOOL-aMendedFleet-65) says kit versions are minted at landing and a branch owes no bump, and this
  run's `Decided:` trailer on `1adac31e6` sends every spec that bumps one on the branch back for revision.
  Specs TOOL-dLinkedLibrary-12, -22 and -45 made the same fold; read how each worded it. §4 "Files
  touched" drops `tools/memory-tree/check-memory-hygiene.sh` and `KIT_MEMORY_TREE_VERSION`; §4
  "Migration" says the lander mints the version that announces the retired `--declares`; §3 names the
  bump as out of scope. For §7, drop `kit version markers` and `branch-guard self-test` only where the
  bump or `check-memory-hygiene.sh` was the sole reason a leg is listed: read which guard each remaining
  touched file trips (`tools/gate-legs.json`, generated) and keep a leg any of them still trips.
- **K2 — the docs this unit owes.** §5 says no page under `help/` covers bug classes, while `--observe`
  is a new user-facing flag and `--declares` a retired one. `gotchas.py` has no `[[usage]]` row in
  `tools/govkit/usage.toml`, and `help/reference/drive.md` already shows `gotchas.py --for-diff`. Read
  what the `docs` leg checks for a changed command, then state one answer: this unit adds the row and
  the `help/` anchor (Files touched and an acceptance criterion), or §3 records the gap and names who
  owes it. Either way §5's "user docs" line says which.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-5 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
- The spec is at rev-5, with a §9 line naming K1, K2 and this brief, and no `KIT_*_VERSION` bump left
  in its scope or Files touched.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-24` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief-2.md@a8dd6c344870 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- TOOL-dLinkedLibrary-105 and -106, and any other spec: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 and K2 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md@f590c01a2914 class=claimed -->

````
# TOOL-dLinkedLibrary-24 — each bug class's gate status derived, never declared, and a gated class left off every checklist

**Status:** INPROGRESS · rev-4 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 5 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0261@6566da73 part 1/3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-24-deviation-241.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-24-deviation-241.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-24-widen-1.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-24-widen-1.md) | widen | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-24-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-24-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A bug class says whether a gate guards it in free prose, and two readers answer the question
differently. `DECLARES_RE` (`tools/memory-tree/gotchas.py#DECLARES_RE`) admits "gated by", "gated in",
"gated at", "documented check" or "no machine gate" anywhere in a class's body, and check 18's class arm
(`tools/memory-tree/gotchas.py#cmd_check`) reds only a class whose body matches none of them.
`check_ungated` (`tools/memory-tree/gotchas.py#check_ungated`, TOOL-dFairHearing-23 S21) resolves the
backticked tokens of a class's gated sentences against tracked paths and leg names, and no live path
calls it. Neither one runs a gate. At `165108ea` the catalogue holds 186 class records (PINNED); 85 of
them match the "gated" half of the prose, 108 the "no machine gate" half, and 10 backtick a leg of the
manifest inside a gated sentence (each PINNED at `165108ea`, read with the module's own
`extract_gated_scope` and `load_leg_names`).

The night pass two's point 6 settled the shape (the owner's NT-25). A class is `gated` only where it
names a leg of the leg manifest and a planted case of the class that leg is seen to refuse, and
`partly-gated` or `ungated` otherwise. A gated class leaves every checklist, the review's among them.
This unit derives that status, checks it, and cuts gated classes from the checklist. The clause's two
other halves are split out (§8 F8): TOOL-dLinkedLibrary-105 marks a class's anchors as where it bit,
never what triggers it (gap-mem-14, gap-mem-45), and TOOL-dLinkedLibrary-106 backfills the catalogue.
A syntactic class turning into a gate at its second occurrence is decided where
`review.left-shift` is counted, and this unit's `shape:` field is what that count reads (§8 F6, F7).

## 2. Scope (IN)

Build-run precondition: TOOL-dLinkedLibrary-22 is CLOSED at `ac4d3e28e` and red-fixed at `896fcbd8d`.
Its `CLASS_FIELDS`, `CAUSES` and `check_class_fields` are in `tools/memory-tree/gotchas.py`, and
`cmd_report` prints its per-cause line.

- **S1** — The fields, shared interface I5's second half. A class may carry `gate: <leg name>`,
  `planted: <path>`, `shape: syntactic|judgement` (default `judgement`), and
  `observed: <verdict> <plant blob8> <argv hash8> <date>`, which only S3 writes. `build_record`
  (`tools/memory-tree/gotchas.py#build_record`) reads the four by name beside unit 22's four, `None`
  where a record writes none. They do not join `CLASS_FIELDS`
  (`tools/memory-tree/gotchas.py#CLASS_FIELDS`), the set `read_required_fields`
  (`tools/memory-tree/gotchas.py#read_required_fields`) admits into `GOTCHA_FIELDS`. A conf that names
  one of them is therefore refused by name, as any word outside that set is today, and no adopter can
  require a class to claim a gate. The admitted-key tuple `GOTCHA_KEYS` is TOOL-dLinkedLibrary-52 S28's.
  `check_class_fields` (`tools/memory-tree/gotchas.py#check_class_fields`) grades `shape:` against a
  closed `SHAPES` tuple and `observed:` against its four-field form, each finding prefixed
  `class fields:` as unit 22's are. A `planted:` path is a unified diff under `memory/gotchas/planted/`,
  the class's mistake staged against the tree. Observed by AC1.
- **S2** — The status. `derive_gate_status(rec, legs, blobs)` in `gotchas.py` returns one of `gated`,
  `partly-gated` or `ungated` with its reason, by the table in §4 "The derivation". `legs` is the
  manifest's rows keyed by leg name. `load_leg_names` (`tools/memory-tree/gotchas.py#load_leg_names`)
  returns that dict, read by a new `parse_leg_rows(text)` in `tools/memory-tree/tree_lib.py`, and
  `parse_leg_names` (`tools/memory-tree/tree_lib.py#parse_leg_names`) becomes the set of its keys, so
  the kit keeps one manifest parser and every `t in legs` reader answers as before. `blobs` maps each
  tracked plant to its index blob, read by `read_plant_blobs(root, recs)` with one `git ls-files -s`
  over the plants the records name, and not run at all when no class carries `gate:`. Observed by AC2
  to AC5.
- **S3** — The observation, `python gotchas.py --observe <class>|--all` (`cmd_observe`). For each class
  carrying `gate:` and `planted:`, it clones HEAD into a scratch directory under the temp root, reads
  the leg's argv from the manifest, and resolves its `{prefix}` token with `resolve_prefix_token`
  imported from `coverage_join.py` beside it, the memory-tree kit's carrier of that block
  (`tools/memory-tree/coverage_join.py#resolve_prefix_token`), against the tool root
  `derive_install_prefix` (`tools/memory-tree/gotchas.py#derive_install_prefix`) gives. It runs the leg
  clean and then with the plant applied by `git apply`. A clean run that exits non-zero records
  `unobservable`, a planted run that exits non-zero records `refused`, and a planted run that exits
  clean records `passed`; TOOL-dLinkedLibrary-49 narrows that reading and bounds both runs. A plant that
  `git ls-files -s` does not list is refused by name before any run. The verb writes the `observed:` line into the
  record and prints `observed — <class> · <leg> · <verdict>`. Observed by AC4 and AC5.
- **S4** — The check. In `cmd_check` (`tools/memory-tree/gotchas.py#cmd_check`), check 18's class arm
  reds a class whose `gate:` names a leg absent from the manifest, and a class whose observation reads
  `passed` at the plant's current blob and the leg's current argv, each naming the class, the leg and
  the reason. Every other `partly-gated` class is counted on one line printed at exit 0,
  `gotchas: <n> class(es) partly-gated — gotchas.py --report lists them`, the dead-anchor advisory's
  pattern, so a backfill does not print one line per class on every hygiene run. With `LEG_MANIFEST`
  blank, a class carrying `gate:` reads `partly-gated` with the reason `LEG_MANIFEST is blank`, never
  red. The manifest is read whenever a class carries `gate:`, not only when an invariant exists. The
  prose arm that asks a class to name a gate or say it has none is retired with `DECLARES_RE`,
  `declares()`, the record's `declares` key and the `--declares` mode (§8 F1). The second prose reader
  is retired with it: `check_ungated`, `extract_gated_scope`, `GATED_LINE_RE`, `GATED_SCOPE_RE` and
  `GATED_SECTION_RE`, with their selftest arms (§8 F10). `check_gate_token`
  (`tools/memory-tree/gotchas.py#check_gate_token`) stays, since `check_invariant` reads it, and its
  docstring drops the `check_ungated` sentence. Observed by AC2, AC3, AC5 and AC13.
  **Readers:** by name: `tools/memory-tree/gotchas.py`, which spells `DECLARES_RE`, `declares`,
  `check_ungated`, `extract_gated_scope`, `GATED_LINE_RE`, `GATED_SCOPE_RE`, `GATED_SECTION_RE` and
  `--declares` in their definitions, the record's key, check 18's class arm, the docstring of
  `check_gate_token`, the selftest arms, the mode's branch, the usage line and the module docstring;
  `tools/memory-tree/README.md`, whose row for the module spells `--declares`; the replay instrument
  `memory/builds/dFairHearing/build/2026-11-04-build-TOOL-dFairHearing-30-ungated.py`, which calls
  `check_ungated`, whose verdict is recorded and which no leg runs; check 18's class sentence in
  `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`; and the module's
  `kind: note` remedy, which spells "No machine gate." and is TOOL-dLinkedLibrary-52 S29's to rewrite ·
  by value: check 18's class arm, which reds a record without the prose; and the exit status of the
  `--declares` mode, which no tracked file reads, since `git grep -n -- "--declares" -- tools/` finds
  only the module and the kit README, while an adopter's own caller of it is READER NOT IN TREE.
- **S5** — The cut. `cmd_for_paths` (`tools/memory-tree/gotchas.py#cmd_for_paths`) is the one selection
  path every checklist takes; `cmd_for_diff` (`tools/memory-tree/gotchas.py#cmd_for_diff`) delegates into
  it, and the review harness acquires `--for-diff`. It leaves out every class whose status is `gated`,
  universal ones included, before it counts. Its `# <n> class(es) selected by an anchor + <u> universal`
  line therefore states the classes it lists, the figure the harness's wholeness check
  (`tools/workflows/tier2-review.template.js#checkChecklistWhole`) compares with the items. It prints
  `# <n> gated class(es) left off`, with `: <names>` when n is 1 or more, among the `# ` header lines
  before the first item, where the harness's `parseChecklist` reads it as preamble. Observed by AC6.
- **S10** — The report. `cmd_report` (`tools/memory-tree/gotchas.py#cmd_report`) prints
  `gate status      : gated <n> · partly-gated <n> · ungated <n>` directly after unit 22's `causes`
  line, then one indented `<class> — <reason>` line for each `partly-gated` class. This is the status's
  one summary, in place of rev-3's INDEX `Gate` column (§8 F9). Observed by AC12.
- **S11** — The prose. Check entry 18 of the hygiene catalogue
  (`tools/memory-tree/HYGIENE.template.md@8480e3ec308c:447`) and the bug-class catalogue's class-keys
  paragraph (`tools/memory-tree/HYGIENE.template.md@8480e3ec308c:1036`) say what S1 to S5 and S10 do;
  `memory/HYGIENE.md` is the render. Observed by AC11.

## 3. Non-goals (OUT)

- Anchors marked as where a class bit, the `record` tier, each item's `bit at`, the INDEX heading and
  check 19's red for a class that can never fire: TOOL-dLinkedLibrary-105's (rev-3's S6).
- The backfill of `gate:`, `planted:`, `observed:` and `shape:` across the catalogue:
  TOOL-dLinkedLibrary-106's (rev-3's S8). At this unit's tip no class carries `gate:`, so every class
  reads `ungated` and the cut leaves off none.
- A `left-shift owed` line in `gotchas.py --report` (rev-3's S7) is withdrawn (§8 F7). The as-built
  count, `measure_class_occurrences` (`tools/workflows/review_dispose.py#measure_class_occurrences`),
  counts one review record's slugs against every prior review, and holds no per-class total a report
  could read. `review.left-shift` (`tools/policy/catalogue.toml`, owner dDeclaredLoop) is decided where
  that count runs, and ask TOOL-dLinkedLibrary-36 carries `shape:` and the status to it. `gotchas.py`
  reads no other kit for it.
- `--all-ungated`: TOOL-dFairHearing-15 S6 made it conditional on the replay's `ungated` arm winning,
  and the replay kept `selected` (§8 F5), so no flag reads a class's gate status.
- The exit reading and bound of `--observe`: TOOL-dLinkedLibrary-49's, and its process-tree kill
  TOOL-dLinkedLibrary-61's.
- Invariant records: their `## Guarded by` arm (`tools/memory-tree/gotchas.py#check_invariant`) is
  unchanged; it reads the leg dict through `check_gate_token` as it read the set.
- Serving classes at writing time: retired by the night pass two (NT-24); this unit touches only the
  checklist path.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-22` — `cause:`, the bug-class front matter, `CLASS_FIELDS` and `check_class_fields`, which S1 reads beside and extends
- **hands-off** `TOOL-dLinkedLibrary-49` — `--observe`, whose exit reading and bound unit 49 settles (id 64)
- **hands-off** `TOOL-dLinkedLibrary-52` — `GOTCHA_KEYS`, the class-to-leg link and the `kind: note` remedy, which unit 52 settles (ids 17, 18, 25, 33)
- **hands-off** `TOOL-dLinkedLibrary-105` — the anchors as where a class bit, the `record` tier and check 19's red for a class that can never fire
- **hands-off** `TOOL-dLinkedLibrary-106` — the catalogue's backfill of `gate:`, `planted:`, `observed:` and `shape:`
- **hands-off** external — `review_dispose.py classes` reading `shape:` and the derived status, ask TOOL-dLinkedLibrary-36 (§8 F6)

## 4. Design

### The derivation

| `gate:` | leg in the manifest | `planted:` in `blobs` | `observed:` at current blob and argv | status | check |
|---|---|---|---|---|---|
| absent | — | — | — | `ungated` | clean |
| present | manifest blank | — | — | `partly-gated` | counted: `LEG_MANIFEST is blank` |
| present | no | — | — | `ungated` | red: the leg is absent |
| present | yes | no | — | `partly-gated` | counted: no tracked plant |
| present | yes | yes | none, or stale | `partly-gated` | counted: observe it |
| present | yes | yes | `unobservable` | `partly-gated` | counted: the leg is red without the plant |
| present | yes | yes | `passed` | `partly-gated` | red: the planted case passes the leg |
| present | yes | yes | `refused` | `gated` | clean |

The observation carries the plant's index blob and a hash of the leg's argv as the manifest spells it.
The hash is the first eight hex digits of the SHA-256 of `json.dumps(argv, separators=(",", ":"))`. An
edited plant or a moved leg makes the observation stale, and stale reads `partly-gated` until
`--observe` runs again. The blob is the index's, from `git ls-files -s`, so a check reads the same
value on every platform whatever its line-ending conversion. What the derivation does not check: that
the plant stages the class's mistake rather than any break the leg refuses, and that `observed:` was
written by the verb and not by hand. The first is the record reviewer's question, the second the
record diff's.

### An observation

```
$ python gotchas.py --observe node-check-is-not-a-syntax-gate
observed — node-check-is-not-a-syntax-gate · workflow script syntax · refused
```

```yaml
gate: workflow script syntax
planted: memory/gotchas/planted/node-check-is-not-a-syntax-gate.patch
shape: syntactic
observed: refused 3f9c2a71 8e01b4c2 2026-10-30
```

### A checklist with the cut

```text
# recurring-bug-class checklist for 1 path(s) (1 file(s))
# 1 class(es) selected by an anchor + 0 universal
# 1 gated class(es) left off: node-check-is-not-a-syntax-gate
# by anchor specificity: 1 path · 0 directory · 0 basename; a cut tier prints one line per class
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `gate`, `planted`, `shape`, `observed` | gotcha front-matter keys | none |
| `derive_gate_status` | Python function, `gotchas.py` | `py.function`, OK by `lexicon.py --suggest` |
| `read_plant_blobs` | Python function, `gotchas.py` | `py.function`, OK by `lexicon.py --suggest` |
| `cmd_observe` | Python function, `gotchas.py` | `py.function`, OK by `lexicon.py --suggest` |
| `parse_leg_rows` | Python function, `tree_lib.py` | `py.function`, OK by `lexicon.py --suggest` |
| `SHAPES` | Python constant, `gotchas.py` | none: `py.constant` is undeclared |
| `--observe` | flag of `gotchas.py` | none |
| `memory/gotchas/planted/` | directory of planted diffs | none |
| `gated class(es) left off`, `gate status` | checklist header line, report line | none |

### Migration

`DECLARES_RE`'s prose stays in each record as history, and nothing reads it after S4. An adopter's
catalogue loses check 18's prose demand and gains nothing it must write: a class with no `gate:` is
`ungated`, the honest reading of a record that names no observed gate. An adopter's caller of
`--declares` gets the usage line at exit 2, an adopter contract change the kit version bump in
`tools/memory-tree/check-memory-hygiene.sh` (`KIT_MEMORY_TREE_VERSION`) announces. The INDEX render is
unchanged by this unit. The replay instrument
`memory/builds/dFairHearing/build/2026-11-04-build-TOOL-dFairHearing-30-ungated.py` stops running
against this tree; it is a frozen record whose verdict is written, and no leg runs it.

### Rollout

One pass: the fields, the derivation, the observation verb, the check, the cut, the report line and
the prose. No class turns `gated` until TOOL-dLinkedLibrary-106 plants and observes one.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1 to S5, S10
- `tools/memory-tree/tree_lib.py`: S2's `parse_leg_rows`
- `tools/memory-tree/README.md`: the `gotchas.py` row's flags, `--observe` in and `--declares` out
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S11
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **Derive at every checklist by running the legs.** A review's checklist would run every gated class's
  leg twice; the observation pays that once per plant and leg change (§8 F2).
- **A status column typed into each record.** It is the declaration the clause retires.
- **The status as an INDEX column.** It ties check 17's freshness to every plant blob and every gated
  leg's argv (§8 F9).
- **`check_ungated` re-pointed onto `derive_gate_status`.** It keeps a name whose only callers are its
  selftest arms (§8 F10).
- **A second inline `resolve_prefix_token` block in `gotchas.py`.** `coverage_join.py` beside it
  already carries the block under its parity row, and `read_universal_cap`
  (`tools/memory-tree/gotchas.py#read_universal_cap`) already imports a sibling module for an inlined
  resolver.

## 5. Production-readiness checklist

- security — `--observe` runs a leg's argv from the tracked manifest in a scratch clone under the temp
  root, never in the working tree, and applies only a tracked diff; it writes one front-matter line.
- perf / scale — `--check`, the checklist and `--report` read the manifest and one `git ls-files -s`,
  and only when a class carries `gate:`; no leg runs. `--observe` costs two runs of one leg per class.
- error / empty / loading states — a plant that does not apply records `unobservable` with git's
  reason; an untracked plant is refused before any run; a blank `LEG_MANIFEST` reads `partly-gated`.
- observability — the cut's header line, the `partly-gated` count line, the report's `gate status` line
  and its per-class reasons.
- risks — a plant can stage a break the leg refuses for another reason; §4 states it, and the record's
  diff is where it is read.
- testing — AC1 to AC6 and AC11 to AC13 by a pass; the arm of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers bug classes.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --check` runs over a scratch catalogue whose class
  carries `shape: lexical`, it exits 1 printing `class fields:` and the value. A class carrying `gate:`,
  `planted:`, `shape: syntactic` and a well-formed `observed:` line draws no `class fields:` finding, and
  a scratch conf whose `GOTCHA_FIELDS` names `gate` is refused naming it.
  Red when: a malformed `shape` passes, or `GOTCHA_FIELDS` can require `gate`.
- **AC2** — When a scratch class is marked `gate: no such leg` with a planted diff,
  `gotchas.py --check` exits 1 printing that the class names a leg absent from the manifest.
  Red when: a class naming an absent leg passes, or reads `gated`.
- **AC3** — When a scratch class names a real leg and no `planted:`, `--check` exits 0 printing
  `gotchas: 1 class(es) partly-gated`, and `gotchas.py --report` names the class and its reason.
  Red when: it reads `gated`, or reds, or the report omits the reason.
- **AC4** — When `gotchas.py --observe` runs over a scratch repository whose stub leg refuses the
  planted diff and passes the clean tree, the record gains `observed: refused`, `--check` exits 0, and
  `derive_gate_status` reads `gated`. Editing one byte of the plant and staging it makes it
  `partly-gated`, stale.
  Red when: an unobserved or stale plant reads `gated`.
- **AC5** — When the stub leg passes the planted diff, `--observe` records `passed`, and `--check` exits 1
  printing that the planted case passes the leg.
  Red when: a plant the leg does not refuse is admitted.
- **AC6** — When `gotchas.py --for-paths <path>` runs over a scratch catalogue where one class anchored on
  the path is `gated` and one is `ungated`, the checklist lists the ungated class and omits the gated
  one. It prints `# 1 gated class(es) left off:` naming it before the first `- ` line, and its
  `# 1 class(es) selected by an anchor + 0 universal` line counts the listed class alone.
  Red when: a gated class reaches a checklist, the cut is silent, or the selection line counts the
  class the cut left off.
- **AC11** — When `grep -n "derive_gate_status\|partly-gated\|gotchas.py --observe"
  tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` runs, both files describe the status, the
  observation and the cut identically, and neither asks a class to name a gate in prose.
  Red when: the catalogue still states the prose rule, or the render differs.
- **AC12** — When `gotchas.py --report` runs over a scratch catalogue holding one `gated`, one
  `partly-gated` and one `ungated` class, it prints
  `gate status      : gated 1 · partly-gated 1 · ungated 1` after the `causes` line, and one reason line
  for the `partly-gated` class.
  Red when: the line is absent, or a stale observation counts as `gated`.
- **AC13** — When `python tools/memory-tree/gotchas.py --declares` runs, it exits 2 printing the usage
  line. `--check` over a scratch class that neither names a gate nor says it has none exits 0, and
  `git grep -n -e DECLARES_RE -e check_ungated -e extract_gated_scope -- tools/` prints nothing.
  Red when: a prose arm still reds, or a retired name is still spelled under `tools/`.

## 7. Gates

`gotchas selftest` · `memory hygiene` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `policy fixtures` · `tier2-review self-test` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test`

New arm: tools/memory-tree/gotchas.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC12 AC13 · its selftest's scratch catalogue and stub leg, the failing cases a malformed shape, an absent leg, a passing plant, a stale observation, a gated class on a checklist, a prose-less class red and a retired flag answering · none

## 8. Open questions

- **F1 — Does the prose declaration stay beside the derived status?** Options: (a) keep check 18's demand
  that a class name a gate or say it has none, beside S2; (b) retire it, the derived status the one
  answer. (a) leaves two answers to one question: the prose says "gated by" for 85 classes (PINNED at
  `165108ea`), and the derivation reads every one of them `ungated` until it is observed. The clause
  says "derived, never declared". Recommendation (b). Rung 1, the clause. grants: PLAY-dClosedLoop-3
  check 18's class sentence in the hygiene catalogue. RESOLVED (agent, 2026-10-26, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — How is "seen to refuse" observed without running legs at every check?** Options: (a) run each
  gated class's leg at every `--check` and checklist; (b) an `observed:` line the `--observe` verb
  writes, keyed to the plant's blob and the leg's argv, stale when either moves. (a) costs two leg runs
  per gated class on every commit's hygiene run. Recommendation (b). Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — What does "anchors marked as where it bit, never what triggers it" change?** Options: (a) labels
  only: the INDEX column, each item's `bit at` and the catalogue prose; (b) (a), and an anchor under the
  memory root ordered last in its own tier, so a build's later reviews no longer meet its own classes at
  `path` tier, the self-anchoring the research measured; (c) anchors read only from `## Where it bit`.
  (c) drops the product paths that order a review's list (research-gotchas "Pick" 2). (b) acts on
  gap-mem-45's mechanism and keeps every class selectable. Recommendation (b). Rung 3. Its scope is
  TOOL-dLinkedLibrary-105's from rev-4 (F8), and the pick stands. RESOLVED (agent, 2026-10-26,
  delegated): (b).
  options: (b) > (a) > (c) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — How much of the catalogue does the backfill plant?** Options: (a) a plant and an observation for
  each class naming a manifest leg in a gated sentence, the rest `gate:` only where one named leg runs
  their check; (b) a plant for every class whose prose claims a gate. (b) asks for 85 staged breaks, 75
  of them against gates no leg of the manifest is named for (each PINNED at `165108ea`), which the
  derivation reads `ungated` anyway. (a) gives the cut a live population of 10 classes (PINNED at
  `165108ea`) and states the rest as `partly-gated`. Recommendation (a). Rung 3. Its scope is
  TOOL-dLinkedLibrary-106's from rev-4 (F8), and the pick stands. RESOLVED (agent, 2026-10-26,
  delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — What does this unit say about `--all-ungated`?** Rev-3 replaced the flag's stand-in where it
  had landed and filed an ask, TOOL-dLinkedLibrary-35, where it landed later. TOOL-dFairHearing-15 is
  CLOSED, and its S6 landed the flag only on an `ungated` win; the replay kept `selected`
  (`memory/builds/dFairHearing/build/2026-11-04-build-TOOL-dFairHearing-30-replay-verdict.md`,
  "The decision"), and `gotchas.py` has no such flag at `165108ea`. Options: (a) S5 drops its
  `--all-ungated` clause, and ask TOOL-dLinkedLibrary-35 has no target, so the main loop closes it
  WONTDO citing this item; (b) keep the clause and the ask for a flag no unit builds. (b) holds a
  hand-off nobody receives. Recommendation (a). Rung 3. RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — The ask for dDeclaredLoop.** Target build: dDeclaredLoop. Text: "A GATED OR JUDGEMENT CLASS EARNS
  A LEFT-SHIFT. TOOL-dDeclaredLoop-20 S6's `review_dispose.py classes` counts every `class:<slug>` toward
  a gate under `second-occurrence`, and the night pass two's point 6 left-shifts a syntactic class only;
  dLinkedLibrary's `shape:` field and `derive_gate_status` (TOOL-dLinkedLibrary-24 S1, S2) say which."
  Accept line: "accept `review_dispose.py classes` earns no gate for a class whose status is `gated` and,
  under `second-occurrence`, none for a `shape: judgement` class, seen on one planted record of each."
  It is filed as TOOL-dLinkedLibrary-36. Re-read at `165108ea` against the as-built reader, it stands:
  `measure_class_occurrences` (`tools/workflows/review_dispose.py#measure_class_occurrences`) earns a
  `class:` slug under `second-occurrence` on a prior count of 1 or more, whatever its shape or status.
  From rev-4 it is the one carrier of point 6's left-shift (F7). Options: (a) the ask stands as filed;
  (b) withdraw it. (b) leaves a judgement or gated class earning a gate. Recommendation (a). Rung 3.
  RESOLVED (agent, 2026-12-05, delegated): (a), filed as stated.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — Where is a left-shift owed?** Rev-3's S7 printed `left-shift owed` in `gotchas.py --report` from
  a per-class occurrence count. The as-built `measure_class_occurrences` counts one review record's slugs
  against every prior review, so no per-class total exists for a report to read. Options: (a) withdraw
  S7, so the left-shift is decided once, where `review.left-shift` is counted, and ask
  TOOL-dLinkedLibrary-36 carries `shape:` and the status to it; (b) `gotchas.py --report` re-counts
  each class over every review record. (b) is a second count of one fact, the
  `two-answers-to-one-question` class, so the core does not admit it; building the filter into
  `review_dispose.py` here instead re-opens F6's filed-ask pick, which this revision's brief keeps out
  of scope. With (a), `gotchas.py` reads no other kit and "not installed" has no case to name.
  Recommendation (a). Rung 3. RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F8 — Does the unit stay one, or split?** Rev-3 spans nine scope items and eleven criteria (DERIVED
  from rev-3's §2 and §6), and the build method's M2 asks for one mechanism per spec. Options: (a) split
  three ways: this unit keeps the status, the observation, the check and the cut;
  TOOL-dLinkedLibrary-105 takes the anchors as where a class bit; TOOL-dLinkedLibrary-106 takes the
  backfill; (b) one unit. (a) leaves each part buildable alone after this one, and keeps S1 to S5 under
  the ids TOOL-dLinkedLibrary-49, TOOL-dLinkedLibrary-52 and TOOL-dLinkedLibrary-61 cite. The cut stays
  here because it is the status's only consumer and the clause's title half. Recommendation (a). Rung 3.
  RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F9 — Where is the derived status shown?** Options: (a) a `gate status` line in `--report`, with each
  `partly-gated` class's reason, and a count line in `--check`; (b) rev-3's INDEX `Gate` column. (b)
  makes check 17's INDEX freshness depend on every plant blob and every gated leg's argv, so an edit to
  `tools/gate-legs.json` in another kit's commit stales `memory/gotchas/INDEX.md`. Recommendation (a).
  Rung 3. RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F10 — One answer to "is this class gated".** `check_ungated` reads a class's gated prose and cuts the
  body as `declares()` cuts it, and S2 derives the status. Options: (a) retire `check_ungated` and its
  scope readers with `declares()`, `derive_gate_status` the one answer; (b) re-point `check_ungated`
  onto `derive_gate_status`; (c) keep both. (c) is the `two-answers-to-one-question` class. (b) keeps a
  name whose only callers are its selftest arms and a frozen replay instrument, the
  `helper-whose-only-caller-is-its-selftest` class, for a flag that will not land (F5).
  Recommendation (a). Rung 3. RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 24, gap-mem-14 and gap-mem-45, the night pass
  two's point 6 and NT-25, the gotchas research's "Pick", the brief's I5, and scout A's row 24, each source
  re-read at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-49, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-05 · §1 §2 §3 §4 §5 §6 §7 §8 §10 · S1 S2 S3 S4 S5 S10 S11 · AC1 AC3 AC4 AC6 AC11
  AC12 AC13 · revised by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief, re-read at
  `165108ea`. R1: S1 reads the four keys beside unit 22's, outside `CLASS_FIELDS`, with `shape:` and
  `observed:` graded by `check_class_fields`, and the report line S10 sits after unit 22's `causes`
  line. R2: `check_ungated` and its scope readers retire with `declares()` (F10), and S5's
  `--all-ungated` clause goes with the flag that will not land (F5). R3: rev-3's S7 and AC9 are
  withdrawn, as the as-built count holds no per-class total, and F6's ask stands (F6, F7). R4: every
  code claim re-cited as `path#symbol` or blob-pinned; the counts re-measured as 186, 85, 75, 108 and 10
  PINNED at `165108ea`; S3 imports `coverage_join.py`'s `resolve_prefix_token` instead of a new inline
  copy; S2 adds `parse_leg_rows` to `tree_lib.py`; §7 gains the legs `tree_lib.py`'s guards trip. R5: the
  unit splits (F8): rev-3's S6, AC7 and AC8 move to TOOL-dLinkedLibrary-105, and S8 and AC10 to
  TOOL-dLinkedLibrary-106; the carried clause becomes part 1/3. F9 moves the status out of the INDEX into
  `--report`, and S4 counts `partly-gated` classes on one line.

## 10. Reuse audit

The seams extended are these. `load_leg_names` (`tools/memory-tree/gotchas.py#load_leg_names`) and the
kit's one manifest parser `parse_leg_names` (`tools/memory-tree/tree_lib.py#parse_leg_names`) gain the
rows a leg's argv is read from, rather than a second parse. `check_class_fields`
(`tools/memory-tree/gotchas.py#check_class_fields`) grades `shape:` and `observed:` beside unit 22's
fields. `cmd_for_paths` (`tools/memory-tree/gotchas.py#cmd_for_paths`), the one selection path, holds the
cut. `cmd_report` (`tools/memory-tree/gotchas.py#cmd_report`) holds the status line beside the `causes`
line. `resolve_prefix_token` is imported from `tools/memory-tree/coverage_join.py#resolve_prefix_token`,
as `read_universal_cap` imports `backlog`'s resolver, and the tool root is
`derive_install_prefix`'s. `python tools/codebase-map/reuse_lookup.py "derive whether a bug class is
gated by running its leg on a planted case"`, re-run at `165108ea`, ranked `legs`, `leg`,
`run_selftest_cases` and `derive_*` name stems. None runs a leg on a staged break outside its own suite,
and scout A's candidate `run_plant_arms` (`tools/memory-tree/deviation_join.py#run_plant_arms`) runs that
join's own fixture plants, not a manifest leg. So no existing seam fits the observation, and S3 adds it
beside the reader it extends. Scout A's row counted gate status as "declared in free prose matched by
`DECLARES_RE`", and §1 gives the counts at `165108ea`. The recall query returned the brief's row, this
spec, and ask TOOL-dLinkedLibrary-36, which F6 answers.

Recall terms used: `python tools/memory-recall/query.py "how is a bug class's gate status derived and when does it leave the review checklist" --terms "gotcha gate status gated ungated planted case leg manifest left-shift second occurrence checklist check_ungated derive_gate_status"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@90ac2355f99c class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@90ac2355f99c class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-3-prompt-writer.md]
