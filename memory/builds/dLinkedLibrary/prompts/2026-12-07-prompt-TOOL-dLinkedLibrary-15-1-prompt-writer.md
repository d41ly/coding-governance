**Serves:** log TOOL-dLinkedLibrary-15
**Caused-by:** TOOL-dLinkedLibrary-15

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-15

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-15 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-1-prompt-writer.md role-sha=05124eca6a8e task-sha=2e5a77d8f689 -->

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
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-15`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:21a5771dbd5e class=claimed -->

Re-align unit 15's spec to the run branch's head per its alignment brief, items R1 to R7, so its build pass can build it as written. Unit 14, which it reads, is now at rev-5: its reader is tools/playbook/gov_code.py and its primitive is scan_words.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:3dfe7a428177 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-15`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-15.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at the run branch's head. Since its rev-3, `TOOL-dLinkedLibrary-4`,
`TOOL-dLinkedLibrary-11` and `TOOL-dLinkedLibrary-17` closed, `TOOL-dLinkedLibrary-21` (rev-5, building now) added
`#<n>` overload keys to `code_row`, and `TOOL-dLinkedLibrary-14` (being aligned beside this) owns the `gov_code.py`
this unit's S8 extends. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
- **R1 — the record and its keys.** Re-read `tools/playbook/code_record.py#CodeRecord` and the hash cell of
  `code_row`; `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-5) S3 makes a ctags
  overload a key of its own, `<path>::<name>#<n>`. Restate every claim that keys a purpose by a definition key to hold
  for such a key, citing unit 21's S3 rather than restating it.
- **R2 — `gov_code.py` and the cross-kit read.** `tools/memory-tree/gov_code.py` does not exist until
  `TOOL-dLinkedLibrary-14` builds; S8's extension is stated against unit 14's spec (cite its section by name), and
  F4's pick is checked against how unit 14 reads the record. Re-read `tools/memory-tree/tree_lib.py#read_policy_value`,
  `tools/memory-tree/annotations.py#parse_note_line` (or wherever `parse_note_line` now lives, found by grep) and
  `tools/memory-tree/record_kinds.py`, and restate each precondition to what exists, cited by full path and symbol.
- **R3 — positional cites.** Every bare `path:line` in the spec (the night-pass record included, and any fixture or
  expected-output string) is re-spelled as a path with a symbol or a section, or
  blob-pinned; an expected output that must print a line spells it through a formatter. Spell a section sign before
  a digit by name.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop each Files touched note that exists only to move one, and a path left with no other change.
- **R5 — the help page and usage rows.** `help/code.md` is `TOOL-dLinkedLibrary-14`'s new page, which this unit extends: a command it shows in a fence or code span needs a
  `[[usage]]` verb row in `tools/govkit/usage.toml` and one anchor with the fingerprint
  `py -3.15 tools/govkit/docs_leg.py --fingerprints` prints; anchor no `policy:` key or `script:` verb another page
  under `help/` already anchors (`tools/govkit/docs_leg.py#read_docs_state` refuses TWICE). Name `tools/govkit/usage.toml`
  in Files touched if a row is owed.
- **R6 — registries and policy.** Re-read the `[[ledger]]` and `[[generated]]` tables of `tools/memory-tree/kit.toml`
  as unit 11 left them, `.memory-tree.conf`'s `PROJECT_REGISTRY_EXTRA`, and the `memory.code-enrich` row of
  `tools/policy/catalogue.toml`; `.governance/policy.json` is a generated render, so say how the pass regenerates it
  rather than declaring its generator beside it. Check every Files touched
  path against the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's re-stamp,
  named in Files touched with nothing else.
- **R7 — generated outputs.** `memory/map/generated/symbols.json` is admitted to a pass undeclared: keep it out of
  Files touched, saying the pass runs its generator and stages what it rewrites. Declare no generated index together
  with its generator (`tools/unattended/unattended.sh#verb_dispatch`, check 49).
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Re-derive the section 7 leg line
  from the paths left. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-4 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
- Unit 15 is at rev-4 with every item folded; its section 9 rev-4 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-15` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md@67d539c805b7 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 15.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-15.md@5e05d9ef14ef class=claimed -->

````
# TOOL-dLinkedLibrary-15 — code purposes: derived first from docstrings and headers, an agent's pass for the rest as `memory.code-enrich` says, keyed to body hashes and joined both ways with a pending population

**Status:** DEFERRED · rev-3 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 18 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0252@5aa0f94b whole
**Carries:** node:policy-key.memory.code-enrich

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-15-deviation-151.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-15-deviation-151.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-15-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-alignment-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Enrichment keyed by file or feature rots: 25 of 31 dossiers are stale at HEAD, and 60% of code files
change in a week against 3.4% of definition bodies (gap-mem-29, research-code-orientation.md:92).
This unit gives each definition of the `code` record a purpose: derived first from its docstring or
header comment, which 69.1% of Python definitions and 49.6% of shell functions carry, then from an
agent's pass as `memory.code-enrich` says, each written purpose keyed to its definition's body hash
and stale when that hash moves, and every definition with no purpose held in a pending population
checked both ways against the record (night pass point 3, item 3; the owner's NP-11).

## 2. Scope (IN)

The record, its definition key `<path>::<qualified name>` and its body hash `code_row.hash` are
TOOL-dTotalRecall-8's S2 and S7 (shared interface I18), cited and never re-spelled; a row with no hash
is never fresh. The ledger factory, its `[[ledger]]` registration, `write_rows` and its both-ways
compare are TOOL-dWitnessedBar-13's S1, S2, S4 and S10. The memory-tree policy adapter is
`tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8 S7), not a `policy_value.py` of
TOOL-dTotalRecall-8 S10: it runs `policy.py get <key>` as a process over dGroundRules' `resolve`
(`tools/policy/policy.py#resolve`), returns one token, and raises `LookupError` where no policy kit
resolves and `ValueError` where the reader refuses. The record landed in the playbook kit, as
`tools/playbook/code_record.py`, and `tools/memory-tree/kit.toml` declares `requires = []`, so a
memory-tree module imports it only under that descriptor's `requires_if` row for `playbook-render`,
found at call time by the inline `resolve_kit_dir` block as
`tools/memory-tree/record_find.py#load_tag_index` reaches `tag_index.py`: how `code_enrich.py` reads
`code_row` is §8 F4, open. The
record, the adapter and `resolve` are landed at HEAD; the rest were DEFERRED at base `5fede642` and
are a build-run precondition.

- **S1** — The module, `tools/memory-tree/code_enrich.py`. `derive_source_purpose(lang, text, line,
  end_line)` reads one definition's own text: for Python, the first sentence of its docstring through
  `ast.get_docstring`; for every other language, the contiguous `#` or `//` comment block ending on
  the line above `line`, first sentence. The text rules are TOOL-dTotalRecall-16 §4 "Derivation
  order"'s: one line, at most 120 bytes cut at a word boundary, and a text that only repeats the
  definition's name is no purpose; they are applied through `derive_purpose`'s normaliser in
  `record_kinds.py`, imported within the kit, and factored out of it at this second instance if it is
  inline. Derived purposes are cached per blob in an index table `code_purpose(blob, key, hash,
  purpose, source)`, written through PLAY-dOrderedCharter-19 S4's `build_index`, so a blob is read
  once. Observed by AC1.
- **S2** — The key, `memory.code-enrich`, read once per run by `read_policy_value("memory.code-enrich",
  root)`, choosing the second source after the derived one, per §4 "The values": `symbol-hash-slots`,
  the default, a written slot; `in-code-notes`, a `gov:note` line on the definition, read through
  TOOL-dLinkedLibrary-4's `parse_note_line`; `derived-only`, none. The catalogue row
  (`tools/policy/catalogue.toml@c2eb8bb2:1416`, owner dLinkedLibrary, default `symbol-hash-slots`) gains its
  `summary` and `usage`, and its name leaves `tools/policy/unsummarised-keys.txt` (line 125 at base)
  through `policy.py lists --write`; the mirror `.governance/policy.json` is regenerated by
  `policy.py mirror --write`. Observed by AC4 and AC7.
- **S3** — The slots, `memory/project/code-purposes.tsv`, one row `<key>\t<hash>\t<purpose>` per
  written purpose, sorted by key. A slot is fresh while its key is in the record and its hash equals
  the definition's body hash; stale when the key is there and the hash differs; an orphan when the key
  is gone. Observed by AC2 and AC3.
- **S4** — The write boundary, `python code_enrich.py write <file>`, the one writer of the slots:
  each input row `<key>\t<hash>\t<purpose>` is refused, exit 2 naming the row and the reason, when its
  key is not in the record at HEAD, its hash is not that definition's hash, its purpose breaks S1's
  text rules or carries a control character or a backtick, or the key already holds a fresh slot.
  Accepted rows replace any stale slot for the key. Under `in-code-notes` and `derived-only` the verb
  refuses, naming the value. Observed by AC5.
- **S5** — The agent's pass. `python code_enrich.py pending [--kit <kit>] [--limit <n>] --brief`
  prints a self-contained task: up to `<n>` pending definitions (default 40), each with its key, its
  hash, its `path:line-end_line` range and the text rules, and the answer format S4 reads. Any agent
  run with that task, a session's own `Agent` call or a later cadence item, reads each range and
  returns the rows; the caller writes its return to a file under its scratch and runs S4. Under a
  value other than `symbol-hash-slots`, `pending --brief` refuses, naming the value, so no agent is
  asked to write a purpose that will not be read. Observed by AC6.
- **S6** — The pending population, `code-purpose-pending`: a `[[ledger]]` table in
  `tools/memory-tree/kit.toml`, `key = "key"`, `fields = ["definition", "reason"]`, `drain = "none"`,
  `direction = "declared-set"`, `seed = ["python", "{prefix}/memory-tree/code_enrich.py",
  "--measure"]`, `home = "memory/project/code-purpose-pending.txt"`. `--measure` prints one row per
  definition with no purpose, `reason` being `none` or `stale`. The two files join the conf's
  `PROJECT_REGISTRY_EXTRA` so hygiene check 3 admits them. Observed by AC3.
- **S7** — The both-ways check, `python code_enrich.py --check`: red, exit 1, on an orphan slot, and
  on any finding of the factory's both-ways compare of the population against `--measure`, so a
  purposeless definition missing from the population and a population row whose definition now has
  a purpose are each red. `--write` re-renders the population through `write_rows` and writes the slot
  file without its orphan rows; it is a `[[generated]]` row of `tools/memory-tree/kit.toml` (`write` `--write`, `check`
  `--check`), so a landing regenerates both. A stale slot is always kept: it stays, marked stale,
  until S4 replaces it. Observed by AC3.
- **S8** — `gov_code.py show` (TOOL-dLinkedLibrary-14 S2) ends each line with the definition's
  purpose, `· <purpose>` when fresh or derived, `· <purpose> (stale)` for a stale slot, and `·
  purpose pending` otherwise. Observed by AC2.
- **S9** — The fixture, `python code_enrich.py --fixture --plant <case>`: a scratch repository with a
  committed `.governance/policy.toml`, holding `a.py` (`f` with a docstring, `g` without), `s.sh` (a
  function under a header comment and one without), and its record derived by `code_record.py`. The
  plants are §6's. Observed by AC1 to AC6.
- **S10** — The page `help/code.md` (TOOL-dLinkedLibrary-14 S10) gains a section on purposes: where
  each comes from under each value, what stale means, and how to run the agent's pass. Observed by
  AC8.

## 3. Non-goals (OUT)

- Purposes of record kinds, namespaces and chain builds: TOOL-dTotalRecall-16's `purpose` column.
- Writing `gov:note` lines into code under `in-code-notes`: a note is written by the unit that touches
  that code, inside its write set, and never by an enrichment pass.
- Scheduling the agent's pass: a cadence item is dTendedCadence's; this unit gives the pass its task
  and its write door.
- Purposes for definitions with no hash: a ctags row without an `end` (TOOL-dLinkedLibrary-21 S3) is
  never fresh, so it stays pending under every value.
- Rendering purposes into a work order's `code` slot: dBoundRoles'.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-14` — `gov_code.py`, whose `show` line S8 extends with the purpose
- **consumes-from** `TOOL-dLinkedLibrary-4` — `parse_note_line`, the one parser of a `gov:note` line, read under `in-code-notes`
- **consumes-from** external — TOOL-dTotalRecall-8 S2 and S7 (the record and `code_row`'s hash cell, landed in `tools/playbook/code_record.py`), TOOL-aNimbleMend-8 S7 (`tools/memory-tree/tree_lib.py#read_policy_value`), TOOL-dTotalRecall-16 §4 (`derive_purpose`'s text rules), TOOL-dWitnessedBar-13 S1, S2, S4 and S10 (the ledger factory) and PLAY-dOrderedCharter-19 S4 (`build_index`), DEFERRED at base and built before this unit's pass
- **hands-off** `TOOL-dLinkedLibrary-46` — `code record selftest`, the leg that runs `code_enrich.py --selftest`; this unit's ledger names it for the arm line (id 49)
- **hands-off** `TOOL-dLinkedLibrary-52` — `derive_source_purpose`, whose header unit 52 reads through `extract_comment_spans` (id 39)
- **hands-off** `TOOL-dLinkedLibrary-53` — `code-purpose-pending.txt` and the purposes file, whose merge lines unit 53 writes (id 76)

## 4. Design

### Evidence

- No docstring reader exists in product code: `ast.get_docstring` appears only in
  `tools/run-gates/run-gates.evidence.test.sh@5e9e2915:1902`, and `_python_defs` (`tools/lexicon/lexicon.py@302718fb:425`)
  keeps `(name, lineno)` only (scout C, verified at base).
- The catalogue row `memory.code-enrich` is at `tools/policy/catalogue.toml@c2eb8bb2:1416-1419` with allowed
  `symbol-hash-slots`, `in-code-notes`, `derived-only`, and the name is on
  `tools/policy/unsummarised-keys.txt:125` (verified at base).
- Dossier staleness is read by path today
  (`tools/codebase-map/map_lib.py#measure_dossier_staleness`), the granularity the research measured
  losing.

### The values

| `memory.code-enrich` | First source | Second source | Agent's pass | Pending |
|---|---|---|---|---|
| `symbol-hash-slots` (default) | docstring or header | a fresh slot in `code-purposes.tsv` | runs | neither |
| `in-code-notes` | docstring or header | a `gov:note` inside the definition's range or on the line above it, the innermost definition winning | refuses | neither |
| `derived-only` | docstring or header | none | refuses | no derived purpose |

The values are NP-11's three options (night-pass.md:531); the owner's answer, "Slots by body hash
(Recommended)", is the default (night-pass.md:659).

### The rows

```
memory/project/code-purposes.tsv
tools/memory-tree/gov_map.py::fit_map	3f9c2a71e0b4…	fold bounded namespaces until the map fits its budget

memory/project/code-purpose-pending.txt   (the ledger's header line, then one row per definition)
tools/memory-tree/code_enrich.py::read_slots · none
tools/memory-tree/gov_map.py::render_line · stale
```

### Inventory

Minted: `tools/memory-tree/code_enrich.py` with `derive_source_purpose`, `read_slots`, `write_slots`,
`measure_pending` and the verbs `write`, `pending`, `--measure`, `--check`, `--write`, `--fixture`;
the index table `code_purpose`; the population `code-purpose-pending`; the files
`memory/project/code-purposes.tsv` and `memory/project/code-purpose-pending.txt`. Naming cells: each
function asked of the lexicon's `--suggest` under `--as py.function` at the pass.

### Migration

The first `--write` seeds the population with every purposeless definition at the pass tip; the
slot file starts empty. Nothing existing changes shape.

### Rollout

Live at landing under the default. The agent's pass is run on demand; until it runs, every
definition without a docstring or header is pending and `show` says so.

### Files touched (estimate)

- `tools/memory-tree/code_enrich.py` (new)
- `tools/memory-tree/record_kinds.py`: the normaliser factored out, if inline
- `tools/memory-tree/gov_code.py`: S8
- `tools/memory-tree/kit.toml`: the `[[ledger]]` and `[[generated]]` rows
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION` moved
- `memory/project/code-purposes.tsv` (new)
- `memory/project/code-purpose-pending.txt` (new, seeded)
- `.memory-tree.conf`: `PROJECT_REGISTRY_EXTRA` gains the two files
- `tools/policy/catalogue.toml`: the row's `summary` and `usage`
- `tools/policy/unsummarised-keys.txt`: drained by `lists --write`
- `tools/policy/policy.py`: `KIT_POLICY_VERSION` moved
- `.governance/policy.json`: regenerated, in its own commit
- `tools/memory-tree/README.md`
- `help/code.md`

### Alternatives rejected

- **Purposes keyed by file or dossier.** The research measured them rotting: 60% of files change in
  a week against 3.4% of bodies.
- **Slots in the index alone.** The index is a node-local cache; an agent's written purpose would not
  reach another node, so written slots are tracked and only derived ones are cached.
- **A workflow script for the agent's pass.** A new `tools/workflows/` script moves that kit's
  version, read from the review harness's template, for a pass that is one agent and one task;
  `pending --brief` gives any caller the same task with no new surface.

## 5. Production-readiness checklist

- security — S4 is the one write boundary for agent-written text other agents read: one line, at
  most 120 bytes, no control characters or backticks, key and hash checked against the record; the
  pass runs under no new grant.
- perf / scale — derived purposes are cached per blob; `--measure` reads the cached tables only.
  The population is about one row per undocumented definition, re-rendered at each landing.
- error / empty / loading states — a refused row names its reason; a refused value names itself; an
  empty slot file reads as no slots.
- observability — `--check` names each orphan and each compare finding; `show` names each purpose's
  state.
- risks — a stale slot's text may still be right; it stays visible, marked stale, so a writer can
  confirm it with one S4 row.
- testing — the plants of S9.
- migration — the population's first seed, S6.
- user docs — `help/code.md`, S10.

## 6. Acceptance criteria

- **AC1** — When `python code_enrich.py --fixture --plant derive` runs, `a.py::f` takes its
  docstring's first sentence with source `docstring`, the commented shell function takes its header
  with source `header`, and `a.py::g` and the bare shell function are in `--measure`'s output with
  reason `none`.
  Red when: a definition with a docstring is pending, or a name-only comment counts as a purpose.
- **AC2** — When the plant `slot` writes one row for `a.py::g` through `code_enrich.py write`,
  `gov_code.py show a.py::g` ends `· <that purpose>`; after a second commit edits one line of `g`'s
  body, `show` ends `(stale)` and `--measure` lists `a.py::g · stale`.
  Red when: a slot survives a body change as fresh, or a change to another definition stales it.
- **AC3** — When the plant `join` deletes `g` from `a.py` while its slot stays, `code_enrich.py
  --check` exits 1 naming the orphan; with the population's `a.py::g` row deleted while `g` still has
  no purpose, it exits 1 naming the missing row; with a docstring added to `g` and its row kept, it
  exits 1 naming the stale row; after `--write`, it exits 0.
  Red when: either side of the join can drift without a red.
- **AC4** — When the plant `values` commits `memory.code-enrich = "in-code-notes"`, a `gov:note`
  inside `g`'s range gives `g` its definition text as the purpose and the slot file is not read; with
  `"derived-only"`, `g` is pending though a slot names it.
  Red when: a value's second source is read under another value.
- **AC5** — When the plant `refuse` passes `write` five rows, one each with a key not in the record,
  a wrong hash, a two-line purpose, a 121-byte purpose and a purpose equal to the name, each is
  refused, exit 2 naming the row and the reason, and the slot file is unchanged.
  Red when: any of the five reaches the file.
- **AC6** — When the plant `brief` runs `pending --limit 2 --brief`, it prints two definitions with
  their keys, hashes and ranges and the answer format; under `derived-only` it exits 2 naming the
  value.
  Red when: the brief omits a hash, or a non-default value still yields a task.
- **AC7** — When `python policy.py get memory.code-enrich` runs in a repository whose policy file
  sets no value, it prints `symbol-hash-slots`, and after `policy.py lists --write` the summary list
  no longer names `memory.code-enrich`.
  Red when: the row is missing or still unsummarised.
- **AC8** — When `grep -n "memory.code-enrich" code.md` runs over the help page, it finds the purposes
  section naming the three values and the stale state.
  Red when: the page does not describe where purposes come from.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit epoch (shipped bytes move, the version moves)` · `policy fixtures` · `policy check` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `branch-guard self-test`

New arm: tools/memory-tree/code_enrich.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · `code_enrich.py --selftest` runs every plant, called by the `code record` leg beside `code_record.py --selftest`, its failing case staged by a `--check` that skips the orphan arm · none

## 8. Open questions

- **F1 — Where do written slots live?** Options: (a) the index, beside the record; (b) a tracked
  registry, `memory/project/code-purposes.tsv`, admitted by `PROJECT_REGISTRY_EXTRA`; (c) a new
  sanctioned directory `memory/code/`, a change to hygiene check 3's set. (a) loses an agent's work
  at the node boundary, since the index is a cache under the git common directory; (c) changes a
  governance carrier for one file. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the
  registry form TOOL-dTotalRecall-68 already takes for `census-kept-paths.txt`. widens: none · relaxes: none
- **F2 — What does `in-code-notes` read, and does the agent's pass run under it?** NP-11's option
  reads "in-code `gov:note` only". Options: (a) notes only, docstrings ignored; (b) docstrings and
  headers first, then a note, with no agent pass; (c) the agent's pass writes notes into code. (a)
  drops the 69.1% the research found derivable; (c) edits code outside a unit's write set, which
  retrofit's `[never]` refuses. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3: "only" read as
  the second source being in-code, matching the default's "derived first". widens: none · relaxes:
  none
- **F3 — How is the pending population joined both ways?** Options: (a) a `declared-set` ledger
  population, its both-ways compare the factory's; (b) a generated file with its own compare; (c) a
  `shrink-only` population, red on every new undocumented definition. (b) is a second compare of one
  fact; (c) reds ordinary work the clause does not forbid. RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, re-rendered at landing by a `[[generated]]` row whose check is the same compare.
  widens: none · relaxes: none
- **F4 — How does `code_enrich.py` read `code_row`, now that the record landed in the playbook kit?**
  S1 put the module in the memory-tree kit and read the record in process. `derive_code_record` is
  `tools/playbook/code_record.py`'s, and memory-tree's `requires` is empty (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 20). The key
  `<path>::<qualified name>` and the hash cell, 12 hex, agree with S1 to S4 as written. Options: (a)
  `code_enrich.py` homed where TOOL-dLinkedLibrary-14 §8 F3 homes `gov_code.py`, the playbook kit
  under that fork's recommendation, with S6's `[[ledger]]` and S7's `[[generated]]` rows, the seed
  argv and Files touched re-pointed at that kit; (b) the memory-tree path kept, the rows read from
  `code_record.py --dump` as a process, whose `d` lines carry name, range and hash, parsed by a
  second reader of the record text; (c) the memory-tree path kept, importing `code_record` in process
  under memory-tree's existing `requires_if` row for `playbook-render`, its `why` widened, as
  `record_find.py` imports `tag_index`, a read against the direction `tools/playbook/kit.toml`
  declares (its `requires` names memory-tree). Recommendation:
  (a), decided with F3 as one choice: S8 edits `gov_code.py` and both read one record. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 15, NP-11 (night-pass.md:531, :659),
  night pass point 3 item 3, research-code-orientation.md:87-92, TOOL-dTotalRecall-8 S7 and S10,
  TOOL-dTotalRecall-16 §4, TOOL-dWitnessedBar-13 and scout C's row for cl-0252.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-46, TOOL-dLinkedLibrary-52, TOOL-dLinkedLibrary-53, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §2 preamble · §3 Edges · §4 Evidence · §7 · §8 F4 added, open · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the dossier-staleness citation is by symbol; the policy adapter is cited as `tools/memory-tree/tree_lib.py#read_policy_value` with what it raises, and how `code_enrich.py` reads the record across the kit boundary is the open fork F4, its option (c) the in-process read under memory-tree's existing `requires_if` row for `playbook-render`, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 20.

## 10. Reuse audit

The seams extended: TOOL-dTotalRecall-16's derivation order and `derive_purpose`'s text rules,
extended from record kinds down to code definitions; TOOL-dTotalRecall-8's `code_row.hash` as the
key; TOOL-dWitnessedBar-13's ledger factory for the population, its `declared-set` direction the
both-ways compare the clause asks for; and TOOL-dLinkedLibrary-14's `gov_code.py show` as the
reader. `python tools/codebase-map/reuse_lookup.py "derive a one line purpose from a docstring or
header comment keyed by body hash"` ranked name stems (`key`, `derive_clause_hash`,
`derive_supersession_map`, `parse_conf_line`) and no docstring reader, so no existing seam fits the
derivation itself; `git grep ast.get_docstring` finds only a test suite. Scout C proposed the join
through `compute_coverage` (`tools/codebase-map/map_lib.py@ab4fc2c3:1404`); the ledger factory already calls
it (TOOL-dWitnessedBar-13 S4), so this unit reaches it through the factory rather than directly. The
recall query returned scout C's row, the packet's `[policies]` row and TOOL-dTotalRecall-16's scout
row, all agreeing.

Recall terms used: `python tools/memory-recall/query.py "how are code purposes derived from docstrings and kept fresh by body hash" --terms "memory.code-enrich purpose docstring header body hash symbol-hash-slots pending population enrichment NP-11 stale"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@ff254f3c62a2 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@ff254f3c62a2 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-7 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-1-prompt-writer.md]
