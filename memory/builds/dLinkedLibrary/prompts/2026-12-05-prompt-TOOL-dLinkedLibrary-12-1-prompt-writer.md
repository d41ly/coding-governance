**Serves:** log TOOL-dLinkedLibrary-12
**Caused-by:** TOOL-dLinkedLibrary-12

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-12

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-12 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md role-sha=05124eca6a8e task-sha=5e64f5073657 -->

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
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-12`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:146caf6ccb61 class=claimed -->

Frame a rev-7 revision of TOOL-dLinkedLibrary-12 that re-grounds the spec at HEAD before its build: drop the branch-side KIT_MEMORY_TREE_VERSION bump into §3 (K1), name every minted function the lexicon accepts (K2), place annotations.py against TOOL-dLinkedLibrary-18's region census (K3), and re-read and re-cite every code claim at HEAD (K4).

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:c3ed262c31ed class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-12`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md` (rev-6, base `5fede642`)
so it can be built as written at HEAD. Its two built siblings each diverged at their first pass on defects
a re-read would have found, so this revision re-reads every claim the spec makes about code at HEAD and
folds each one that no longer holds. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
- **K1 — the kit-version bump.** Files touched names `tools/memory-tree/check-memory-hygiene.sh` for
  `KIT_MEMORY_TREE_VERSION` alone. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit
  versions are minted at landing and a branch owes no bump, and `tools/govkit/govkit.py#cmd_mint` writes
  them into the prepared merge. Drop the bump into §3 Non-goals, as spec 25 rev-4 and spec 18 rev-5 did.
  Keep the file in Files touched only if another scope item still edits it. Take any §7 leg that only
  that file tripped off the leg line (`python tools/check-spec-tokens.py --list`).
- **K2 — the lexicon.** `.lexicon.conf`'s `VERB_OFFENDER_PIN` is a two-sided equality, so a minted name
  the lexicon refuses or reads as unruled moves that leg red. Ask
  `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for every function, type, module and CLI
  verb the spec mints (`check_marker_words` and `annotations.py`'s `check` verb among them). Rename any it
  refuses, or put `.lexicon.conf` in Files touched with the pin re-measured; spec 18's F6 is the precedent.
- **K3 — the region factory.** TOOL-dLinkedLibrary-18 is CLOSED at `94a19caa5`. It added
  `tools/lib/region.py` and the census `python tools/lib/region.py --census`, which counts a module-level
  marker constant read by a string method outside a `region_py` block. If `annotations.py`, or any file
  this spec edits, reads a marker line, say whether it reads through the factory, or why the census does
  not count it.
- **K4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them:
  `.githooks/pre-commit`'s probe comment (S4), `tools/playbook/record_extract.py#extract_marker` (S3, F4),
  §4's census of words and readers, and AC6 and AC7's greps. Re-cite each as `path#symbol` or blob-pinned.
  Re-count the census at HEAD and mark it DERIVED.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-7 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
- The spec is at rev-7, with a §9 line naming K1 to K4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md@c912a126dc76 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening F1 to F4 beyond what K1 to K4 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md@3051fef09b78 class=claimed -->

````
# TOOL-dLinkedLibrary-12 — the `marker` namespace's members, one per existing `gov:` word, and the check that refuses an unregistered one

**Status:** DEFERRED · rev-6 · 2026-10-28 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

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
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

The `gov:` prefix marks a line for a machine: a version marker, a fan-out claim, a region pair, an
idiom-ban waiver. At base it is spelled 21 ways outside the memory tree, one of them in a comment that
claims a marker no file carries, one read by nothing since the check that read it retired, and two
written as fragments, and nothing says which words exist or which check reads each (the systems round's
M33, `systems.md:322-331`). TOOL-dTotalRecall-9 S1 registers the `marker` namespace and its extractor
`extract_marker`, tag `marker.<word>`; this unit gives the namespace its members, one per existing word
with the check that reads it, and refuses a `gov:` word no member declares.

## 2. Scope (IN)

Precondition, landed: TOOL-dTotalRecall-9 S1's `extract_marker` and its `marker` row in
`tools/playbook/namespaces.toml`, which names it as `record_extract:extract_marker`. As built (TOOL-dTotalRecall-9
S1 and §8 F7) the extractor is the playbook kit's, `tools/playbook/record_extract.py#extract_marker(_ctx,
_path, text=None)`, a module that imports `tag_index` at load; it returns `(tag, kind, line, end_line,
text)` rows, one per word per file at the word's first line, by `tools/playbook/record_extract.py#MARKER_RE`.
No memory-tree `record_extract.py` exists, so a memory-tree `annotations.py` cannot call the extractor
in its own kit. A kit imports no sibling kit at import time (TOOL-dGroundRules-1 §4), and
PLAY-dOrderedCharter-19 S2's `read_namespaces` is the playbook kit's (`tools/playbook/tag_index.py`), so
this unit reads no namespace row and adds no second extractor; how it reaches the playbook kit's one
is §8 F4, open.

- **S1** — The member registry, `tools/memory-tree/marker-words.toml`: one `[[marker]]` row per word,
  with `word`, `reader` (the tracked path that reads it, or `none`), `reads` (one line: what the reader
  does with it), `kind` (`marker`, `pair`, `waiver` or `fixture`) and `owner` (the unit that registered
  it). `read_marker_words(root)` in `tools/memory-tree/annotations.py` reads it and refuses a row
  missing a field, a duplicate `word`, a `word` outside the namespace grammar's `seg`, or a `reader` that
  is neither `none` nor a tracked path. Observed by AC1 and AC4.
- **S2** — The members, one row per word of §4's census, re-counted at the pass by S3's own population:
  nineteen whole words and two family stems, `argv` and `conf-allow`, which name a begin and end pair
  and are written as stems in two places. Observed by AC1.
- **S3** — The check, `check_marker_words(root, conf)` in `tools/memory-tree/annotations.py`, the first
  arm of the module's CLI `python tools/memory-tree/annotations.py check [--only markers]`. It runs
  the `marker` namespace's extractor, the playbook kit's `extract_marker`, reached as §8 F4 picks, over
  every tracked file outside `MEMORY_ROOT`, each word's site the line of its first row in that file,
  strips one trailing
  hyphen from a word (a stem written as a prefix), and refuses both ways: a word no row declares, printed
  `annotations: markers: unregistered gov: word <word> at <path>:<line>`; a row whose word no file
  carries, printed `annotations: markers: <word> is registered and appears nowhere`. A row whose
  `reader` is `none` prints `annotations: markers: unread — <word>: <reads>` and does not red. Exit 1 on
  any refusal. Observed by AC2, AC3 and AC5.
- **S4** — The stale claim at its source. `.githooks/pre-commit:110` says a probe "carries an in-line
  `gov:root-fixture` marker"; TOOL-aRepatriatedFork-30 made the install-prefix gate a pure ban and no
  line carries the marker. The comment is rewritten to name no marker, so the word leaves the census
  rather than being registered. Observed by AC6.
- **S5** — The module, `tools/memory-tree/annotations.py`, created here with the CLI's `check` verb, its
  `--only <arm>` filter, an `ARMS` table holding `markers` alone, and its `--selftest`. Shared interface
  I10's other arms are TOOL-dLinkedLibrary-4's and TOOL-dLinkedLibrary-17's, each one more `ARMS` entry.
  Observed by AC2.

## 3. Non-goals (OUT)

- The extractor, the namespace row and the index rows: TOOL-dTotalRecall-9 S1's, called here.
- The `gov:note`, `gov:feature`, `gov:end` and `gov:legacy` words: TOOL-dLinkedLibrary-4,
  TOOL-dLinkedLibrary-17 and TOOL-dLinkedLibrary-23 each add their row with the first line that writes
  the word.
- Retiring `gov:bounded-fanout`, which nothing reads since TOOL-dGroundRules-10 (`2ebafd441`): the
  clause registers the existing words; S3 prints it `unread` on every run, and the 13 sites are the
  owner's to keep or clear.
- The waiver words as ledger populations: no clause of this build registers them; TOOL-dWitnessedBar-13
  owns the factory that would.
- The `annotations` leg: TOOL-dLinkedLibrary-7 adds the row that runs `annotations.py check`.
- `gov:` words inside `memory/`: records quote markers as evidence, and a quoted word marks nothing.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-4` — `marker`, the namespace's member registry it adds the `note`, `feature` and `end` rows to, and `annotations.py`'s `ARMS` table its arms join
- **hands-off** `TOOL-dLinkedLibrary-7` — `marker`, the members whose rows the lookup's query arm reads, and `annotations.py --selftest` the `annotations selftest` leg runs
- **hands-off** `TOOL-dLinkedLibrary-23` — `marker`, the member registry its `legacy` row joins
- **consumes-from** external — dTotalRecall's `extract_marker` and the `marker` namespace row (TOOL-dTotalRecall-9 S1); dOrderedCharter's namespace registry (PLAY-dOrderedCharter-19 S2), whose `marker` row names the playbook kit's extractor this unit reaches as §8 F4 picks
- **hands-off** `TOOL-dLinkedLibrary-40` — `marker-words.toml`, the registry the `legacy` row joins (id 3)
- **hands-off** `TOOL-dLinkedLibrary-48` — `read_marker_words` and `check_marker_words`, whose reader resolution and owned-row rule unit 48 states for an adopter (id 59)
- **hands-off** `TOOL-dLinkedLibrary-52` — `annotations.py`'s selftest plants, which unit 52 composes at run time (id 14)
- **hands-off** `TOOL-dLinkedLibrary-62` — S1's refusal of an untracked `reader` and AC4, which unit 62 keeps live for rows this repository's builds own (id 26 of the spec audit of units 37 to 53)

## 4. Design

### The census

Read at base `5fede642` with `git grep -ohE "gov:[a-z0-9][a-z0-9-]*" -- . ':!memory' | sort | uniq -c`,
each reader verified at the line cited. The counts are PINNED at base; S3 re-derives them.

| word | sites | kind | reader | what it reads |
|---|---|---|---|---|
| `kit` | 201 | marker | `tools/check-kit-versions.sh` | each kit's version marker against its constant |
| `fixed-verifiers` | 52 | marker | `tools/hooks/agent-cap.js` | `FIXED_MARK` (:455), a fan-out split claim |
| `sequential-agents` | 36 | marker | `tools/hooks/agent-cap.js` | `SEQ_MARK` (:487), a sequential loop's bound |
| `playbook` | 21 | pair | `tools/playbook/render_playbook.py` | `REGION_OPEN`/`REGION_CLOSE` (:121-122) |
| `literal-python` | 21 | waiver | `tools/lib/resolve-python.test.sh` | the idiom ban's skip (:603) |
| `fixed-writers` | 18 | marker | `tools/hooks/agent-cap.js` | `WRITER_MARK` (:464) |
| `handoff` | 16 | marker | `tools/hooks/agent-cap.js` | `HANDOFF_MARK` (:1621); `tools/roles/handoff.py` writes it (:420) |
| `bounded-fanout` | 13 | marker | `none` | unread since TOOL-dGroundRules-10 retired agent-cap's counting |
| `conf-allow-begin`, `conf-allow-end` | 8, 10 | pair | `tools/unattended/check-unattended.sh` | check 22's allow-list region (:3303-3309) |
| `conf-allow` | 1 | pair | `tools/unattended/check-unattended.test.sh` | the stem a sed address names both by (:6404) |
| `argv-begin`, `argv-end` | 6, 5 | pair | `tools/unattended/check-unattended.sh` | `read_argv_flags`, check 26 (:221-226) |
| `argv` | 1 | pair | `tools/unattended/check-unattended.sh` | the stem its comment names the pair by (:4594) |
| `resume-schedule-set`, `resume-schedule-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh` | check 46's closed set and default (:3356-3358) |
| `lander-mode-set`, `lander-mode-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh` | check 45's closed set and default (:3330-3332) |
| `one-extractor` | 3 | waiver | `tools/memory-tree/check-memory-hygiene.test.sh` | the suite's one admitted extractor (:1742) |
| `literal-resolve` | 3 | waiver | `tools/codebase-map/selftest.py` | the `resolve()` ban's skip (:352) |
| `an-older-writer-mark` | 2 | fixture | `tools/workflows/unattended-build.test.sh` | a planted stale writer marker (:2107) |
| `root-fixture` | 1 | — | none | a claim in a comment; S4 corrects it |

Nineteen whole words, two stems, and one stale claim: 21 members. The systems record counted "20 words"
(`systems.md:325`) at an earlier tree.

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
```

Each finding line opens `annotations: <arm>: `, so the leg TOOL-dLinkedLibrary-7 adds reads one prefix.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/memory-tree/marker-words.toml` | registry | none |
| `tools/memory-tree/annotations.py` | module, CLI `check` | none |
| `read_marker_words`, `check_marker_words`, `ARMS` | Python | `py.function`, asked at the pass |
| the 21 `[[marker]]` rows | registry rows | none |

### Migration

None: the registry is new, and every word the tree carries at the pass is a row, so the first run is
green over it.

### Rollout

Live as a CLI at landing; the bar reads it once TOOL-dLinkedLibrary-7's leg lands in this build.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S3, S5
- `tools/memory-tree/marker-words.toml`: S2
- `.githooks/pre-commit`: S4's comment
- `tools/memory-tree/README.md`: the CLI and the registry, one paragraph
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **A `members` column on the namespace row.** The row is PLAY-dOrderedCharter-19 S2's schema; a list
  there changes a parent's registry, and a word's reader and kind do not fit one cell.
- **Registering `root-fixture`.** A row would make a false comment true by declaration; S4 corrects the
  comment instead.

## 5. Production-readiness checklist

- security — read-only over tracked text; no write path.
- perf / scale — one extractor pass over the tracked files outside the memory tree, as the index build
  already makes; a run over the index's rows needs no second read.
- error / empty / loading states — an empty `marker` namespace is the extractor's `unarmed`, which S3
  prints and exits 1 on, never green over nothing; an unreadable registry is a named refusal.
- observability — every refusal names the word, the path and the line; unread words print every run.
- risks — a new `gov:` word in a tool now needs a registry row in the same commit; the refusal names it.
- testing — AC1 to AC6 by a pass; the arm of §7 at the close.
- migration — none.
- user docs — no page under `help/` covers markers; `tools/memory-tree/README.md` gains the paragraph.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py check --only markers` runs at the pass tip, it exits 0, prints
  `annotations: markers: unread — bounded-fanout` once, and every word the census command of §4 prints
  has a row in `marker-words.toml`.
  Red when: a word of the tree has no row, or the unread word prints nothing.
  figure: DERIVED at the pass; 21 words at `5fede642`.
- **AC2** — When a scratch tool file carrying `# gov:planted-word` is added to a scratch clone and
  `python annotations.py check --only markers` runs there, it exits 1 printing `unregistered gov: word
  planted-word` and the file's path and line.
  Red when: the planted word passes.
- **AC3** — When a row `word = "never-written"` is added to the registry in a scratch clone, the check
  exits 1 printing `never-written is registered and appears nowhere`.
  Red when: a registered word with no site passes.
- **AC4** — When the registry in a scratch clone holds a row whose `reader` names an untracked path, or a
  second row for `kit`, `python annotations.py check --only markers` exits 1 naming the row.
  Red when: a malformed registry is read as valid.
- **AC5** — When the check runs over a scratch clone whose `memory/` carries a record quoting
  `gov:planted-word`, it exits 0.
  Red when: a word quoted in a record is refused.
- **AC6** — When `git grep -n "gov:root-fixture" -- . ':!memory'` runs at the pass tip, it prints nothing.
  Red when: the comment still claims the marker.
- **AC7** — When `git grep -n -E "read_namespaces|^ *(import|from) +(tag_index|record_extract)" --
  tools/memory-tree/annotations.py` runs at the pass tip, it prints nothing, and `git grep -n -E
  "load_tag_index|record_extract|MARKER_RE" -- tools/memory-tree/annotations.py` prints the one reach
  §8 F4 picks, and no second.
  Red when: the check imports the playbook kit at import time, reads the namespace registry, or holds a
  second reach beside the one F4 picks.

## 7. Gates

`memory hygiene` · `policy fixtures` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/annotations.py · covers AC2 AC3 AC4 AC5 · its selftest's scratch tree with a planted unregistered word, a registered word no file carries, a malformed row and a quoted word under the memory root, the failing case each passing the check · none

The arm runs under the `annotations` leg TOOL-dLinkedLibrary-7 lands, which runs this module's
`check` and `--selftest`; until it lands the main loop runs the arm at the close.

## 8. Open questions

- **F1 — Which text is the population: every tracked file, or every file outside the memory tree?**
  Options: (a) every tracked file, the extractor's own population; (b) outside `MEMORY_ROOT`. Records
  quote markers as evidence (this build's specs quote `gov:note` before TOOL-dLinkedLibrary-4 registers
  it), so (a) reds on a quotation that marks nothing and would make every record writer register words.
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F2 — How are the two fragments registered?** `gov:conf-allow-` sits in a sed address
  (`tools/unattended/check-unattended.test.sh@e11070d4:6404`) and `gov:argv` in a comment naming the sentinel pair
  (`tools/unattended/check-unattended.sh@9791ecba:4594`). Options: (a) rewrite both to whole words; (b) register each as a `pair`
  stem, the check stripping one trailing hyphen. (a) edits the unattended kit's own suite, whose run is
  waived for this landing (README rule 8), so its edit would land unobserved. (b) is true to what each
  site names, the pair by its stem. Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated):
  (b). widens: none · relaxes: none
- **F3 — Is a word nothing reads refused?** Options: (a) refused, `bounded-fanout` cleared from 13 sites
  in this unit; (b) registered with `reader = "none"` and printed `unread` on every run. The clause asks
  for members over the existing words, and (a) edits eight workflow scripts and their templates for a
  marker the review protocol still documents (`tools/workflows/REVIEW-PROTOCOL.template.md:122`).
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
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

## 10. Reuse audit

The seams extended are TOOL-dTotalRecall-9 S1's `extract_marker`, the playbook kit's
`tools/playbook/record_extract.py#extract_marker`, the function its `marker` namespace row names,
reached as §8 F4 picks, so this unit adds members and a check and no second scan; and the both-ways registry check `check_invariant` and `load_leg_names` already make for a token
against a declared set (`tools/memory-tree/gotchas.py@87ca3de6:191`, :400-447), whose refusal shapes S1 and S3
follow. `python tools/codebase-map/reuse_lookup.py "refuse a comment marker word that no registry
declares"` ranked name stems (`declares` in `gotchas.py`, two refusal classes, `declared_list`); none
reads a marker vocabulary, so no existing seam fits the member registry, and S1 adds it beside the
module that grades the other annotation arms. Scout B counted 19 words and 2 fragments over `tools` and
`skills`; over every tracked file outside `memory/` the count adds `gov:root-fixture` in
`.githooks/pre-commit`, a stale claim S4 corrects, and `gov:literal-python` once more in
`.githooks/straggler-guard.sh`. The recall query returned scout B's row 12, TOOL-dTotalRecall-9 S1, and
the annotations research's census naming `.githooks/pre-commit:103`'s `gov:root-fixture`, which has
moved to :110.

Recall terms used: `python tools/memory-recall/query.py "which gov: marker words exist and which check reads each one" --terms "gov: marker namespace extract_marker marker.word registry unregistered word conf-allow argv-begin fixed-verifiers literal-python"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d6d044acb12c class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d6d044acb12c class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md]
