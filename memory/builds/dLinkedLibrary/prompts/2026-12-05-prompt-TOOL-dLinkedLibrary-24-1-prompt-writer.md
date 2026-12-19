**Serves:** log TOOL-dLinkedLibrary-24
**Caused-by:** TOOL-dLinkedLibrary-24

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-24

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-24 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-1-prompt-writer.md role-sha=05124eca6a8e task-sha=c23ef7336b03 -->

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
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:0de4dd60760e class=claimed -->

Revise TOOL-dLinkedLibrary-24 to rev-4 per its revision brief: re-ground S1 and S7 on unit 22's as-built class fields and report, give one answer to 'is this class gated' beside the existing check_ungated predicate, restate S7's occurrence reader against review_dispose.py as dDeclaredLoop built it, re-cite every bare path:line and re-measure its figures, and decide whether its nine scope items stay one unit.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:f12db47fe262 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md` (rev-3, base `5fede642`)
so it can be built as written at HEAD. Its precondition, TOOL-dLinkedLibrary-22, is CLOSED at `ac4d3e28e` and
red-fixed at `896fcbd8d`. Since base, `tools/memory-tree/gotchas.py` has gained code that answers part of
what this spec designs, and every bare line citation in the spec has moved. Fold each change below, and
re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
- **R1 — the class fields as unit 22 built them.** S1 adds `gate:`, `planted:`, `shape:` and `observed:`
  beside unit 22's keys in `build_record` and in `GOTCHA_FIELDS`' admitted set. Unit 22 landed
  `tools/memory-tree/gotchas.py#CLASS_FIELDS`, `#CAUSES` and `#check_class_fields`, and a per-cause section in
  `--report`. Restate S1, AC1 and S7's `--report` line against that code: which tuple admits the new keys,
  whether `check_class_fields` or a sibling validates `shape:`, and where S7's lines sit in the report unit
  22 reshaped.
- **R2 — the prose predicate already in the tree.** `tools/memory-tree/gotchas.py#check_ungated`,
  `#extract_gated_scope` and `#check_gate_token` (TOOL-dFairHearing-23 S21) read a class's prose gate and
  resolve its backticked tokens against tracked paths and leg names; no live path calls `check_ungated`, and
  `--all-ungated` is still absent. S2 derives the status, and S4 retires `DECLARES_RE`, `declares()` and
  `--declares`, while `check_ungated` cuts the body as `declares()` does. State one answer to "is this class
  gated": whether `check_ungated` is retired, re-pointed onto `derive_gate_status`, or kept, and what S5 and
  §8 F5 say about `--all-ungated` now. Two predicates answering one question is the
  `two-answers-to-one-question` class.
- **R3 — the occurrence reader as dDeclaredLoop built it.** TOOL-dDeclaredLoop-20 is CLOSED.
  `measure_class_occurrences` lives in `tools/workflows/review_dispose.py#measure_class_occurrences`, a
  different kit from `gotchas.py`, and `review.left-shift` is a key of `tools/policy/catalogue.toml`. Restate
  S7 and AC9 against that: how `gotchas.py` reads the count across kits in an adopter's install (the
  install-prefix posture: a kit derives a path from its own location or through `resolve_kit_dir`, and no
  shipped file spells a kit path), what "not installed" means, and whether §8 F6's ask still stands against
  the as-built `review_dispose.py classes`.
- **R4 — every other code claim.** `gotchas.py` is 1814 lines at HEAD (DERIVED), and every `:NNN` the spec
  cites has moved; the `resolve_prefix_token` parity row is now at a different line of
  `tools/lib/resolve-python.test.sh`; `DECLARES_RE` now also matches `documented check`. Re-cite each claim as
  `path#symbol` or blob-pinned, including the `HYGIENE.template.md` check 18 and 19 entries and the catalogue
  prose. Re-measure the 64, 57, 88 and 7 class counts at HEAD and pin each DERIVED or PINNED at a named sha.
  If §7's leg line misses a leg a touched file's guard trips, add it.
- **R5 — the build's scale.** The spec spans nine scope items and eleven criteria (DERIVED from rev-3).
  `doc.build-method#m2-the-spec-set-decompose-detect-classify-act` asks for one mechanism per spec. State
  whether it stays one unit or splits, for example the status and the check, the cut and the tiers, and the
  backfill. A split records the new unit ids in §9 and leaves each part buildable alone.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-4 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
- The spec is at rev-4, with a §9 line naming R1 to R5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-24` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code
span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief.md@4cdc4d751b6a class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R5 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md@7eb470edea5b class=claimed -->

````
# TOOL-dLinkedLibrary-24 — each bug class's gate status derived, never declared, and a gated class left off every checklist

**Status:** DEFERRED · rev-3 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 5 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0261@6566da73 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-24-deviation-241.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-24-deviation-241.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A bug class says whether a gate guards it in free prose: `DECLARES_RE` (`tools/memory-tree/gotchas.py@36cd4a98:74`)
admits "gated by", "gated in", "gated at" or "no machine gate" anywhere in the body, and nothing checks
that a named gate exists or refuses anything. At base 64 class records say they are gated and 7 of them
name a leg of the manifest. The night pass two's point 6 settled the shape (the owner's NT-25): a class is
`gated` only where it names a leg of the leg manifest and a planted case of the class that leg is seen to
refuse, `partly-gated` or `ungated` otherwise; a gated class leaves every checklist, the review's among
them; a syntactic class becomes a gate at its second occurrence; and a class's anchors are marked as
where it bit, never what triggers it (gap-mem-14, gap-mem-45). This unit derives that status and acts on
it.

## 2. Scope (IN)

Build-run precondition: TOOL-dLinkedLibrary-22's bug-class front matter and `GOTCHA_FIELDS`, landed
before this unit in this build. TOOL-dDeclaredLoop-20 S6's `measure_class_occurrences` and
`review.left-shift` (dDeclaredLoop's key) are read by S7 where landed; absent, S7's report line says so.

- **S1** — The fields, shared interface I5's second half: `gate: <leg name>`, `planted: <path>` and
  `shape: syntactic|judgement` (default `judgement`), joining TOOL-dLinkedLibrary-22's keys in
  `build_record` (`tools/memory-tree/gotchas.py@36cd4a98:271-286`) and in `GOTCHA_FIELDS`' admitted set (never its
  required set); and `observed: <verdict> <plant blob8> <argv hash8> <date>`, written only by S3. A
  `planted:` path is a unified diff under `memory/gotchas/planted/`, the class's mistake staged against
  the tree. Observed by AC1.
- **S2** — The status, `derive_gate_status(rec, legs, root)` in `gotchas.py`, returning one of `gated`,
  `partly-gated` or `ungated` with its reason (§4 "The derivation"): `gated` only when `gate:` names a leg
  of `LEG_MANIFEST` (read by `load_leg_names`, :191), `planted:` names a tracked file, and `observed:`
  reads `refused` at the plant's current blob and the leg's current argv. Observed by AC2 to AC5.
- **S3** — The observation, `python gotchas.py --observe <class>|--all`: for each class carrying `gate:`
  and `planted:`, a scratch clone of HEAD under the temp root, the leg's argv from the manifest with
  `{prefix}` resolved by an inline `resolve_prefix_token` block (its parity row, `tools/lib/resolve-python.test.sh@7b6b9fd4:177`),
  run clean and then with the plant applied by `git apply`; a clean run that exits non-zero records
  `unobservable`, a planted run that exits non-zero records `refused`, and one that exits 0 records
  `passed`. The verb writes the `observed:` line into the record and prints `observed — <class> ·
  <leg> · <verdict>`. Observed by AC4 and AC5.
- **S4** — The check, in `cmd_check` (:519) as check 18's class arm: a class whose `gate:` names a leg
  absent from the manifest, and a class whose observation reads `passed` at the plant's current blob,
  each red, naming the class, the leg and the reason. A class with `gate:` and no current observation
  prints `gotchas: <class> partly-gated — <reason>` at exit 0. The prose arm that asks a class to name a
  gate or say it has none is retired with `DECLARES_RE`, `declares()` and the `--declares` mode: the
  derived status is the one answer (§8 F1). Observed by AC2, AC3 and AC5.
  **Readers:** by name: `tools/memory-tree/gotchas.py` (`DECLARES_RE` :73-74, `declares` :261-268,
  the record field :280, check 18's class arm :559-561, the selftest arms :924-927, the `--declares` mode
  :1340-1352), `tools/memory-tree/HYGIENE.template.md:400-402` and its render `memory/HYGIENE.md:400-402`
  (check 18's class sentence) · by value: check 18's class arm (:559), which reds a record without the
  prose; the `--declares` mode's exit status, which no tracked file reads (`git grep -n -- "--declares"`
  finds only `gotchas.py`), and an adopter's own caller of it is READER NOT IN TREE.
- **S5** — The cut. `cmd_for_paths` (:671), the one selection path every checklist takes
  (`cmd_for_diff` :804 delegates into it, and the review harness passes `--for-diff`), leaves out every
  class whose status is `gated`, universal ones included, and prints one header line
  `# <n> gated class(es) left off: <names>`. Where `--all-ungated` exists in `gotchas.py` at the pass
  (TOOL-dFairHearing-15 S6), it prints every class whose status is not `gated`, in place of its stand-in
  "names no leg of `LEG_MANIFEST`". Observed by AC6.
- **S6** — Where it bit. An anchor under `MEMORY_ROOT` takes a fourth tier, `record`, after `basename`
  in `TIER_NAMES` (:80), so a class filed by one build is ordered last when that build's later reviews
  touch its records, and never at `path` tier; each checklist item's first line ends ` · bit at
  <the anchor that ranked it>`; `INDEX.md`'s `Anchors` column is headed `Bit at` and a `Gate` column shows
  S2's status; the catalogue prose says a class's anchors record where it bit and order a review's
  list, never what triggers it. A class whose every anchor selects no tracked path, neither universal nor
  gated, is red where check 19's dead-anchor arm was advisory (:577-584). Observed by AC7 and AC8.
- **S7** — The second occurrence. `gotchas.py --report` prints `left-shift owed — <class> · <n>
  occurrence(s) · <status>` for each `shape: syntactic` class whose occurrence count reaches the
  threshold `review.left-shift` names (`second-occurrence` 2, `every-class` 1, `owner-selects` listed as an
  owner item) and whose status is not `gated`, the count read from `measure_class_occurrences`
  (TOOL-dDeclaredLoop-20 S6); where that reader is absent it prints `left-shift — occurrence reader not
  installed`. Observed by AC9.
- **S8** — The backfill. The 7 class records whose prose names a manifest leg by name gain `gate:`
  naming it, a `planted:` diff and an `observed:` line from S3; each class whose prose names a gate the
  manifest does not hold, by script or check number, gains `gate:` only where that check runs inside a
  named leg, and is `partly-gated` until its plant is written. Every class gains `shape:` where it is
  `syntactic`, judged from its `## Cause`; the rest take the default. Observed by AC10.
- **S9** — The prose: the bug-class catalogue (`tools/memory-tree/HYGIENE.template.md:766-775`) and check
  entries 18 and 19 (:400-412) say what S2, S4 and S6 do; `memory/HYGIENE.md` is the render. Observed by
  AC11.

## 3. Non-goals (OUT)

- Counting occurrences: TOOL-dDeclaredLoop-20 S6's `measure_class_occurrences` counts dispositions over
  the review records; this unit reads it and files nothing.
- The replay deciding between the range's selection and every ungated class: TOOL-dFairHearing-15 S5's.
- Writing the gate a left-shift earns: each is its own unit, filed by `review.dispose`.
- Invariant records: their `## Guarded by` arm (`check_invariant`, :400-447) is unchanged.
- Serving classes at writing time: retired by the night pass two (NT-24); this unit touches only the
  checklist path.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-22` — `cause:`, the bug-class front matter and `GOTCHA_FIELDS` S1 adds its keys to
- **consumes-from** external — dDeclaredLoop's `measure_class_occurrences` and `review.left-shift` (TOOL-dDeclaredLoop-20 S6), read by S7 where landed
- **hands-off** external — dFairHearing's `--all-ungated` (TOOL-dFairHearing-15 S6), whose stand-in S5 replaces where it has landed, and §8 F5's ask where it lands later
- **hands-off** `TOOL-dLinkedLibrary-49` — `--observe`, whose exit reading and bound unit 49 settles (id 64)
- **hands-off** `TOOL-dLinkedLibrary-52` — `GOTCHA_KEYS` and the class-to-leg link, which unit 52 settles (ids 17, 25, 33)

## 4. Design

### The derivation

| `gate:` | leg in the manifest | `planted:` tracked | `observed:` at current blob and argv | status | check |
|---|---|---|---|---|---|
| absent | — | — | — | `ungated` | clean |
| present | no | — | — | `ungated` | red: the leg is absent |
| present | yes | no | — | `partly-gated` | announced |
| present | yes | yes | none, or stale | `partly-gated` | announced: observe it |
| present | yes | yes | `unobservable` | `partly-gated` | announced: the leg is red without the plant |
| present | yes | yes | `passed` | `partly-gated` | red: the planted case passes the leg |
| present | yes | yes | `refused` | `gated` | clean |

The observation carries the plant's blob and a hash of the leg's argv as the manifest spells it, so an
edited plant or a moved leg makes it stale, and stale reads `partly-gated` until `--observe` runs again.
What the derivation does not check: that the plant stages the class's mistake rather than any break the
leg refuses, and that `observed:` was written by the verb and not by hand; the first is the record's
reviewer's question, the second is the record diff's.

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

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `gate`, `planted`, `shape`, `observed` | gotcha front-matter keys | none |
| `derive_gate_status` | Python, `gotchas.py` | `py.function`, asked at the pass |
| `--observe` | flag of `gotchas.py` | none |
| `record` | fourth entry of `TIER_NAMES` | none |
| `memory/gotchas/planted/` | directory of planted diffs | none |
| `Bit at`, `Gate` | INDEX columns | none |

### Migration

`DECLARES_RE`'s prose stays in each record as history; nothing reads it after S4. An adopter's
catalogue loses check 18's prose demand and gains nothing it must write: a class with no `gate:` is
`ungated`, which is the honest reading of a record that names no observed gate. The INDEX is
re-rendered in the same commit.

### Rollout

The fields, the derivation and the check first; the cut and the tiers next; the backfill's plants and
observations last, so each class turns `gated` only once it is seen to refuse.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1 to S7, the inline `resolve_prefix_token` block
- `memory/gotchas/*.md`: S8's fields
- `memory/gotchas/planted/`: S8's planted diffs
- `memory/gotchas/INDEX.md`: re-rendered
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S9
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **Derive at every checklist by running the legs.** A review's checklist would run every gated class's
  leg twice; the observation pays that once per plant and leg change.
- **A status column typed into each record.** It is the declaration the clause retires.
- **Anchors read only from `## Where it bit`.** It drops the product paths a record names in its fix,
  which order a review's list today, and the research found the selector's failure was noise, not recall
  (`2026-10-19-build-PLAY-dClosedLoop-1-research-gotchas.md`, "Conclusion").

## 5. Production-readiness checklist

- security — `--observe` runs a leg's argv from the tracked manifest in a scratch clone under the temp
  root, never in the working tree, and applies only a tracked diff; it writes one front-matter line.
- perf / scale — `--check` and the checklist read blobs and the manifest, no leg run; `--observe` costs two
  runs of one leg per class.
- error / empty / loading states — a plant that does not apply records `unobservable` with git's reason;
  an absent manifest key keeps `load_leg_names`' announcement.
- observability — the cut's header line, the `partly-gated` lines, the report's `left-shift owed` lines.
- risks — a plant can stage a break the leg refuses for another reason; §4 states it, and the record's
  diff is where it is read.
- testing — AC1 to AC11 by a pass; the arm of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers bug classes.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --check` runs over a scratch catalogue whose class
  carries `shape: lexical`, it exits 1 naming the value; `gate:`, `planted:`, `shape:` and `observed:`
  in their forms parse.
  Red when: a malformed `shape` passes.
- **AC2** — When a scratch class is marked `gate: no such leg` with a planted diff, `gotchas.py --check`
  exits 1 printing that the class is marked gated and its leg is absent from the manifest.
  Red when: a class naming an absent leg passes, or reads `gated`.
- **AC3** — When a scratch class names a real leg and no `planted:`, `--check` exits 0 printing
  `partly-gated` and the reason.
  Red when: it reads `gated`, or reds.
- **AC4** — When `gotchas.py --observe` runs over a scratch repository whose stub leg refuses the planted
  diff and passes the clean tree, the record gains `observed: refused`, `--check` exits 0, and the status
  reads `gated`; editing one byte of the plant makes it `partly-gated`, stale.
  Red when: an unobserved or stale plant reads `gated`.
- **AC5** — When the stub leg passes the planted diff, `--observe` records `passed` and `--check` exits 1
  printing that the planted case passes the leg.
  Red when: a plant the leg does not refuse is admitted.
- **AC6** — When `gotchas.py --for-paths <path>` runs over a scratch catalogue where one class anchored on
  the path is `gated` and one is `ungated`, the checklist lists the ungated class, omits the gated one, and
  prints `# 1 gated class(es) left off:` naming it.
  Red when: a gated class reaches a checklist, or the cut is silent.
- **AC7** — When a scratch class anchors only on a build record under the scratch tree's memory root,
  another on a tool path, and `--for-paths` selects both, the first is listed after the second at tier
  `record`, and each item's first line ends `· bit at <anchor>`.
  Red when: a record-path anchor ranks at `path` tier, or an item lacks its `bit at`.
- **AC8** — When a scratch class's only anchor selects no tracked path, `--check` exits 1 naming it under
  check 19; at the pass tip `--check` exits 0.
  Red when: a class that can never be selected passes.
  figure: DERIVED at the pass; no such class at `5fede642`.
- **AC9** — When `gotchas.py --report` runs over a scratch tree whose stub occurrence reader returns 2 for a
  `shape: syntactic` class with no gate, it prints `left-shift owed —` naming it; with the class `gated` it
  prints nothing for it; with no reader installed it prints `occurrence reader not installed`.
  Red when: an owed left-shift is not printed, or a gated class is.
- **AC10** — When `gotchas.py --check` runs at the pass tip, it exits 0, and `grep -l '^observed: refused'
  memory/gotchas/*.md` lists the 7 classes whose prose names a manifest leg.
  Red when: one of them is not observed refusing, or any class reads `passed`.
  cost: `--observe --all` runs 7 legs twice each.
  figure: PINNED, 7 at `5fede642`.
- **AC11** — When `grep -n "where it bit\|derive_gate_status\|partly-gated" tools/memory-tree/HYGIENE.template.md
  memory/HYGIENE.md` runs, both files describe the status, the cut and the anchors identically, and
  neither asks a class to name a gate in prose.
  Red when: the catalogue still states the prose rule, or the render differs.

## 7. Gates

`gotchas selftest` · `memory hygiene` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `tier2-review self-test` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/gotchas.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 · its selftest's scratch catalogue and stub leg, the failing cases an absent leg, a passing plant, a stale observation, a gated class on a checklist and a record-path anchor at `path` tier · none

## 8. Open questions

- **F1 — Does the prose declaration stay beside the derived status?** Options: (a) keep check 18's demand
  that a class name a gate or say it has none, beside S2; (b) retire it, the derived status the one answer.
  (a) leaves two answers to one question, the prose saying "gated by" a check that derivation reads
  `ungated` for 57 of the 64 classes that say so; the clause says "derived, never declared".
  Recommendation (b). Rung 1, the clause. grants: PLAY-dClosedLoop-3 check 18's class sentence in the
  hygiene catalogue. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F2 — How is "seen to refuse" observed without running legs at every check?** Options: (a) run each
  gated class's leg at every `--check` and checklist; (b) an `observed:` line the `--observe` verb writes,
  keyed to the plant's blob and the leg's argv, stale when either moves. (a) costs two leg runs per gated
  class on every commit's hygiene run. Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26,
  delegated): (b). widens: none · relaxes: none
- **F3 — What does "anchors marked as where it bit, never what triggers it" change?** Options: (a) labels
  only: the INDEX column, each item's `bit at` and the catalogue prose; (b) (a), and an anchor under the
  memory root ordered last in its own tier, so a build's later reviews no longer meet its own classes at
  `path` tier, the self-anchoring the research measured; (c) anchors read only from `## Where it bit`.
  (c) drops the product paths that order a review's list (research-gotchas "Pick" 2). (b) acts on
  gap-mem-45's mechanism and keeps every class selectable. Recommendation (b). Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (b). widens: none · relaxes: none
- **F4 — How much of the catalogue does the backfill plant?** Options: (a) a plant and an observation for
  each of the 7 classes naming a manifest leg, the rest `gate:` only where a named leg runs their check;
  (b) a plant for every class whose prose claims a gate. (b) asks for 64 staged breaks, 57 of them against
  gates no leg of the manifest runs by name, which the derivation would read `ungated` anyway. (a) gives
  the cut a live population and states the rest as `partly-gated`. Recommendation (a). Rung 3. RESOLVED
  (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F5 — The ask for dFairHearing.** Target build: dFairHearing. Text: "`--all-ungated` READS THE STAND-IN.
  TOOL-dFairHearing-15 S6 prints every class whose record names no leg of `LEG_MANIFEST`; dLinkedLibrary
  derives each class's status (TOOL-dLinkedLibrary-24 S2), so a class naming a leg but never seen to refuse
  a plant is wrongly left off." Accept line: "accept `gotchas.py --all-ungated` prints every class whose
  `derive_gate_status` is not `gated`, seen on a class naming a leg with no observation." The main loop
  files it where dFairHearing lands after this build. RESOLVED (agent, 2026-10-26, delegated): filed as
  stated, rung 3. widens: none · relaxes: none
- **F6 — The ask for dDeclaredLoop.** Target build: dDeclaredLoop. Text: "A GATED OR JUDGEMENT CLASS EARNS
  A LEFT-SHIFT. TOOL-dDeclaredLoop-20 S6's `review_dispose.py classes` counts every `class:<slug>` toward
  a gate under `second-occurrence`, and the night pass two's point 6 left-shifts a syntactic class only;
  dLinkedLibrary's `shape:` field and `derive_gate_status` (TOOL-dLinkedLibrary-24 S1, S2) say which."
  Accept line: "accept `review_dispose.py classes` earns no gate for a class whose status is `gated` and,
  under `second-occurrence`, none for a `shape: judgement` class, seen on one planted record of each."
  The main loop files it. RESOLVED (agent, 2026-10-26, delegated): filed as stated, rung 3. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 24, gap-mem-14 and gap-mem-45, the night pass
  two's point 6 and NT-25, the gotchas research's "Pick", the brief's I5, and scout A's row 24, each source
  re-read at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-49, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seams extended are `load_leg_names` (`tools/memory-tree/gotchas.py@36cd4a98:191`), the reader check 18's
invariant arm already resolves a token against the manifest with (:400-447), generalised here from
invariants to classes; `cmd_for_paths` (:671), the one selection path, where the cut sits; `selectable`
and `derive_anchor_tier` (:340-372), which S6 adds a tier to rather than a second matcher; and
`resolve_prefix_token` (`tools/lib/resolve_prefix_token.py`), carried inline under its parity row.
`python tools/codebase-map/reuse_lookup.py "derive whether a bug class is gated by running its leg on a
planted case"` ranked test helpers (`legs`, `leg`) and `derive_*` name stems; none runs a leg on a staged
break outside its own suite, and scout A's candidate `deviation_join.run_plant_arms`
(`tools/memory-tree/deviation_join.py@ba7b2224:1522`) runs that join's own fixture plants, not a manifest leg, so no
existing seam fits the observation and S3 adds it beside the reader it extends. Scout A's row counted
gate status as "declared in free prose matched by `DECLARES_RE`"; at base 64 classes match its "gated"
half and 88 its "no machine gate" half, 7 naming a leg of the manifest. The recall query returned the
brief's row, v2's clause and the night-pass instruments' carry of it, and TOOL-dFairHearing-15's
stand-in, which F5 answers.

Recall terms used: `python tools/memory-recall/query.py "how is a bug class's gate status derived and when does it leave the review checklist" --terms "gotcha gate status gated ungated planted case leg manifest left-shift second occurrence checklist all-ungated anchors"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@589a95a1b9ee class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@589a95a1b9ee class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-1-prompt-writer.md]
