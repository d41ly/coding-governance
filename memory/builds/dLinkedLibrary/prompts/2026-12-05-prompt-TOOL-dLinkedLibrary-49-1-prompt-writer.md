**Serves:** log TOOL-dLinkedLibrary-49
**Caused-by:** TOOL-dLinkedLibrary-49

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-49

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-49 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-1-prompt-writer.md role-sha=05124eca6a8e task-sha=0818ea38485e -->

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
- unit: TOOL-dLinkedLibrary-49 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-49`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:03da023df9e8 class=claimed -->

Frame the spec-writer's revision of TOOL-dLinkedLibrary-49 to rev-3 per the revision brief's items K1 to K3.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:47fbd756dd83 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-49 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-49`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md` (rev-2, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-24, is CLOSED
at `4fde77003`, so `tools/memory-tree/gotchas.py#cmd_observe` and `tools/memory-tree/gotchas.py#derive_gate_status`
now exist and this spec was written before them. Fold each item below, and re-read every other claim the
spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
- **K1 — the verb as unit 24 built it.** Read `cmd_observe`: its docstring already names this unit as the
  owner of the exit reading and of both runs' bound, and its planted run records `refused` on any non-zero
  exit, unbounded. Restate §1, S1, S2 and the §4 evidence against it. Read `derive_gate_status`: say
  whether S3 already holds as built, and if it does, drop or narrow S3 rather than re-building it.
- **K2 — the record line and the reason.** `tools/memory-tree/gotchas.py#OBSERVED_RE` grades the
  `observed:` line as `<verdict> <blob8> <argv8> <date>` and no reason field. S1 and the §4 table spell
  `unobservable: <reason>`. Decide where the reason lives (the printed `observed —` line only, the record
  line, or both) so the record line `derive_gate_status` and hygiene read still parses; if the record
  line changes, the regex, its readers and every class record carrying `observed:` move with it, and the
  spec says so.
- **K3 — the criteria's verb and every other code claim.** `gotchas.py` has no `--fixture` or `--plant`
  verb; its `--observe` arms live in `tools/memory-tree/gotchas.py#cmd_selftest` against stub legs.
  Re-point AC1 to AC3 and the `New arm:` line at the selftest arms. Re-cite each bare `:NNN`
  (`tools/gate-legs.json`'s ceiling line, `gotchas.py`'s `load_leg_names` line) as `path#symbol`, a leg
  name or blob-pinned. §5's migration line cites an S8 this spec does not have: correct it. Read whether
  the edges to TOOL-dLinkedLibrary-61 and -64 still hold. Touch no `KIT_*_VERSION` constant and no
  `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65).
  Read which guards `tools/memory-tree/gotchas.py` and `tools/memory-tree/HYGIENE.template.md` trip in
  `tools/gate-legs.json` and make §7's leg line match.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
- The spec is at rev-3, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-49` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md@f12ac8841870 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-61 and -64 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md@00fe80405b7a class=claimed -->

```
# TOOL-dLinkedLibrary-49 — `--observe` records `refused` only on the leg's failing status, bounded, and every other outcome as `unobservable`

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 6 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-49-deviation-491.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-49-deviation-491.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 64 at HIGH**, report item **R13**. No other id shares the item.

`TOOL-dLinkedLibrary-24` S3 records `refused` for any non-zero exit of the planted run: a crash, an exit-2
usage or environment error, or a signal all read as the leg refusing the plant, and no timeout is stated.
A plant that breaks the leg's own script, a missing interpreter or a signal then makes the class `gated`,
and that unit's S5 leaves it off every review checklist: a gate claiming a refusal it never saw. A
hanging run blocks `--observe` for ever.

This unit records `refused` only when the clean run exits 0 and the planted run exits the leg's failing
status, bounds both runs by the leg's own ceiling, and records every other outcome as `unobservable`
with its reason. It repairs `TOOL-dLinkedLibrary-24` and builds one step after it (order 6).

## 2. Scope (IN)

- **S1** — The verdicts. `gotchas.py --observe` (`TOOL-dLinkedLibrary-24` S3) records, per class:
  `refused` when the clean run exits 0 and the planted run exits 1, the failing status the house's checks
  use (exit 1 on a finding, 2 on a refusal); `passed` when both exit 0; and `unobservable: <reason>` for
  every other outcome, a clean run that does not exit 0, a planted exit of 2 or more, a death by signal,
  or a run past the bound. Observed by AC1, AC2 and AC3.
- **S2** — The bound. Each run is given the leg's manifest `ceiling` in seconds, read with the leg's argv
  from `LEG_MANIFEST`; a leg with no `ceiling` is bounded at 300 seconds, the `gotchas selftest` leg's own
  ceiling (`tools/gate-legs.json@804fc562:530`). A run past it is killed and recorded `unobservable: past <n>s`.
  Observed by AC3.
- **S3** — The status reads it. `derive_gate_status` (`TOOL-dLinkedLibrary-24` S2) reads `unobservable`,
  whatever its reason, as `partly-gated`, so a class whose observation is not a clean refusal stays on
  every checklist. Observed by AC2 and AC3.
- **S4** — The page. The bug-class catalogue's sentence on `--observe` in
  `tools/memory-tree/HYGIENE.template.md`, rendered into `memory/HYGIENE.md`, says which exits count as a
  refusal, the bound, and what `unobservable` means. Observed by AC4.

## 3. Non-goals (OUT)

- Whether the plant stages the class's mistake rather than any break: `TOOL-dLinkedLibrary-24` §4 names it
  the record reviewer's question.
- A leg whose failing status is not 1: none is declared in the manifest at base; such a leg would declare
  its status in its row, which no row carries.
- The class-to-leg link and the observation's record: id 33's item in `TOOL-dLinkedLibrary-52`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-24` — `gotchas.py --observe` and `derive_gate_status`, whose exit reading S1 and S2 replace (id 64)
- **hands-off** `TOOL-dLinkedLibrary-61` — S2's bound, which unit 61 enforces over the process tree (id 24 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `--observe`'s runs and verdict spellings, which unit 64 completes (ids 18, 11 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `TOOL-dLinkedLibrary-24` S3: "a clean run that exits non-zero records `unobservable`, a planted run that
  exits non-zero records `refused`"; its §4 table reads `refused` as `gated`.
- `tools/gate-legs.json@804fc562:530` gives the `gotchas selftest` leg `"ceiling": 300`.
- The house convention of exit 1 on a finding and 2 on a refusal: `TOOL-dLinkedLibrary-9` S3 and
  `TOOL-dLinkedLibrary-4` S9, among this build's own checks.

### The observation's verdicts

| Clean run | Planted run | Recorded |
|---|---|---|
| exit 0 | exit 1 | `refused` |
| exit 0 | exit 0 | `passed` |
| exit 0 | exit 2 or more, or a signal | `unobservable: planted exit <n>` |
| exit 0 | past the bound | `unobservable: past <n>s` |
| not exit 0, or past the bound | not run | `unobservable: clean exit <n>` |

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1 to S3, and the plants of §6
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S4

### Alternatives rejected

- **Any non-zero planted exit as `refused`, with the stderr inspected.** Reading a leg's message for its
  meaning is a parse of free text per leg; the exit status is the contract the runner already reads.
- **No bound, the runner's wall clock trusted.** `--observe` runs outside the bar, where no wall clock
  stands over it.

## 5. Production-readiness checklist

- security — runs the leg's own argv in a scratch clone, as `TOOL-dLinkedLibrary-24` S3; the bound kills
  the child it started and nothing else.
- perf / scale — at most two bounded runs per class.
- error / empty / loading states — every outcome other than a clean refusal is `unobservable` with a
  reason, never `refused`.
- observability — the verb prints `observed — <class> · <leg> · <verdict>` with the reason.
- risks — a leg that legitimately refuses with 2 reads `unobservable`; it stays `partly-gated`, the safe
  side.
- testing — the plants of §6 in `gotchas.py --selftest`.
- migration — an observation recorded before this unit is re-run by S8's backfill at its pass.
- user docs — `memory/HYGIENE.md`, S4.

## 6. Acceptance criteria

- **AC1** — When `python gotchas.py --fixture --plant observe-refused` runs `--observe` against a stub leg
  exiting 0 clean and 1 planted, it records `refused` and the class reads `gated`.
  Red when: the clean refusal is not recognised.
- **AC2** — When `--plant observe-usage-error` runs against a stub leg exiting 2 on the plant, it records
  `unobservable: planted exit 2` and the class reads `partly-gated`.
  Red when: an error exit is recorded as a refusal.
- **AC3** — When `--plant observe-hang` runs against a stub leg declaring `ceiling` 2 that sleeps 10
  seconds on the plant, `--observe` returns within 5 seconds, records `unobservable: past 2s`, and the
  class reads `partly-gated`.
  Red when: the run is unbounded, or a timeout reads as a refusal.
- **AC4** — When `grep -n "unobservable" memory/HYGIENE.md` runs, it finds the catalogue sentence naming
  the failing status, the bound and the reading.
  Red when: the page says any non-zero exit is a refusal.

## 7. Gates

`gotchas selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `kit/dogfood doc parity` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/gotchas.py · covers AC1 AC2 AC3 · the three observation plants against stub legs, the failing case staged by recording `refused` on any non-zero planted exit · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 24 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 64
  (HIGH, item R13).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-61, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-24`'s `--observe` and `derive_gate_status` in
`tools/memory-tree/gotchas.py`, which already read the leg's argv from `LEG_MANIFEST` through
`load_leg_names` (`tools/memory-tree/gotchas.py@87ca3de6:191`); S2 reads the `ceiling` beside it. `python
tools/codebase-map/reuse_lookup.py "classify a child process exit as failure versus error with a
timeout"` ranked `MapError`, `classify` and two error classes, none an exit reader, so no existing seam
fits beyond the verb being repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@afb5a7f0b771 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@afb5a7f0b771 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-49 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-1-prompt-writer.md]
