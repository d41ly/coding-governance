**Serves:** log TOOL-dLinkedLibrary-22
**Caused-by:** TOOL-dLinkedLibrary-22

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-22

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-22 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-1-prompt-writer.md role-sha=05124eca6a8e task-sha=cfbce2aa4c5c -->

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
- unit: TOOL-dLinkedLibrary-45 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-22`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:d0b23246cdb2 class=claimed -->

Frame the spec-writer's rev-7 revision of TOOL-dLinkedLibrary-22 from the revision brief: fold R1 to R5 so the spec builds at HEAD against its preconditions as they stand.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:40cafc43a6a6 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-45 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-22`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md` (rev-6, base `5fede642`)
so it can be built as written at HEAD. Its §2 lists three build-run preconditions as specced and unbuilt at
base; read each at HEAD and restate the scope against what landed. Re-read every other claim the spec makes
about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent). The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
- **R1 — the trailer reader.** `tools/memory-tree/commit_trailers.py#read_commits` is landed, but no function
  named `decided` is: the kit's `Decided:` reader at HEAD is `tools/memory-tree/commit_trailers.py#check_message_decisions`,
  with a `decided <file>` CLI verb in `tools/memory-tree/commit_trailers.py#main`. Restate S5 and AC7 against
  the reader that exists, keeping one parse of the message.
- **R2 — the edge-target parser.** `parse_edge_target` lives in `tools/playbook/edge_grammar.py`, a sibling kit
  that `tools/memory-tree/row_grammar.py` may not import (PLAY-dOrderedCharter-7 §4). State how S6 parses a
  `decides=` target from inside the memory-tree kit, as a fork if no seam decides it.
- **R3 — the allowed-set read.** `policy.py get <key> --allowed` (§8 F4, owner-resolved) is not built at HEAD,
  and no ask row for it is filed in `memory/builds/dGroundRules/BACKLOG.md`. Restate S1's platform check so
  this unit builds at HEAD without it: name what S1 reads now, what the ask's landing changes, and whether the
  platform arm is deferred behind that ask. F4's owner choice stands; this is the build order beside it.
- **R4 — the kit version bump and F6's file.** Files touched names `KIT_MEMORY_TREE_VERSION` in
  `tools/memory-tree/check-memory-hygiene.sh`. A kit-version bump on the branch is not owed: kit versions are
  minted at landing by `tools/govkit/govkit.py#cmd_mint` (TOOL-aMendedFleet-65). Drop it, and drop
  `kit version markers` from §7 unless another touched file still trips it. §8 F6 resolved (a), which widens
  `tools/memory-tree/tree_lib.py#read_policy_value`: add `tools/memory-tree/tree_lib.py` to Files touched,
  or drop it if R3 removes the read.
- **R5 — every other code claim.** Re-read at HEAD each `path:line` the spec cites, among them
  `tools/memory-tree/gotchas.py#build_record`, `tools/memory-tree/gotchas.py#cmd_check`, `KINDS`,
  `tools/memory-tree/row_grammar.py#derive_row_re`, the `HYGIENE.template.md` sections S7 names,
  `tools/runlog/model.py#read_git_range` and the `platforms.supported` row of `tools/policy/catalogue.toml`.
  Re-cite each as `path#symbol` or blob-pinned, and re-derive the class-record and review-citing counts at HEAD.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-7 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
- The spec is at rev-7, with a §9 line naming R1 to R5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md@16dc88238a9f class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Filing the dGroundRules ask: the main loop files it if R3 keeps it.
- Re-opening a resolved fork beyond what R1 to R5 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md@4eb483d033fd class=claimed -->

````
# TOOL-dLinkedLibrary-22 — `decides` on every decision row, `Decided:` trailers read as decision rows, and every bug class naming its cause, language and platform

**Status:** DEFERRED · rev-6 · 2026-11-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 4 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0259@2b91da03 whole
**Carries:** node:record-kind.gotcha

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-build-TOOL-dLinkedLibrary-22-deviation-221.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-22-deviation-221.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 |
| [2026-11-05-build-TOOL-dLinkedLibrary-22-deviation-222.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-22-deviation-222.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-22-deviation-223.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-22-deviation-223.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

The memory plan's `[cycle]` walks the owner's loop hop by hop, and two hops relate to nothing: a decision
row names no node it decides, the `decides` edge on 0 of the decision rows, and a bug class names no
cause, language, platform or the finding it came from (`from:` on 0 of 151 records, PINNED at `5fede642`) (gap-mem-39,
gap-tool-17, P37). This unit gives every decision row a `decides` target, reads every `Decided:` trailer
as a decision row through dDeclaredLoop's one trailer reader, and gives every bug class four fields the
gotchas module parses and checks, registering `gotcha` as a record kind.

## 2. Scope (IN)

Build-run preconditions, each specced and unbuilt at base: TOOL-dDeclaredLoop-23 S3 and S4's
`commit_trailers.decided(commit)` and `read_commits`, in the memory-tree copy
`tools/memory-tree/commit_trailers.py`; PLAY-dOrderedCharter-24 S2 and S3's edge-target form and
`parse_edge_target`, with `decides` widened to any node by PLAY-dOrderedCharter-28 S1; and
`policy.py get <key> --allowed`, §8 F4's ask of dGroundRules. Landed at HEAD: the record-kind registry
`tools/memory-tree/record-kinds.toml`, its columns those TOOL-dTotalRecall-16 S2 and -18 S1 require,
whose `new` verb (`tools/memory-tree/record_kinds.py#add_record_kind`) writes only the forms of
`tools/memory-tree/record_kinds.py#NEW_FORMS`, `fields`, `fence` and `generated`, and requires
`--home`, `--layer`, `--lifecycle` and one of `--reader` or `--readers-none`; and the memory-tree
policy adapter, `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8 S7), not a
`policy_value.py` of TOOL-dTotalRecall-8 S10. That adapter passes `get <key>` and nothing else and
raises `ValueError` unless its answer is exactly one token, so it cannot carry an allowed set (§8 F6).

- **S1** — The bug-class fields, shared interface I5's first half: front-matter keys `cause:`,
  `language:`, `platform:` and `from:` on a `kind: class` record, kept by `build_record`
  (`tools/memory-tree/gotchas.py@82d6698b:271-286`) and checked by `cmd_check` (:519) beside check 18. `cause` is
  one of `CAUSES`, `language` one of `LANGUAGES` (§4 "The vocabularies"); `platform` is `any` or a member
  of the `platforms.supported` row's allowed set, read through the memory-tree adapter
  `tools/memory-tree/tree_lib.py#read_policy_value`, which runs the policy kit's `get` as a
  subprocess, a kit importing no sibling kit (PLAY-dOrderedCharter-7 §4 "The policy reads"); `get`
  prints a key's value and not its allowed set (`tools/policy/policy.py@82f06a99:1332-1360`), so the read is
  `get platforms.supported --allowed`, the mode §8 F4 asks for, and how the one-token adapter carries
  its many-member answer is §8 F6, open; `from` is a comma list of
  `<review record stem>#<finding id>`, each stem a tracked file under `memory/builds/*/reviews/` whose
  text carries the finding id, or `none — <reason>`. A value outside its set, or a `from` that does not
  resolve, is refused naming the record, the key and the value. Observed by AC1 and AC2.
- **S2** — The switch, `GOTCHA_FIELDS` in `.memory-tree.conf`: the keys every class must carry. Blank or
  absent requires none and announces `gotchas: GOTCHA_FIELDS is blank — no class field is required`;
  a value present is checked either way. This repo declares `GOTCHA_FIELDS="cause language platform
  from"`; the example conf ships the key blank with its comment. Observed by AC3.
- **S3** — The backfill: every `kind: class` record under `memory/gotchas/` (148 at base) gains the four
  keys, each judged from the record's own `## Cause` and `## Where it bit` sections; `from` names the
  review record and finding the record cites where it cites one (29 records, PINNED at `5fede642`, name a review record path at
  base), else `none — <why>`. The three `kind: invariant` records are rulings, not classes, and gain none.
  Observed by AC4.
- **S4** — The record kind, shared interface I3: the `gotcha` row, appended by hand to
  `tools/memory-tree/record-kinds.toml` in the registry's column order, since `new` refuses `--form
  header` (§2 preconditions) and the registry's `spec` row of form `header` is hand-written the same
  way; then `python tools/memory-tree/record_kinds.py --write` renders the view. The row: name
  `gotcha`, tag `record.gotcha`, layer `layer.memory`, home `memory/gotchas/*.md`, id-rule `""`,
  schema `{ form = "header" }`, writer `hand`, `readers = []` with `readers-none = "no work-order read
  key hands a class; gotchas.py --for-diff and --for-paths surface them"`, lifecycle `current-state`,
  check `gotchas selftest`, and purpose `{ text = "a bug class or ruling, its cause, language,
  platform and source finding in its front matter", source = "owner" }`, the purpose
  TOOL-dTotalRecall-16 S2 requires and every column TOOL-dTotalRecall-18 S1 requires, as
  TOOL-dTotalRecall-25 S1 spells its row. The form is `header`, a front-matter grammar
  its owner grades (TOOL-dTotalRecall-1 §4 "Data model"), not `fields`, which that unit's S4 grades as
  `**Key:**` lines in every record under `home` and so would red every class record; the call passes
  no `--field`, the four keys being S1's grammar, graded by `gotchas.py --check` and planted by the
  `gotchas selftest` leg the row's `check` names. The registry's `not-records` list declares
  `memory/gotchas/**` "no record"; what becomes of that entry once the kind homes the class records
  is §8 F5, open. Observed by AC5.
- **S5** — The decision rows, `derive_decision_rows(root, conf, rev="HEAD")` in
  `tools/memory-tree/row_grammar.py`, with the CLI `python row_grammar.py --decisions [--json]`. It
  returns one row per decision row of `memory/DECISIONS.md` and its rotated archives, read by
  `derive_row_re` (:204), with `id`, `text` (the bytes after the id), `source = "log"` and `decides`;
  and one row per `Decided:` trailer value on `rev`'s history, read only through `read_commits(repo,
  [rev], keys=("Decided",))` and `decided(commit)`, with `key = "<sha12>:<k>"`, `text` the value,
  `source = "trailer"` and `decides = [<sha12>]`. It prints `decisions — <n> log row(s), <m> trailer
  row(s), <u> with no decides target` and exits 1 when `u` is not `0`. Observed by AC6 and AC7.
- **S6** — `decides` on a log row, shared interface I6, as §8 F1 settles it: the row's own
  `decides=<target>[,<target>]` segments, each target parsed by `parse_edge_target`, and always the
  commit that first added the row's text, derived from one `git log --reverse -p` over the decision log
  and its archives and matched on the row's text so a re-keyed row keeps its first commit. A row may
  carry a `decides=` segment from this unit on, inside the entry budget; no landed row is edited.
  Observed by AC6 and AC8.
- **S7** — The prose. The bug-class catalogue in `tools/memory-tree/HYGIENE.template.md` (:766-775)
  names the four keys, their sets and `GOTCHA_FIELDS`; its record-bindings section (:616) names a
  decision row's `decides=` segment and its derived commit target. `memory/HYGIENE.md` is the render.
  Observed by AC9.

## 3. Non-goals (OUT)

- Re-pointing `tools/runlog/model.py`'s `read_git_range` (:592) to the trailer reader:
  TOOL-dDeclaredLoop-23 S5 does it. This unit adds a reader of decision rows through the same function
  and parses no trailer itself.
- A feature target derived for each row from the files its commit touched: the commit is the target
  the memory plan names (`[cycle]`, "decision → feature, commit"), and the feature join through the
  map's dossiers is TOOL-dLinkedLibrary-17's edge extraction.
- The `gate:` and `planted:` keys and the gate status: TOOL-dLinkedLibrary-24's.
- Routing the log's rows by kind, the major-decision log and reuse entries: TOOL-dLinkedLibrary-1's.
- Writing any `decides=` segment onto a landed row.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-24` — `cause:`, the bug-class front matter and `GOTCHA_FIELDS` it adds `gate:` and `planted:` to
- **hands-off** `TOOL-dLinkedLibrary-1` — `decides`, the decision rows with their targets that its routing of the log by kind reads
- **hands-off** `TOOL-dLinkedLibrary-5` — `decides`, the rows and targets its holds-now view renders
- **hands-off** `TOOL-dLinkedLibrary-17` — `decides`, `derive_decision_rows`, the decision rows its adapter emits as typed edges
- **consumes-from** external — dDeclaredLoop's `read_commits` and `decided` (TOOL-dDeclaredLoop-23 S3, S4); dOrderedCharter's edge-target form and `parse_edge_target` (PLAY-dOrderedCharter-24 S2, S3; -28 S1); dTotalRecall's `record_kinds.py new` (TOOL-dTotalRecall-1 S9, -16 S2, -18 S1), the row landed by hand as `new` refuses the `header` form, and the memory-tree policy adapter `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8 S7); dGroundRules' `policy.py get`, with the allowed-set mode §8 F4 asks for
- **hands-off** `TOOL-dLinkedLibrary-52` — `derive_decision_rows`, whose edited rows, segment lead and trailer producer unit 52 settles; this unit's ledger answers AC6 AMENDED (ids 6, 19, 32)

## 4. Design

### The vocabularies

`CAUSES` takes the causes the compatibility research tabled over the bug classes
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-compatibility.md:84-96`)
and adds the three that hold the rest of the catalogue:

| key | values |
|---|---|
| `cause` | `line-endings`, `quoting`, `shell`, `process-cost`, `interpreter-discovery`, `paths`, `encoding`, `concurrency`, `logic`, `method` |
| `language` | `python`, `bash`, `javascript`, `powershell`, `awk`, `any`, `none` |
| `platform` | `any`, or a member of `platforms.supported`'s allowed set (`windows-gitbash`, `linux`, `macos`, `pwsh-launch` at `tools/policy/catalogue.toml@0b5d861a:1615-1619`) |
| `from` | `<review stem>#<finding id>[, …]`, or `none — <reason>` |

`concurrency` holds the race classes, `logic` a computation that answers wrong, and `method` a rule or
record that failed rather than code; `none` as a language marks a `method` class. `CAUSES` and
`LANGUAGES` are tuples in `gotchas.py` beside `KINDS` (:75); the platform set is read, never typed.

### A record after the backfill

```yaml
---
name: a-folded-field-leaves-its-row-shape-docs-behind
description: a review fold adds a key to a declared row shape in the code and its gate, …
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-09-20-review-TOOL-aWindowedPass-1-closing-diff-round2#M10
---
```

The stem is checked against `git ls-files 'memory/builds/*/reviews/*.md'` and the finding id against
that file's text, so a `from` naming a review that was never written, or a finding it does not hold, is
refused.

### The decision rows

```
$ python row_grammar.py --decisions
TOOL-aUnmannedHelm-5 · log · decides=3f9c2a71e0b4
3f9c2a71e0b4:1 · trailer · decides=3f9c2a71e0b4
…
decisions — 292 log row(s), 1829 trailer row(s), 0 with no decides target
```

The log rows' commits come from one `git log --reverse --format=%H -p -- memory/DECISIONS.md
'memory/archive/DECISIONS.*'` pass: the first commit whose added lines carry a row's text is its target.
A shallow clone that cannot reach a row's first commit leaves that row with no target, which the
summary counts and the exit reds. Figures in the sample are illustrative; the CLI derives them.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `cause`, `language`, `platform`, `from` | gotcha front-matter keys | none |
| `CAUSES`, `LANGUAGES` | Python constants in `gotchas.py` | none |
| `GOTCHA_FIELDS` | `.memory-tree.conf` key | none |
| `derive_decision_rows` | Python, `row_grammar.py` | `py.function`, asked at the pass |
| `--decisions` | flag of `row_grammar.py` | none |
| the `gotcha` row | `record-kinds.toml` row, node `record-kind.gotcha` | none |

### Migration

S3 backfills this repo. An adopter's records are untouched: `GOTCHA_FIELDS` ships blank, so a
catalogue with no fields stays green and is announced, and the four keys are checked only where a record
writes them. An adopter turns them on by declaring the key, after its own backfill.

### Rollout

The fields and their check, then the backfill and the switch in one commit, so the tree is green at
each; the decision-row reader after its preconditions land.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1, S2
- `memory/gotchas/*.md` (148 class records): S3
- `memory/gotchas/INDEX.md`: re-rendered
- `.memory-tree.conf`, `tools/memory-tree/.memory-tree.conf.example`: `GOTCHA_FIELDS`
- `tools/memory-tree/record-kinds.toml`: S4's row
- `tools/memory-tree/row_grammar.py`: S5, S6
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S7
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **A free-text `cause:`.** The record's `## Cause` section already holds the prose; a second free
  text is one fact twice, and the portability lens the research asked for needs a closed set to select
  by.
- **A required `from:` with no escape.** 119 of the 148 classes cite no review record, many filed from
  an incident; a forced value would be invented.

## 5. Production-readiness checklist

- security — no new write path; the reader runs git read-only and parses trailers through the one
  reader.
- perf / scale — one `git log -p` over the decision log's 200-odd commits and one `read_commits` call
  over HEAD's history per `--decisions` run; `gotchas.py --check` adds one `ls-files` and a read per cited
  review.
- error / empty / loading states — every refusal names the record, the key and the value; a blank
  `GOTCHA_FIELDS` is announced; a row with no reachable commit is counted, never skipped silently.
- observability — the `--decisions` summary line; `gotchas.py --report` gains a count per cause.
- risks — the backfill is 148 judged values; a wrong `cause` misdirects a lens but reds nothing, and
  each value is reviewable in one diff.
- testing — AC1 to AC9 by a pass; the arms of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers bug classes or the decision log.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --check` runs over a scratch catalogue holding one
  class with `cause: weather`, one with `platform: amiga` and one with `language: cobol`, it exits 1
  naming each record, key and value; with the three values legal it exits 0.
  Red when: a value outside its set passes.
- **AC2** — When the scratch catalogue holds a class with `from:` naming a review stem no tracked file
  carries, and one naming a real review with a finding id that file does not hold, the check exits 1
  naming both; `from: none — filed from an incident` passes.
  Red when: an unresolving `from` passes, or the `none` form is refused.
- **AC3** — When `GOTCHA_FIELDS` is blank in the scratch tree's conf, a class with no field passes and
  the run prints `GOTCHA_FIELDS is blank`; set to `cause language platform from`, the same class is
  refused naming the four missing keys.
  fixture: the scratch tree's own `.memory-tree.conf`, `GOTCHA_FIELDS` its only armed key.
  Red when: a blank key requires a field, or a declared key does not.
- **AC4** — When `python tools/memory-tree/gotchas.py --check` runs at the pass tip, it exits 0, and
  `grep -L '^cause:' memory/gotchas/*.md` lists only `INDEX.md` and the invariant records.
  Red when: a class record lacks a field, or a value it carries is refused.
  figure: DERIVED at the pass; 148 class records at `5fede642`.
- **AC5** — When `python record_kinds.py --check` runs at the pass tip, it exits 0 with the `gotcha` row
  present, tag `record.gotcha`, form `header`, no `fields`, and S4's purpose and columns, and
  `node:record-kind.gotcha` resolves.
  Red when: the row is missing, names another tag, is registered in the `fields` form, or lacks a
  column TOOL-dTotalRecall-16 or -18 requires.
- **AC6** — When `python tools/memory-tree/row_grammar.py --decisions` runs at the pass tip, it exits 0
  and its summary prints `0 with no decides target`; every log row's target is a commit that
  `git cat-file -e` finds.
  Red when: a decision row has no `decides` target, or a target names no commit.
- **AC7** — When `--decisions --json` runs over a scratch repository whose one commit carries the two
  trailers `Decided: a — why` and `Decided: b — why`, it returns two `trailer` rows keyed `<sha12>:1` and
  `<sha12>:2`, each deciding that commit; with the trailer reader stubbed to return nothing, it returns
  none, so no second parse of the message exists.
  Red when: a trailer is missed, or rows appear with the one reader stubbed out.
- **AC8** — When a scratch decision log gains a row ending `· decides=feature.roles` and another whose
  segment is `decides=not a target`, `--decisions` lists `feature.roles` and the row's commit for the
  first, and exits 1 naming the second's malformed target.
  Red when: a written target is dropped, or a malformed one is admitted.
- **AC9** — When `grep -n "GOTCHA_FIELDS\|decides=" tools/memory-tree/HYGIENE.template.md
  memory/HYGIENE.md` runs, each file names the switch in the bug-class catalogue and the segment in the
  record-bindings section, and the two match.
  Red when: either is undocumented or the render differs from the template.

## 7. Gates

`gotchas selftest` · `row-grammar selftest` · `memory hygiene` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `policy fixtures` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/gotchas.py · covers AC1 AC2 AC3 · its selftest's scratch catalogue with an out-of-set value, an unresolving `from` and a blank `GOTCHA_FIELDS`, the failing case each passing · none

New arm: tools/memory-tree/row_grammar.py · covers AC7 AC8 · its selftest's scratch repository with two `Decided:` trailers and a malformed `decides=` segment, the failing case a trailer missed or the segment admitted · none

## 8. Open questions

- **F1 — How do the landed decision rows gain `decides` without a landed row being rewritten
  (`memory/DECISIONS.md:5-6`)?** Options: (a) derived: each row decides the commit that first added its
  text, read from history, and a row may also write `decides=<target>` segments; (b) one supersession row
  per landed row, carrying the edge; (c) a sidecar file mapping each id to typed targets; (d) edit the
  landed rows. (d) breaks the log's append-only rule and check 27's added-set reading. (b) doubles the log
  and trips check 28's content key on every restated text. (c) types one fact beside the thing it
  describes, the `[derive]` rule's case, and its targets would be judged, not read. (a) gives every row a
  target from facts already on disk and keeps the written form for new rows; the memory plan names the
  commit among the targets (`[cycle]`). Recommendation (a). Rung 3. RESOLVED (agent, 2026-10-26,
  delegated): (a). widens: none · relaxes: none
- **F2 — Which records must carry the fields, here and at an adopter?** Options: (a) required on every
  class everywhere; (b) required where `GOTCHA_FIELDS` declares them, blank shipped, this repo declaring
  all four. (a) reds every adopter's catalogue on its next update, a data change with no default or
  upgrade step (`[core]`). Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b).
  widens: none · relaxes: none
- **F3 — Does `from:` admit an absent origin?** Options: (a) a review stem and finding always; (b) the
  same, or `none — <reason>`. At base 29 of 148 classes name a review record; the rest were filed from an
  incident, a measurement or a round whose record does not name the finding. (a) forces invented
  values (veto 1, AC4's honest backfill). Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26,
  delegated): (b). widens: none · relaxes: none
- **F4 — How does `gotchas.py` read `platforms.supported`'s allowed set across the kit boundary?**
  A kit imports no sibling kit (PLAY-dOrderedCharter-7 §4), so `resolve` in process is out, and
  `policy.py get` prints the key's value, `windows-gitbash` and `linux` here by default, not the
  row's allowed set (`tools/policy/policy.py@82f06a99:1332-1360`; `tools/policy/catalogue.toml@0b5d861a:1616`).
  Options: (a) an ask to dGroundRules for a `get <key> --allowed` mode printing the row's allowed
  members one per line, read through the memory-tree adapter; (b) the key's value through the
  adapter, which narrows S1 to the platforms the repository supports and refuses a class that bit
  under another, against the portability lens S1 serves; (c) `tomllib` over the policy kit's
  `catalogue.toml`, found by the inline `resolve_kit_dir`, a second reader of the catalogue beside
  `load_catalogue`, against `[core]`. Recommendation: (a). RESOLVED (owner, 2026-11-05): (a) ask
  dGroundRules for `get <key> --allowed`. The ask the build run files in dGroundRules' `BACKLOG.md`: "`policy.py get` prints a key's allowed set" · accept `get
  platforms.supported --allowed` prints `windows-gitbash`, `linux`, `macos` and `pwsh-launch`, one per
  line, exit 0, and a key with no closed set exits 2 naming it.
- **F5 — What becomes of the `not-records` entry `memory/gotchas/**`?** The registry declares the
  catalogue "a bug class the gotchas checklist reads, written by hand, no record", and S4's row homes
  `memory/gotchas/*.md` as records of kind `gotcha` (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 29).
  `tools/memory-tree/record_kinds.py#check_homeless_records` reads a home first, so the overlap reds
  nothing, but the entry's `why` turns false. Options: (a) delete the entry in S4's commit, as the
  record's row proposes, `INDEX.md` then homed by the `gotcha` row though it is the rendered index and
  no class; (b) narrow it to `memory/gotchas/INDEX.md` with a `why` naming the rendered index, so both
  declarations stay true; (c) leave it, its `why` false. Recommendation: (b), each file's kind stated
  once and truly; Files touched already names the registry. RESOLVED (agent, 2026-12-04, delegated): (b). options: (b) > (a) > (c) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — How does the memory-tree adapter carry an allowed set?** F4, resolved by the owner, reads
  `get platforms.supported --allowed` "through the memory-tree adapter". That adapter is
  `tools/memory-tree/tree_lib.py#read_policy_value(key, root)`: it passes `get <key>` and nothing
  else and raises `ValueError` unless its stdout is one token, so a many-member answer cannot pass
  (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 30). F4's choice of the ask
  stands; this fork is the reader beside it. Options: (a) widen the adapter, a keyword
  `allowed=False` that passes `--allowed` and returns the lines, one reader for the kit as
  TOOL-aNimbleMend-8 S7 names it; (b) a second function beside it in `tree_lib.py` for the allowed
  set; (c) `gotchas.py` runs `policy.py get --allowed` itself, a second policy read in the kit.
  Recommendation: (a): the kit keeps one policy read. Under (a) or (b), Files touched gains
  `tools/memory-tree/tree_lib.py` and the leg line the legs its guard trips. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 22, gap-mem-39 and gap-tool-17, the
  brief's I3, I5 and I6, the memory plan's `[cycle]`, the compatibility research's cause table, and
  scout A's row 22, each source re-read at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · §2 preconditions, S1, S4 · §3 Edges · §6 AC5 · §8 F4 added, open · §10 · re-grounded on the parents at `1a61f21a2` per the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md`, rows 64, 65 and 66: the `gotcha` call spells its purpose and every column; the row is the `header` form `gotchas selftest` grades, with no `--field`; the platform set is read through the memory-tree policy adapter by the mode F4 asks for.
- rev-4 · 2026-11-05 · §2 preconditions, S1 · §8 F4 · the owner resolved F4 to (a), by `2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks`: S1 reads the allowed set by `policy.py get platforms.supported --allowed`, the ask the build run files in dGroundRules' `BACKLOG.md`, now a build-run precondition.
- rev-5 · 2026-11-05 · §2 S4 · the cite of TOOL-dTotalRecall-1's verb taking no flag for the other columns names its section, `TOOL-dTotalRecall-1 S9`, not `:101-102`, which that spec's rev-5 moved onto its S8; cross-check row 24, no design change, by the brief prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md
- rev-6 · 2026-12-03 · §2 preconditions, S1, S4 · §3 Edges · §7 · §8 F5 and F6 added, open · §10 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the `gotcha` row is landed by hand in the registry's column order and rendered by `--write`, since `new` refuses `--form header`, and the `not-records` entry for `memory/gotchas/**` is the open fork F5; the policy adapter is re-cited as `tools/memory-tree/tree_lib.py#read_policy_value`, and how its one-token answer carries an allowed set is the open fork F6, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 29, 30.

## 10. Reuse audit

The seams extended are `gotchas.parse_front_matter` and `build_record`
(`tools/memory-tree/gotchas.py@82d6698b:233-286`), which already admit any column-0 key, and `cmd_check`'s check-18
arm (:519-595); the row grammar's `derive_row_re` and `row_docs` (`tools/memory-tree/row_grammar.py@06de7516:204`,
:290), the one row reader of the log and its archives; dDeclaredLoop's `decided(commit)` (TOOL-dDeclaredLoop-23
S3), so no third trailer parse is written; and the memory-tree policy adapter
`tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8 S7) for the platform set, the policy kit
reached by subprocess (§8 F4). `python tools/codebase-map/reuse_lookup.py "read every decision row and the commit that
added it, and the Decided trailers as decision rows"` ranked test helpers (`rows`, `row`) and name stems
(`read`, `read_text`, `build_commit`); none reads decision rows with their origin, so no existing seam fits
the derived target and S5 adds it beside the row grammar. `deviation_join.read_decision_rows`
(`tools/memory-tree/deviation_join.py@ba7b2224:692`) reads the log's rows at a ref as `{id: line}` for approvals;
S5's reader is a different answer (every row, its source and its targets) and does not replace it.
Scout A's row assigned the runlog re-point to this unit; TOOL-dDeclaredLoop-23 S5 already specs it, so
§3 cites it. The recall query returned scout A's row 22, the brief's I5, and scout B's note that
PLAY-dOrderedCharter-28 S5's adapter table reads commit `Decided:` trailers as `decides`, which S5's
trailer rows agree with.

Recall terms used: `python tools/memory-recall/query.py "how does a bug class name its cause language platform and the review finding it came from" --terms "gotcha front matter cause language platform from: decides Decided: trailer decision row commit_trailers"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@00963520bc5d class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@00963520bc5d class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-45 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-1-prompt-writer.md]
