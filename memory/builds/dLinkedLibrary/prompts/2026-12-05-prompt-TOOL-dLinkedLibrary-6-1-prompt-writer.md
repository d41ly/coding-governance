**Serves:** log TOOL-dLinkedLibrary-6
**Caused-by:** TOOL-dLinkedLibrary-6

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-6

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-6 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-1-prompt-writer.md role-sha=05124eca6a8e task-sha=01cb2a8ccc3a -->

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
- unit: TOOL-dLinkedLibrary-6 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-6`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:745e8e3eda62 class=claimed -->

Frame the rev-4 revision of TOOL-dLinkedLibrary-6: fold K1 to K3 of the revision brief, re-grounding the research view and the library-view seam on research_returns.py as TOOL-dLinkedLibrary-13 built it.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:288197a18112 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-6 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-6`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md` (rev-3, base
`5fede642`) so it can be built as written at HEAD. The unit it consumes from, TOOL-dLinkedLibrary-13, is
CLOSED at `b7ce86b3a`, so `tools/memory-tree/research_returns.py` now exists and this spec was written
before it. Fold each item below, and re-read every other claim the spec makes about code at HEAD. Settle
each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
- **K1 — the population as unit 13 built it.** Read `tools/memory-tree/research_returns.py`:
  `read_research_returns(root, tracked, conf)`, `read_question`, the `--population <rev>` verb AC7 names,
  and its fixture (`run_fixture`, `PLANTS`). Read how `tools/memory-tree/gen_build_index.py#cmd_check`
  already calls `research_returns.check_research_returns`, and how the generator's selftest runs unit 13's
  fixture cases as arms (the arms named `TOOL-dLinkedLibrary-13 — research_returns.py --fixture`). Restate
  S4, S7, AC1 and AC7 against those as built: the selector's real signature, the H1 the question is read
  from, and S7's fixture verb and arms in the shape unit 13's took. Say whether AC7's PINNED floor still
  matches the population `--population HEAD` prints.
- **K2 — every bare line citation.** S3, S5, S6, §4's evidence and §10 cite bare `:NNN` and
  `file:NNN` spans (`gen_build_index.py`'s `cmd_check`, `cmd_write`, `render_views`, `render_asbuilt_view`,
  check 3's sanctioned set and the map root's six names in `check-memory-hygiene.sh`, the `merge=ours`
  lines of `.gitattributes`, the ledger's orphan scan). Re-cite each as `path#symbol`, a check number, a
  quoted line or blob-pinned; every one has moved since base.
- **K3 — the kit version, the delegates list, the selftest's cost.** S8 and Files touched move
  `KIT_MEMORY_TREE_VERSION`: drop it, since the lander mints versions (`tools/push-main.sh` head comment,
  TOOL-aMendedFleet-65), and touch no `gov:kit` marker. `library_views.py` is a module
  `gen_build_index.py` newly imports, so it joins `DELEGATES` in `tools/memory-tree/check-verdict-epoch.sh`
  (TOOL-dLinkedLibrary-13's red-fix 7): add that file to Files touched and say so in scope. The new
  selftest arms lengthen the `build-index selftest` leg; state their cost against its manifest `ceiling` in
  §7, since unit 13's arms already owe a re-measure (class budget-row-not-remeasured-after-added-arms).
  Re-derive §7's leg line from the guards `tools/gate-legs.json` declares for Files touched, and re-read
  the edges to TOOL-dLinkedLibrary-5, -52 and -53.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-4 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
- The spec is at rev-4, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-6` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md@2c869735e0be class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-5, -52 and -53 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md@b3e4b3e27e2f class=claimed -->

````
# TOOL-dLinkedLibrary-6 — the research view over the research-return kind, and the library-view seam it lands

**Status:** DEFERRED · rev-3 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 7 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0243@9acc070e whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-6-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-6-1-spec-reviewer.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Research returns are found across builds only through recall, an optional component, or by file
name, and 9 of 72 at `1b759b620` were cited from another build (gap-mem-15). Layer-memory `[views]`
names a generated research view, "every research return by build, date and question", beside the
other owner views, and layer-library `[research-view]` makes it the planner's core source and holds
it to a byte compare and a red on an empty render. This unit renders that view over the
`research-return` kind TOOL-dLinkedLibrary-13 lands, and lands with it the one seam every library
view renders through, so TOOL-dLinkedLibrary-5's holds-now and reuse views are two rows of it rather
than two more copies.

## 2. Scope (IN)

- **S1** — The seam, `tools/memory-tree/library_views.py` (shared interface I8): `VIEWS`, one entry
  per view name holding its file under the memory root, its renderer and whether an empty render is
  red; `render_view(name, root, conf)` returning `(text, rows)`; `check_view(name, rows)` returning
  the view's findings, today one, `<file> renders no row` when `rows` is 0 and its entry says an empty
  render is red; and `render_library_views(root, conf)` returning
  `{"state": "off", "line"}` or `{"state": "armed", "views": {rel: text}, "findings": [...]}`. This
  unit lands `VIEWS` with its one row, `research`, at `views/research.md`, an empty render red (the
  layer's witness). Observed by AC1 and AC2.
- **S2** — The switch, `LIBRARY_VIEWS` in `.memory-tree.conf`: the names of the views a tree renders,
  space-separated, `research` in gov; blank in `tools/memory-tree/.memory-tree.conf.example`, which
  turns every library view off with one line, `build-index: library views off — LIBRARY_VIEWS is
  blank`. A name `VIEWS` does not hold is a refusal naming it, before anything renders. Observed by
  AC4.
- **S3** — The host. `cmd_check` in `tools/memory-tree/gen_build_index.py` (:2865) calls
  `render_library_views` once after `render_asbuilt_view` (:1474), as that view is called: a view whose
  file differs from its render joins the drift list under the `--write` remedy; a tracked file under
  `<MEMORY_ROOT>/views/` no armed view renders joins it as `orphaned view`; each finding prints under
  `build-index VERDICT — library view` and the verb exits 1. `cmd_write` (:3187) writes each armed
  view's text, prints `build-index: wrote the library view <rel>` and prints the findings without
  failing the write. Observed by AC2, AC3 and AC5.
- **S4** — The research view, `render_research(root, conf)`: the rows TOOL-dLinkedLibrary-13's
  `read_research_returns` selects, grouped under one `## <slug>` heading per build in slug order, each
  a table row `| <date> | <question> | <link> |` in date then path order, the link a relative link from
  the view to the record and the question's `|` escaped as `\|`; above them a generated-file comment,
  the H1 `# Research view — every research return by build, date and question` and the count line
  `<n> research returns in <b> builds.` Observed by AC1 and AC7.
- **S5** — The structure lint admits the folder. Check 3 in `tools/memory-tree/check-memory-hygiene.sh`
  adds `D:views` to the memory root's sanctioned set (:770-771), and the check's prose in
  `tools/memory-tree/HYGIENE.template.md` names `views/` and that its files are generated, re-rendered
  into `memory/HYGIENE.md` by `adopt-memory-tree.sh --render`. Observed by AC6.
- **S6** — The merge rule: `.gitattributes` gains `memory/views/*.md merge=ours`, as `memory/LIVE.md`
  (:90) carries, since a generated view is re-rendered and never merged. NOT OBSERVED by a criterion:
  one attribute line, read by git at merge; the charter's `[reconcile]` rule is what it implements.
- **S7** — The fixture, `python library_views.py --fixture [--plant <case>]`: a throwaway repository
  with a memory root, two builds' records, a registry and a conf arming `LIBRARY_VIEWS`, its cases
  `research`, `research-empty`, `hand-edit`, `orphan-view`, `views-off` and `views-unknown`; no plant
  is green. `gen_build_index.py --selftest` runs every case. Observed by AC1 to AC5.
- **S8** — The docs: `tools/memory-tree/README.md` gains a section naming `library_views.py`, `VIEWS`,
  `LIBRARY_VIEWS` and the research view; `KIT_MEMORY_TREE_VERSION` in `check-memory-hygiene.sh` moves.
  NOT OBSERVED by a criterion: prose and a version string, graded by the `memory hygiene` and
  `verdict epoch (kit version dates the engine)` legs at the close.

## 3. Non-goals (OUT)

- The `research-return` kind, its line, its check and its backfill: TOOL-dLinkedLibrary-13's.
- The holds-now and reuse views: TOOL-dLinkedLibrary-5 adds their two rows to `VIEWS` and their
  renderers.
- The planner reading the view: the flow's `plan.research` item. Agents never read a view to work
  (layer-memory `[views]`); this one is the owner's and the planner's source.
- Citation counts, ranking or any column beyond build, date and question.
- A view under `--staged`: the views render in the full `--check` and `--write`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-13` — `research-return`, the kind `read_research_returns` selects; without it the view has no population and reds as empty
- **hands-off** `TOOL-dLinkedLibrary-5` — `library_views.py`, the seam whose `VIEWS` table gains the holds-now and reuse rows and whose host renders and compares them
- **hands-off** `TOOL-dLinkedLibrary-52` — `LIBRARY_VIEWS`, which unit 52 moves to a catalogue key (id 52)
- **hands-off** `TOOL-dLinkedLibrary-53` — AC7's comparison, which unit 53 makes against `kind: research-return` records alone; this unit's ledger answers AC7 AMENDED (id 16)

## 4. Design

### Evidence

- The generator already renders two kinds of tree-wide file: the family views through `render_views`
  (`tools/memory-tree/gen_build_index.py@1ff03b81:1425`), joined to the artifacts `plan()` returns, and the as-built view through
  `render_asbuilt_view` (:1474), called once from `cmd_check` (:2886) and `cmd_write` (:3195) so its
  findings block no other artifact's write. The library views take the second shape: their findings
  are verdicts `--write` cannot cure.
- Check 3 sanctions the memory root's entries by name (`tools/memory-tree/check-memory-hygiene.sh@ed45f60d:770-771`); `views` is
  not among them, so a view file would red the lint at its first commit.
- Generated files carry `merge=ours` (`.gitattributes:90-92`).

### The view

```markdown
<!-- generated by tools/memory-tree/gen_build_index.py --write from the research-return records; do not hand-edit -->
# Research view — every research return by build, date and question

127 research returns in 13 builds.

## dLinkedLibrary

| Date | Question | Record |
|---|---|---|
| 2026-10-26 | Reuse scout A — dLinkedLibrary | <a relative link to ../builds/dLinkedLibrary/build/…-reuse-scout-a.md> |
```

The last cell is a markdown link whose label is the file name and whose target is the record's path
relative to `memory/views/`; hygiene check 2 resolves every such link, so a record renamed without a
re-render reds there too. The figures in the sample are the predicate's at `82a392696`, PINNED for
illustration; the rendered count is DERIVED at every render.

### The seam

```python
VIEWS = {
    "research": ("views/research.md", render_research, "red"),   # an empty render is red
}

def render_library_views(root, conf):
    names = read_armed_views(conf)            # LIBRARY_VIEWS; [] -> off; unknown -> Problem
    if not names:
        return {"state": "off", "line": "build-index: library views off — LIBRARY_VIEWS is blank"}
    views, findings = {}, []
    for name in names:
        text, rows = render_view(name, root, conf)
        rel = f"{conf['MEMORY_ROOT']}/{VIEWS[name][0]}"
        views[rel] = text
        findings += check_view(name, rows)
    return {"state": "armed", "views": views, "findings": findings}
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `library_views.py` | module | none |
| `VIEWS`, `read_armed_views`, `render_view`, `check_view`, `render_library_views`, `render_research` | names in `library_views.py` | `py.function`, asked at the pass |
| `LIBRARY_VIEWS` | conf key | none declared |
| `memory/views/` | folder, sanctioned by check 3 | none |
| `research.md` | the view, `memory/views/research.md` | none |

### Migration

None: the view is created by the first `--write` after landing; no record changes.

### Rollout

Live at landing in gov, where `LIBRARY_VIEWS` names `research`. An adopter's example conf ships the
key blank, so its tree renders no view and gains no folder until it opts in.

### Files touched (estimate)

- `tools/memory-tree/library_views.py`: new, S1, S4, S7
- `tools/memory-tree/gen_build_index.py`: S3's two calls and the orphan arm, S7's selftest arm
- `tools/memory-tree/check-memory-hygiene.sh`: S5's sanctioned name, `KIT_MEMORY_TREE_VERSION`
- `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S5's prose
- `tools/memory-tree/README.md`: S8
- `.memory-tree.conf`: `LIBRARY_VIEWS`
- `tools/memory-tree/.memory-tree.conf.example`: the blank key
- `.gitattributes`: S6
- `memory/views/research.md`: new, generated

### Alternatives rejected

- **Joining the views to `plan()`'s artifacts, as the family views are.** A finding would then have no
  home but `plan()`'s verdict list, whose codes are the backlog fold's; the as-built view's shape keeps
  a view's verdict apart from drift.
- **One module per view.** Three renderers sharing the off line, the switch, the orphan scan and the
  empty red would be the third copy `[reuse]` forbids.
- **The view under a build's folder.** It spans every build, and a build folder is one build's record.

## 5. Production-readiness checklist

- security — no new write surface: the generator writes the view under the memory root from tracked
  records, as it writes `LIVE.md`; a question is escaped for its table cell.
- perf / scale — one selector call over the research-named records, 138 at `82a392696`, inside a
  verb that already reads every record.
- error / empty / loading states — an empty view renders and is red; an unknown name is refused
  before any render; a blank key prints its off line.
- observability — every write names the view; every finding prints under its own heading.
- risks — a view committed stale on a branch is a merge conflict resolved by `merge=ours` and the
  next `--write`.
- testing — S7's fixture cases, run by `gen_build_index.py --selftest`.
- migration — none.
- user docs — the memory-tree README; no `help/` page covers memory views (`help/README.md`).

## 6. Acceptance criteria

- **AC1** — When `python library_views.py --fixture --plant research` runs over two builds holding
  three returns and one design record bound `research` without a kind line, the rendered view's bytes
  equal the fixture's expected text: two `## <slug>` sections in slug order, three rows in date order
  whose question is each record's H1, each link naming a path that `git ls-files` lists, and the count
  line `3 research returns in 2 builds.`
  Red when: the design record appears, a row is out of order, or a link names an untracked path.
- **AC2** — When the plant `research-empty` arms `LIBRARY_VIEWS` over a tree with no return, `python
  gen_build_index.py --check` in the fixture prints `build-index VERDICT — library view` naming
  `research.md renders no row` and exits 1.
  Red when: an empty research view passes the check.
- **AC3** — When the plant `hand-edit` changes one row of the committed view, `gen_build_index.py
  --check` in the fixture names the view as stale and exits 1; after `--write` it exits 0, and a second
  `--write` leaves `git status --porcelain` empty.
  Red when: a hand edit passes, or `--write` is not a fixed point.
- **AC4** — When the plant `views-off` blanks `LIBRARY_VIEWS`, `--check` prints `build-index: library
  views off — LIBRARY_VIEWS is blank` and `--write` creates no file under `views/`; under the plant
  `views-unknown`, naming `nosuch`, both verbs refuse naming `nosuch` and write nothing.
  Red when: a blank key renders a view, or an unknown name is skipped silently.
- **AC5** — When the plant `orphan-view` tracks a planted stray view file under the views folder, `--check` names it as an
  orphaned view and exits 1.
  Red when: a view file no armed view renders passes.
- **AC6** — When `bash tools/memory-tree/check-memory-hygiene.sh --only 3` runs at this unit's tip,
  with `research.md` tracked under `memory/views/`, it prints no `unexpected entries` line.
  Red when: check 3 names the `views` folder.
- **AC7** — When `python tools/memory-tree/gen_build_index.py --check` runs at this unit's tip, it
  reports no drift for the research view, and the view's count line equals the count `python
  research_returns.py --population HEAD` prints, at least 72.
  Red when: the view renders fewer returns than the kind's population, or drifts from its render.
  figure: DERIVED at observation; the clause's floor of 72 is PINNED.

## 7. Gates

`memory hygiene` · `build-index selftest` · `tier2-review self-test` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `verdict epoch (kit version dates the engine)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 · the `--selftest` arm running `library_views.py --fixture` per case, its failing case the `research-empty` plant passing `--check` · none

## 8. Open questions

- **F1 — Where does the view's file live?** Options: (a) `memory/views/research.md`, a sanctioned
  folder for every library view; (b) the memory root, beside `LIVE.md`; (c) the codebase map's
  `generated/` folder. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich
  survivor: one folder holds the three views layer-memory `[views]` lists, check 3 sanctions one name
  and the orphan arm grades one folder; (b) adds a sanctioned file per view to the root's closed set,
  and (c) ties a core view to the map, an optional component. widens: none · relaxes: none
- **F2 — Is the view on in every tree?** Options: (a) a conf key naming the armed views, blank in the
  example conf; (b) always on; (c) on when the population is non-empty. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3: (b) reds every adopter with no returns on its first `--check`, since an
  empty view is red, and (c) reads an empty population as a pass, which `[gate]` refuses; the charter's
  `[small]` lands it dark for adopters. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 6, layer-memory `[views]`, layer-library
  `[research-view]`, scout A's row 6 and interface 10, and the generator's view seams at base.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, TOOL-dLinkedLibrary-53, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard the Files touched path `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seam extended is the generator's view host: `render_asbuilt_view` (`tools/memory-tree/gen_build_index.py@1ff03b81:1474`) and
its two calls in `cmd_check` (:2886) and `cmd_write` (:3195), whose shape S3 copies once into one
function serving every library view; the orphan scan follows the ledger's (:2812-2817). The population
is TOOL-dLinkedLibrary-13's `read_research_returns`. `python tools/codebase-map/reuse_lookup.py "render a
generated markdown view of records and byte compare it against the committed file"` ranked
`render_family_view` (`tools/memory-tree/backlog.py`), `render_cards_md` and `read_design_view`; the
first renders one family's asks into a backlog view and the last reads the as-built view, neither
renders records, so no existing seam fits the view's body and S4 adds it inside the new seam. Scout A
proposed the module name and paths, which this spec adopts; its disagreement 6, that no rule governs
the map root, is wrong (`tools/memory-tree/check-memory-hygiene.sh@ed45f60d:850` holds the map root to six names), and does
not bear on `memory/views/`, which the root lint does govern.

Recall terms used: `python tools/memory-recall/query.py "where do generated memory views render and how are they byte compared" --terms "research view generated view render_asbuilt_view byte compare LIVE.md family view check write artifacts"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@aad23bd74328 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@aad23bd74328 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-6 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-revision-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-1-prompt-writer.md]
