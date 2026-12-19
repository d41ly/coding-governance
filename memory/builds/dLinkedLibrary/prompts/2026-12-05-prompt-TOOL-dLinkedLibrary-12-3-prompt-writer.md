**Serves:** log TOOL-dLinkedLibrary-12
**Caused-by:** TOOL-dLinkedLibrary-12

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-12

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-12 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md role-sha=05124eca6a8e task-sha=f675b90471ba -->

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
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-12`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c62161d7e113 class=claimed -->

Frame the spec-writer's rev-8 revision of TOOL-dLinkedLibrary-12 from the divergence brief: settle D1 (how a reader under the tool root is spelled) and fold D2.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:4a213bf67f39 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-12`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md` (rev-7) so it can be
built as written. Its builder (Workflow run `wf_a40c6729-2d8`) returned a divergence over HEAD `f40580323`
and committed nothing. Re-verify the item below at HEAD before folding it. Settle the fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent).
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
- **D1 — how a `reader` under the tool root is spelled.** S1 says `reader` holds the tracked path that
  reads the word, and §4's registry row spells `reader = "tools/unattended/check-unattended.sh"`. That row
  lands in `tools/memory-tree/marker-words.toml`, a shipped engine file of the memory-tree kit. The pure
  ban `tools/check-install-prefix.sh` refuses a kit path spelled in any tracked file under the tool root,
  bare `<kit>/<file>` included. It drains only the tokens its `DRAINED` pattern names, `{prefix}/` and
  `<prefix>/` among them. So 34 rows (DERIVED from the draft registry) built as written turn `install-prefix (shipped surface)` red, the
  class unit 18's pass already went red on. Options the builder named:
  - (a) `reader` is `none`, a tracked repository path outside the tool root, or `{prefix}/<kit>/<file>`,
    resolved against the kit's own tool root (the parent of `tools/memory-tree/tree_lib.py#kit_rel`), with
    the tracked-path refusal applied to the resolved path;
  - (b) move the registry out of the kit, under `<MEMORY_ROOT>/project/`, as PLAY-dOrderedCharter-72 moved
    `positional-refs.txt`;
  - (c) a `{kit, file}` pair per row.
  The builder recommends (a), and its draft builds it: the patch
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-12-draft.patch` applies at `f40580323`
  and its probes held AC1 to AC9. Read it as evidence, not as the spec. State the spelling in S1, §4's
  registry row, §5's risks, AC4 (an untracked reader in either spelling), and the TOOL-dLinkedLibrary-48
  edge, which owns reader resolution for an adopter.
- **D2 — the helpers the draft adds.** The draft mints `read_tracked_paths` and `build_scratch_tree`
  beside S5's names; each answered OK from `python tools/lexicon/lexicon.py --suggest <name> --as
  py.function`. Add them to §4's Inventory if the revision keeps them, so the build carries no
  unstated name.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. The status stays `INPROGRESS`.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
- The spec is at rev-8 with a §9 line naming D1 and D2 and this brief, and every item either folded or
  answered in §8.
- Files touched and §7 match the revised scope; `python tools/check-spec-tokens.py` resolves the spec's
  names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
Run no gate leg, no suite, no bar. Verify each fold by a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check
pinned-facts` over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md@d00993863876 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening F1 to F6 beyond what D1 and D2 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md@e3f11126f257 class=claimed -->

````
# TOOL-dLinkedLibrary-12 — the `marker` namespace's members, one per existing `gov:` word, and the check that refuses an unregistered one

**Status:** INPROGRESS · rev-7 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0249@49ce83a8 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-12-deviation-121.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-12-deviation-121.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-12-deviation-122.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-12-deviation-122.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

The `gov:` prefix marks a line for a machine: a version marker, a fan-out claim, a region pair, an
idiom-ban waiver, a rendered page's head line. At HEAD `1bdcd8f33` it is spelled 36 ways outside the
memory tree (DERIVED by §4's census command): one in a comment that claims a marker no file carries,
one read by nothing since the check that read it retired, two written as stems, and five composed as
origin labels. Nothing says which words exist or which check reads each (the systems round's M33,
`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md@687597bb5880:324`).
TOOL-dTotalRecall-9 S1 registers the `marker` namespace and its extractor `extract_marker`, tag
`marker.<word>`; this unit gives the namespace its members, one per existing word with the check that
reads it, and refuses a `gov:` word no member declares.

## 2. Scope (IN)

Precondition, landed: TOOL-dTotalRecall-9 S1's extractor and its `marker` row in
`tools/playbook/namespaces.toml`, which names it as `record_extract:extract_marker`. The extractor is
the playbook kit's `tools/playbook/record_extract.py#extract_marker`, called as
`extract_marker(_ctx, _path, text)`, in a module that imports `tag_index` at load. It returns
`(tag, kind, line, end_line, text)` rows, one per word per file at the word's first line, matched by
`tools/playbook/record_extract.py#MARKER_RE` and kept where `tools/playbook/tag_index.py#parse_tag`
accepts the tag. A kit imports no sibling kit at import time (TOOL-dGroundRules-1 §4), and
PLAY-dOrderedCharter-19 S2's `read_namespaces` is the playbook kit's, so this unit reads no namespace
row and adds no second extractor. It reaches the playbook kit's one at call time through
`tools/memory-tree/record_find.py#load_tag_index`, which returns `(tag_index, record_extract)` and
raises `FindError` naming the kit where it does not resolve (§8 F4).

- **S1** — The member registry, `tools/memory-tree/marker-words.toml`: one `[[marker]]` row per word,
  with `word`, `reader` (the tracked path that reads it, or `none`), `reads` (one line: what the reader
  does with it), `kind` (`marker`, `pair`, `waiver`, `fixture` or `label`) and `owner` (the unit that
  registered it). A `label` row's `reader` is the path that composes or asserts the label (§8 F6).
  `read_marker_words(root)` in `tools/memory-tree/annotations.py` reads it and refuses a row missing a
  field, a duplicate `word`, a `word` outside the namespace grammar's `seg`, a `kind` outside the five,
  or a `reader` that is neither `none` nor a tracked path. Observed by AC1 and AC4.
- **S2** — The members, one row per word of §4's census, re-counted at the pass by S3's own population:
  33 whole words and two stems, `argv` and `conf-allow`, which name a begin and end pair (DERIVED at
  HEAD `1bdcd8f33`). The `note` and `feature` rows are this unit's, at the readers HEAD holds (§8 F5).
  Observed by AC1.
- **S3** — The check, `check_marker_words(root, conf)` in `tools/memory-tree/annotations.py`, the first
  arm of the module's CLI `python tools/memory-tree/annotations.py check [--only markers]`. It calls
  the playbook kit's `extract_marker` over the text of every tracked file outside `MEMORY_ROOT`, each
  word's site the line of its first row in that file. It strips one trailing hyphen from a word, since
  a stem written as a prefix (`gov:conf-allow-`) passes `parse_tag` with the hyphen kept. It refuses
  both ways: a word no row declares, printed
  `annotations: markers: unregistered gov: word <word> at <path>:<line>`; a row whose word no file
  carries, printed `annotations: markers: <word> is registered and appears nowhere`. A row whose
  `reader` is `none` prints `annotations: markers: unread — <word>: <reads>` and does not red. A
  playbook kit that does not resolve prints one `annotations: markers: refused — <FindError text>` line
  and exits 2. An empty population, no word found or no row read, prints one
  `annotations: markers: unarmed — <why>` line and exits 1. Exit 1 on any refusal. Observed by AC2,
  AC3 and AC5.
- **S4** — The stale claim at its source. `.githooks/pre-commit@2f5585c78fd8:131` says the `gate_at`
  probe "carries an in-line `gov:root-fixture` marker"; TOOL-aRepatriatedFork-30 made the
  install-prefix gate a pure ban, and no line carries the marker. The comment is rewritten to name no
  marker, so the word leaves the census rather than being registered. Observed by AC6.
- **S5** — The module, `tools/memory-tree/annotations.py`, created here with `main(argv)`, the CLI's
  `check` verb, its `--only <arm>` filter, an `ARMS` table holding `markers` alone, and its
  `--selftest`, run by `run_selftest()`. Shared interface I10's other arms are TOOL-dLinkedLibrary-4's
  and TOOL-dLinkedLibrary-17's, each one more `ARMS` entry. Observed by AC2 and AC7.
- **S6** — The declarations of the reach and the CLI. The `playbook-render` row of
  `tools/memory-tree/kit.toml`'s `requires_if` gains this reader in its `why`, as F4 (a) states; the
  `marker` row of `help/tags.md`'s namespace table names the registry and the CLI; and
  `tools/memory-tree/README.md` gains one paragraph on both. Observed by AC9.

## 3. Non-goals (OUT)

- The extractor, the namespace row and the index rows: TOOL-dTotalRecall-9 S1's, called here.
- The `gov:end` and `gov:legacy` words, which no tracked file outside the memory tree carries at HEAD
  `1bdcd8f33`: TOOL-dLinkedLibrary-4 and TOOL-dLinkedLibrary-23 each add their row with the first line
  that writes the word.
- Retiring `gov:bounded-fanout`, which nothing reads since TOOL-dGroundRules-10 (`2ebafd441`): the
  clause registers the existing words; S3 prints it `unread` on every run, and its sites are the
  owner's to keep or clear.
- The waiver words as ledger populations: no clause of this build registers them; TOOL-dWitnessedBar-13
  owns the factory that would.
- The `annotations` leg: TOOL-dLinkedLibrary-7 adds the row that runs `annotations.py check`.
- `gov:` words inside `memory/`: records quote markers as evidence, and a quoted word marks nothing.
- The kit version bump. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit versions
  are minted at landing and a branch owes no bump; `tools/govkit/govkit.py#cmd_mint` writes them into
  the prepared merge. This unit touches no `KIT_*_VERSION` constant and no `gov:kit` marker, so
  `tools/memory-tree/check-memory-hygiene.sh` is not in Files touched.
- The region census's sites outside this unit: `python tools/lib/region.py --census` lists them, and
  TOOL-dLinkedLibrary-43 re-points the parsers among them. This unit adds no site (AC8).

### Edges

- **hands-off** `TOOL-dLinkedLibrary-4` — `marker`, the namespace's member registry: the `note` and `feature` rows this unit registers at their HEAD readers, which unit 4 re-points to its parser, the `end` row it adds, and `annotations.py`'s `ARMS` table its arms join
- **hands-off** `TOOL-dLinkedLibrary-7` — `marker`, the members whose rows the lookup's query arm reads, and `annotations.py --selftest` the `annotations selftest` leg runs
- **hands-off** `TOOL-dLinkedLibrary-23` — `marker`, the member registry its `legacy` row joins
- **consumes-from** external — dTotalRecall's `extract_marker` and the `marker` namespace row (TOOL-dTotalRecall-9 S1), reached through `record_find.py`'s `load_tag_index` (TOOL-dTotalRecall-43 S10); dOrderedCharter's namespace registry (PLAY-dOrderedCharter-19 S2), whose `marker` row names the playbook kit's extractor
- **hands-off** `TOOL-dLinkedLibrary-40` — `marker-words.toml`, the registry the `legacy` row joins (id 3)
- **hands-off** `TOOL-dLinkedLibrary-48` — `read_marker_words` and `check_marker_words`, whose reader resolution and owned-row rule unit 48 states for an adopter (id 59)
- **hands-off** `TOOL-dLinkedLibrary-52` — `annotations.py`'s selftest plants, which unit 52 composes at run time (id 14)
- **hands-off** `TOOL-dLinkedLibrary-62` — S1's refusal of an untracked `reader` and AC4, which unit 62 keeps live for rows this repository's builds own (id 26 of the spec audit of units 37 to 53)

## 4. Design

### The census

Read at HEAD `1bdcd8f33` with `git grep -ohE "gov:[a-z0-9][a-z0-9-]*" -- . ':!memory' | sort | uniq -c`,
each reader read at the symbol or blob-pinned line cited. Every count is DERIVED by that command, and
S3 re-derives the words at the pass.

| word | sites | kind | reader | what it reads |
|---|---|---|---|---|
| `kit` | 212 | marker | `tools/check-kit-versions.sh@81032ebf80ef:313` | each kit's version marker against its constant |
| `handoff` | 82 | marker | `tools/roles/spawn-guard.js#HANDOFF_MARK` | a rendered handoff's head line; `tools/roles/handoff.py#render_handoff` writes it |
| `fixed-verifiers` | 57 | marker | `tools/workflows/check-verifier-fanout.js#FIXED_MARK` | a fan-out split claim |
| `sequential-agents` | 46 | marker | `tools/workflows/check-verifier-fanout.js#SEQ_MARK` | a sequential loop's bound |
| `fact` | 36 | marker | `tools/roles/roles_lib.py#FACT_RE` | a handed fact's line; `tools/roles/spawn-guard.js#FACT_RE` spells it again |
| `lens-slots` | 34 | marker | `tools/workflows/render_lenses.py#MARKER` | a lens-slot literal's line |
| `playbook` | 33 | pair | `tools/playbook/render_playbook.py#REGION_OPEN` | the charter's rendered region, with `REGION_CLOSE` |
| `repo` | 21 | pair | `tools/playbook/render_playbook.py#REPO_OPEN` | the repository units' slot, with `REPO_CLOSE` |
| `literal-python` | 21 | waiver | `tools/lib/resolve-python.test.sh@0b216a756219:2438` | the idiom ban's skip |
| `fixed-writers` | 19 | marker | `tools/workflows/check-verifier-fanout.js#WRITER_MARK` | a writer split's claim |
| `practices` | 17 | pair | `tools/roles/roles_lib.py@fbd3b68a6241:90` | the charter's practices region, `PRACTICES_OPEN` and `PRACTICES_CLOSE` |
| `lens-optins` | 14 | marker | `tools/workflows/render_lenses.py#OPTIN_MARKER` | a lens opt-in literal's line |
| `bounded-fanout` | 13 | marker | `none` | unread since TOOL-dGroundRules-10; `tools/workflows/REVIEW-PROTOCOL.template.md@81238a960b4c:130` documents it |
| `conf-allow-begin`, `conf-allow-end` | 8, 10 | pair | `tools/unattended/check-unattended.sh@b27a85448363:3814` | check 22's allow-list region |
| `shim` | 7 | pair | `tools/govkit/shims.py#MARKER` | a shim's `>>>` and `<<<` lines |
| `note` | 6 | marker | `tools/playbook/edge_grammar.py#NOTE_RE` | a note's `refs=` segment |
| `argv-begin`, `argv-end` | 6, 5 | pair | `tools/unattended/check-unattended.sh#read_argv_flags` | the driver's top-level flags, check 26 |
| `rendered` | 5 | marker | `tools/playbook/render_playbook.py#render_reference_pages` | a reference page's head line, compared under `--check`; `render_reference_page` writes it |
| `item` | 5 | label | `tools/loop/loop_items.py#RENDER_PROBE` | the delta report's `[gov:item ` lines |
| `alpha` | 4 | label | `tools/playbook/fixtures/composition.py#arm_over_budget` | a fixture origin's label in the budget line |
| `resume-schedule-set`, `resume-schedule-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh@b27a85448363:3867` | check 46's closed set and default |
| `one-extractor` | 3 | waiver | `tools/memory-tree/check-memory-hygiene.test.sh@caa7a9376368:2117` | the suite's one admitted extractor |
| `literal-resolve` | 3 | waiver | `tools/codebase-map/selftest.py#test_kit_commits_to_abspath` | the `resolve()` ban's skip |
| `lander-mode-set`, `lander-mode-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh@b27a85448363:3841` | check 45's closed set and default |
| `feature` | 2 | marker | `tools/playbook/record_extract.py#FEATURE_RE` | a feature-tag anchor |
| `unit` | 1 | label | `tools/playbook/render_playbook.py#render_delta_report` | the origin label of a unit no origin claims |
| `roles` | 1 | label | `tools/playbook/render_playbook.py#render_delta_report` | the roles origin's label, quoted in `help/composition.md` |
| `fixture-mark` | 1 | fixture | `tools/playbook/gov_tag.py#MEMORY_FILES` | a planted marker its scratch tree's extractor reads |
| `demo` | 1 | label | `tools/govkit/selftest.py#check_update_safety` | a fixture origin's label in a delta line |
| `conf-allow` | 1 | pair | `tools/unattended/check-unattended.test.sh@3c2363c8abe4:7019` | the stem a sed address names both by |
| `argv` | 1 | pair | `tools/unattended/check-unattended.sh@b27a85448363:5157` | the stem its comment names the pair by |
| `root-fixture` | 1 | — | none | a claim in a comment; S4 corrects it |

Thirty-three whole words, two stems and one stale claim: 35 members (DERIVED at HEAD `1bdcd8f33`).
Rev-6 counted 21 members at base `5fede642` (PINNED); since then `an-older-writer-mark` left the tree,
fifteen words arrived, and the fan-out readers moved from `tools/hooks/agent-cap.js`, which HEAD no
longer tracks, to `tools/workflows/check-verifier-fanout.js`. The five `label` words are origin labels
`tools/playbook/render_playbook.py#render_delta_report` composes as `gov:<origin>` and `gov:<kind>`,
written into fixtures and help pages that quote its output (§8 F6).

### The registry row

```toml
[[marker]]
word = "argv-begin"
reader = "tools/unattended/check-unattended.sh"
reads = "read_argv_flags: the driver's top-level flags between the argv pair, check 26"
kind = "pair"
owner = "TOOL-dLinkedLibrary-12"
```

### The module's shape

```python
ARMS = {"markers": check_marker_words}        # TOOL-dLinkedLibrary-4 and -17 add theirs
def main(argv): ...                            # check [--only <arm>] · --selftest
def run_selftest(): ...                        # the arm of §7
```

Each finding line opens `annotations: <arm>: `, so the leg TOOL-dLinkedLibrary-7 adds reads one prefix.

`annotations.py` imports `record_find` as a module, never `from record_find import`, and
`check_marker_words` calls `record_find.load_tag_index()` inside its body, never at import, reading
the extractor from the `record_extract` it returns. That is the one reach AC7 greps for.

### The region factory

`annotations.py` reads no marker-delimited region: it finds a word anywhere on a line through the
playbook kit's `MARKER_RE`, and holds no module-level marker constant of its own. The census of
`tools/lib/region.py#scan_census` counts a constant whose name `tools/lib/region.py#CONSTANT_NAME_RE`
matches and whose value opens `<!--` or `#`, used by a string method or an equality test, so it counts
nothing in this module, and AC8 observes that. The factory's contract is a line equal to a marker and
a pair of such lines; a word inside a line is outside it. `.githooks/pre-commit` gains a comment and no
reader, and the toml, the README and the help page are data and prose.

### Inventory

| Minted | Kind | Lexicon cell, asked at HEAD `1bdcd8f33` |
|---|---|---|
| `tools/memory-tree/marker-words.toml` | registry | none: no `toml.file` cell is declared |
| `tools/memory-tree/annotations.py` | module, CLI verb `check` | none: no `py.file` cell is declared |
| `read_marker_words`, `check_marker_words`, `main`, `run_selftest` | Python functions | `py.function`: each answered OK |
| `check`, the CLI verb | asked as `py.function` | OK, `check` a declared verb |
| `ARMS` | Python constant | none: no `py.constant` cell is declared |
| the 35 `[[marker]]` rows | registry rows | none |

The lexicon refuses no minted name and reads none as unruled, so `.lexicon.conf`'s
`VERB_OFFENDER_PIN` does not move and `.lexicon.conf` is not in Files touched. A helper the builder
adds beyond these is asked with `python tools/lexicon/lexicon.py --suggest <name> --as py.function`
at the pass.

### Migration

None: the registry is new, and every word the tree carries at the pass is a row, so the first run is
green over it.

### Rollout

Live as a CLI at landing; the bar reads it once TOOL-dLinkedLibrary-7's leg lands in this build.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S3, S5
- `tools/memory-tree/marker-words.toml`: S2
- `.githooks/pre-commit`: S4's comment
- `tools/memory-tree/kit.toml`: S6, the `playbook-render` row's `why`
- `tools/memory-tree/README.md`: S6, one paragraph
- `help/tags.md`: S6, the `marker` row

### Alternatives rejected

- **A `members` column on the namespace row.** The row is PLAY-dOrderedCharter-19 S2's schema; a list
  there changes a parent's registry, and a word's reader and kind do not fit one cell.
- **Registering `root-fixture`.** A row would make a false comment true by declaration; S4 corrects the
  comment instead.

## 5. Production-readiness checklist

- security — read-only over tracked text; no write path.
- perf / scale — one extractor pass over the tracked files outside the memory tree, as the index build
  already makes; the playbook kit is loaded once per run.
- error / empty / loading states — an empty population prints `unarmed` and exits 1, never green over
  nothing; an unresolved playbook kit prints `refused` and exits 2; an unreadable registry is a named
  refusal.
- observability — every refusal names the word, the path and the line; unread words print every run.
- risks — a new `gov:` word in a tool, an origin label in a fixture included, now needs a registry row
  in the same commit; the refusal names it.
- testing — AC1 to AC9 by a pass; the arm of §7 at the close.
- migration — none.
- user docs — `help/tags.md`'s `marker` row names the registry and the CLI; the memory-tree README
  gains the paragraph.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py check --only markers` runs from the memory-tree kit's
  directory at the pass tip, it exits 0 and prints `annotations: markers: unread — bounded-fanout`
  once, and every word the census command of §4 prints, one trailing hyphen stripped and
  `root-fixture` gone, has a row in `marker-words.toml`.
  Red when: a word of the tree has no row, or the unread word prints nothing.
  figure: DERIVED at the pass; 35 members at HEAD `1bdcd8f33`.
- **AC2** — When a scratch tool file carrying `# gov:planted-word` is added to a scratch clone and
  `python annotations.py check --only markers` runs there, it exits 1 printing
  `unregistered gov: word planted-word` and the file's path and line.
  Red when: the planted word passes.
- **AC3** — When a row `word = "never-written"` is added to the registry in a scratch clone, the check
  exits 1 printing `never-written is registered and appears nowhere`.
  Red when: a registered word with no site passes.
- **AC4** — When the registry in a scratch clone holds a row whose `reader` names an untracked path, a
  row whose `kind` is `other`, or a second row for `kit`,
  `python annotations.py check --only markers` exits 1 naming the row.
  Red when: a malformed registry is read as valid.
- **AC5** — When the check runs over a scratch clone whose `memory/` carries a record quoting
  `gov:planted-word`, it exits 0.
  Red when: a word quoted in a record is refused.
- **AC6** — When `git grep -n "gov:root-fixture" -- . ':!memory'` runs at the pass tip, it prints
  nothing.
  Red when: the comment still claims the marker.
- **AC7** — When `git grep -n -E "read_namespaces|^ *(import|from) +(tag_index|record_extract)" --
  tools/memory-tree/annotations.py` runs at the pass tip, it prints nothing, and `git grep -n -E
  "load_tag_index|MARKER_RE" -- tools/memory-tree/annotations.py` prints the one call F4 (a) picks,
  indented inside a function body, and no second.
  Red when: the check imports the playbook kit at import time, reads the namespace registry, or holds a
  second reach beside the one F4 picks.
- **AC8** — When `python tools/lib/region.py --census | grep -F annotations.py` runs at the pass tip,
  it prints nothing.
  Red when: the module reads a marker region by a constant of its own outside the factory.
- **AC9** — When `git grep -n -F annotations.py -- tools/memory-tree/kit.toml help/tags.md
  tools/memory-tree/README.md` runs at the pass tip, each of the three files prints at least one line.
  Red when: the reach is undeclared, or the CLI is unnamed on the help page or in the README.

## 7. Gates

`memory hygiene` · `policy fixtures` · `kit version markers` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC2 AC3 AC4 AC5 · its selftest's scratch tree with a planted unregistered word, a registered word no file carries, a malformed row and a quoted word under the memory root, the failing case each passing the check · none

The arm runs under the `annotations` leg TOOL-dLinkedLibrary-7 lands, which runs this module's
`check` and `--selftest`; until it lands the main loop runs the arm at the close. `policy fixtures`
is the leg `tools/memory-tree/kit.toml` trips; `kit version markers` and `lexicon naming predicates`
carry no guard and run on every change.

## 8. Open questions

- **F1 — Which text is the population: every tracked file, or every file outside the memory tree?**
  Options: (a) every tracked file, the extractor's own population; (b) outside `MEMORY_ROOT`. Records
  quote markers as evidence (this build's specs quote `gov:note` before TOOL-dLinkedLibrary-4 registers
  it), so (a) reds on a quotation that marks nothing and would make every record writer register words.
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F2 — How are the two fragments registered?** `gov:conf-allow-` sits in a sed address
  (`tools/unattended/check-unattended.test.sh@3c2363c8abe4:7019`) and `gov:argv` in a comment naming
  the sentinel pair (`tools/unattended/check-unattended.sh@b27a85448363:5157`). Options: (a) rewrite
  both to whole words; (b) register each as a `pair` stem, the check stripping one trailing hyphen.
  (a) edits the unattended kit's own suite, whose run is waived for this landing (README rule 8), so
  its edit would land unobserved. (b) is true to what each site names, the pair by its stem.
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes:
  none
- **F3 — Is a word nothing reads refused?** Options: (a) refused, `bounded-fanout` cleared from its
  sites in this unit; (b) registered with `reader = "none"` and printed `unread` on every run. The
  clause asks for members over the existing words, and (a) edits the workflow scripts and their
  templates for a marker the review protocol still documents
  (`tools/workflows/REVIEW-PROTOCOL.template.md@81238a960b4c:130`). Recommendation (b). Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F4 — How does `annotations.py` reach the playbook kit's `extract_marker`?** The rev-4 precondition
  assumed a memory-tree `record_extract.py`; as built the extractor is
  `tools/playbook/record_extract.py#extract_marker`, which imports `tag_index`. Options: (a) at call
  time through `tools/memory-tree/record_find.py#load_tag_index`, which already reaches the playbook
  kit's `record_extract` and `tag_index` by the inline `resolve_kit_dir` block under the `playbook-render`
  `requires_if` row of `tools/memory-tree/kit.toml` (TOOL-dTotalRecall-43 S10), that row's `why` gaining
  this reader, and an unresolved kit printing one `refused` line, exit 2; (b) a subprocess verb, a
  `--print-markers` flag on the playbook kit's `record_extract.py` read as
  `tools/playbook/tag_index.py#read_roles_rows` reads the roles kit's `--print-rows`; (c) a parity copy
  of `MARKER_RE` in memory-tree under a parity row; (d) the check moved into the playbook kit, beside
  its extractor. Recommendation: (a), the seam memory-tree already holds for this exact reach, with no
  new verb, copy or module move. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (d) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — Who registers `note` and `feature`, which HEAD now carries?** Rev-6 left both to
  TOOL-dLinkedLibrary-4, to add with the first line that writes each. At HEAD `1bdcd8f33`
  `tools/playbook/edge_grammar.py#NOTE_RE` reads `gov:note` and `tools/playbook/record_extract.py#FEATURE_RE`
  reads `gov:feature`, so S3's first run reds on both unless a row declares them. Options: (a) this
  unit registers both at their HEAD readers, and unit 4 re-points each row's `reader` when its parser
  lands; (b) the population drops both words until unit 4 lands; (c) both stay unregistered and the
  first run is red until unit 4 lands. (a) keeps the both-ways check whole and the Migration line true;
  (b) carves a word list into the check that unit 4 must remember to remove; (c) lands a red check.
  Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — How are origin labels registered?** `tools/playbook/render_playbook.py#render_delta_report`
  composes `gov:<origin>` and `gov:<kind>` labels, and fixtures and help pages quoting its output carry
  `alpha`, `demo`, `item`, `roles` and `unit`. None marks a line for a reader of markers. Options:
  (a) a fifth kind, `label`, each word a row whose `reader` is the path that composes or asserts it;
  (b) each word a `fixture` row; (c) the population drops `help/` and fixture text. (a) states what
  each word is and keeps every site in the check; (b) names `help/composition.md`'s labels fixtures,
  which they are not; (c) drops real markers with them, `gov:rendered` among them, and edits the
  parent's population. Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 12, the brief's I13, scout B's row 12 and
  census, every word re-counted and its reader verified at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-40, TOOL-dLinkedLibrary-48, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-62, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 precondition and S3 · §3 Edges · §6 AC7 · §10 · re-grounded on
  TOOL-dGroundRules-1 §4 and PLAY-dOrderedCharter-19 S2, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 38: `check_marker_words` calls
  memory-tree's own `record_extract.extract_marker`, never the playbook kit's `read_namespaces`, and AC7
  reds a read through it.
- rev-5 · 2026-12-03 · §2 precondition and S3 · §3 Edges · §6 AC7 · §7 · §8 F4 added, open · §10 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the extractor is stated as built, the playbook kit's `tools/playbook/record_extract.py#extract_marker`, out of memory-tree's import reach; how the check reaches it is the open fork F4, and AC7 now reds an import-time reach or a second reach in place of grepping for an in-kit call, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 16.
- rev-6 · 2026-12-03 · §9 · the rev-5 line cites the extractor by its tracked path, `tools/playbook/record_extract.py#extract_marker`; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.
- rev-7 · 2026-12-05 · §1 · §2 precondition S1 S2 S3 S4 S5 S6 · §3 · §4 · §5 · §6 AC1 AC4 AC7 AC8 AC9 ·
  §7 · §8 F2 F3 F5 F6 · §10 · K1: the kit version bump moves to §3, since `tools/push-main.sh`'s head
  comment (TOOL-aMendedFleet-65) mints it at landing, so `check-memory-hygiene.sh` leaves Files touched
  and `branch-guard self-test` leaves §7; K2: every minted name was asked of the lexicon and none is
  refused or unruled, so `.lexicon.conf` stays out, §4's Inventory records each answer and S5 names
  `main` and `run_selftest`; K3: §4 gains The region factory, saying `annotations.py` reads no marker
  region and the census counts nothing in it, and AC8 observes that; K4: every code claim is re-read
  at HEAD `1bdcd8f33` and cited by symbol or blob-pinned line, the census is re-counted and marked
  DERIVED at 35 members, the fan-out readers re-cited at `check-verifier-fanout.js`, the
  `an-older-writer-mark` row dropped, F5 and F6 settled for the words HEAD added, F4 (a) written into
  §2 and S3, S6 added for the `kit.toml` row F4 already named and the `help/tags.md` row that does
  cover markers, by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.

## 10. Reuse audit

The seams extended are TOOL-dTotalRecall-9 S1's `extract_marker`, the playbook kit's
`tools/playbook/record_extract.py#extract_marker`, the function its `marker` namespace row names,
reached through `tools/memory-tree/record_find.py#load_tag_index` as §8 F4 picks, so this unit adds
members and a check and no second scan; and the both-ways registry check
`tools/memory-tree/gotchas.py#check_invariant` and `tools/memory-tree/gotchas.py#load_leg_names`
already make for a token against a declared set, whose refusal shapes S1 and S3 follow.
`python tools/codebase-map/reuse_lookup.py "refuse a comment marker word that no registry
declares"` ranked name stems (`declares` in `gotchas.py`, two refusal classes, `declared_list`); none
reads a marker vocabulary, so no existing seam fits the member registry, and S1 adds it beside the
module that grades the other annotation arms. The region factory, `tools/lib/region.py`, reads a
marker line and a pair of them, not a word inside a line, so it is not this check's seam (§4). Scout B
counted 19 words and 2 fragments over `tools` and `skills` at base `5fede642` (PINNED); over every
tracked file outside `memory/` at HEAD the count is §4's. The recall query returned scout B's row 12,
TOOL-dTotalRecall-9 S1, and the annotations research's census naming the `gov:root-fixture` comment
of `.githooks/pre-commit`, now at `.githooks/pre-commit@2f5585c78fd8:131`.

Recall terms used: `python tools/memory-recall/query.py "which gov: marker words exist and which check reads each one" --terms "gov: marker namespace extract_marker marker.word registry unregistered word conf-allow argv-begin fixed-verifiers literal-python"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@f926999728a7 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@f926999728a7 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md]
