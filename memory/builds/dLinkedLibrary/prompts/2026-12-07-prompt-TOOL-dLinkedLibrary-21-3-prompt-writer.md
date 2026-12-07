**Serves:** log TOOL-dLinkedLibrary-21
**Caused-by:** TOOL-dLinkedLibrary-21

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-21

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-21 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-3-prompt-writer.md role-sha=05124eca6a8e task-sha=ef12e1af64a3 -->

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
- unit: TOOL-dLinkedLibrary-21 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-21`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b16cd40c2f82 class=claimed -->

What do the stub's version line and the help page's anchor change in S1, S6, S8 and section 2's second paragraph, and does AC6 still hold?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:c5e890d5bacf class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-21 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-21`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-4) to rev-5 so its build pass
can build it as written. Its builder (workflow `wf_4c380721-008`, pass base `305dfeee9`) committed nothing and handed back
the two claims below, every other claim it probed holding. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
- **D1 — the selftest stub's version line.** S1 says the selftest's existing stub answers a first line starting
  `Universal Ctags`, so its landed arms keep passing; the stub in `tools/playbook/code_record.py#run_selftest` answers
  `Stub Ctags 9.9, a fixture`, as section 2's second paragraph itself says, and the landed arm `ctags pack` checks the
  record header for `Stub Ctags 9.9`. Once S1's check lands that stub is refused, and the arms `ctags pack` and
  `ctags list input` turn red. Restate S1 (or S6) so the pass changes the stub's version answer to a first line
  starting `Universal Ctags` and the `ctags pack` arm's expected header string with it, and make section 2's second
  paragraph agree.
- **D2 — the help page's usage anchor.** S8 has `help/code-languages.md` carry the usage anchor for
  `policy:memory.code-languages`; `help/reference/policy.md` already anchors that key under its `memory.code-languages`
  heading, and `tools/govkit/docs_leg.py#read_docs_state` refuses an anchor on two pages (TWICE). Restate S8 so the
  page carries no anchor of its own for the key and links that section of `help/reference/policy.md`; check AC6 still
  holds as written.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
- Unit 21 is at rev-5 with D1 and D2 folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-21` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-divergence-brief.md@c70603cb3f36 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 21.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md@de4cd8c66134 class=claimed -->

```
# TOOL-dLinkedLibrary-21 — the ctags extractor pack: definitions and ranges for every language the built-in extractors do not read

**Status:** INPROGRESS · rev-4 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 16 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0258@bbce050b whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-21-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-21-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-21-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

A language other than Python, shell and JavaScript stays at file level in the `code` record under
the default `builtin`, so an adopter written in Go, Java or Rust gets no definitions, ranges or calls
for it (gap-mem-34). The owner chose a ctags pack as an opt-in (NP-10), and TOOL-dTotalRecall-8 S10
landed its arm in `tools/playbook/code_record.py`: under `memory.code-languages: builtin+ctags` or
`ctags`, the ctags on `PATH` supplies definitions and ranges, the record names the ctags version, and a
missing ctags stops the run. This unit adds what that arm lacks, as changes to its landed functions:
it refuses a ctags that is not Universal Ctags, keeps an adopter's option files and environment out of
the run, keeps an overload as a row of its own, anchors a call site by range under `ctags`, names a
language no extractor reads as `none`, and documents the three values on a help page.

## 2. Scope (IN)

The `code` record, its tables, its key switch, its stop on a missing ctags and its ctags arm are
TOOL-dTotalRecall-8's, landed in the playbook-render kit as `tools/playbook/code_record.py`: S2
(`tools/playbook/extract_code.py#extract_ranges` and the definition key `<path>::<qualified name>`),
S7 (the stored tables `code_facts` and `code_tree`, and the `CodeRecord` that
`tools/playbook/code_record.py#derive_code_record` returns, whose `code_row` is `(path, key, kind,
name, line, end_line, hash)` by `tools/playbook/code_record.py#CodeRecord`, whose `code_file` is
`(path, blob, lang, kit, test, skipped)`, and whose `code_meta` is a dict of `extractors`,
`languages`, `ambiguous` and `degraded`, with no `tree` or `ctags` key: the ctags version sits inside
`extractors`, as `builtin,ctags <version line>`), S9 (the bounds and `degraded`) and S10
(`memory.code-languages`, `builtin`, `builtin+ctags`, `ctags`, a missing ctags refused naming the
key), with its AC8. This unit is built on that landed code and re-specs none of it.

The landed arm (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 28):
`tools/playbook/code_record.py#read_code_config` resolves `ctags` with `shutil.which`, runs
`--version` with no shell, keeps the first line's text before its first comma as the version, folds
it into the cache `version` hash and the `extractors` cell, and raises `CodeRecordError` naming the
key when no ctags is on `PATH` or the spawn fails; `tools/playbook/code_record.py#read_ctags_defs`
copies each file under its tracked path into one `tempfile.TemporaryDirectory`, runs one
`ctags --output-format=json --fields=+neKS -f - -L -` there with no shell, refuses a non-zero exit
naming ctags's first stderr line, skips a line that does not parse, keeps the kinds of `CTAGS_FUNCTIONS`
and `CTAGS_CLASSES`, gives a tag with no `end` the one-line range `end = line` and a hash over it, and
leaves a name defined twice in one file reading as its first by
`tools/playbook/code_record.py#build_ordinals`; `tools/playbook/code_record.py#derive_language`
answers `BUILTIN`'s language for `py`, `sh`, `js`, `mjs` and `cjs`, `ctags:<ext>` for an extension
`DEFINITION_CARRYING_EXTS` of `tools/playbook/extract_code.py` holds when a ctags answered, and "" for
the rest; `tools/playbook/code_record.py#extract_facts` swaps the built-in definitions of a file ctags
read for ctags's, and `tools/playbook/code_record.py#render_facts` anchors each call site by its
built-in scope's name among them, the file when none matches. Version skew is met by the landed arm:
the version line is hashed into the cache `version`, so a node answering another version re-parses
every blob and one record never mixes two versions. Its selftest,
`tools/playbook/code_record.py#run_selftest`, plants a stub answering `Stub Ctags 9.9`.

What the landed arm lacks, by section 8 F3's (a):

- **S1** — The Universal Ctags check, in `tools/playbook/code_record.py#read_code_config`. A ctags
  whose `--version` exits non-zero, or whose first line does not start `Universal Ctags`, raises
  `CodeRecordError` naming `memory.code-languages` and saying the binary is not Universal Ctags
  (Exuberant Ctags has no JSON output). The selftest's existing stub answers a first line starting
  `Universal Ctags`, so its landed arms keep passing. Observed by AC1.
- **S2** — The run's isolation. `tools/playbook/code_record.py#read_ctags_defs` passes
  `--options=NONE` as ctags's first argument, and both of its spawns, `--version` in
  `tools/playbook/code_record.py#read_code_config` and the run, take the caller's environment less
  `CTAGS` and `ETAGS`, so neither an adopter's `.ctags.d` option files nor a variable adds a
  flag or a regex kind. The run's working directory stays the landed scratch directory. Observed by
  AC5.
- **S3** — Overload suffixes, in `tools/playbook/code_record.py#read_ctags_defs`. Within one file, a
  tag whose qualified name an earlier tag of that file already holds keeps the name with the suffix
  `#2`, the next `#3`, in line order, so each overload is a row and a key of its own. A tag with no
  `end` keeps the landed one-line row: `end_line` equal to `line` and the hash of
  `tools/playbook/extract_code.py#derive_range_hash` over that one line. The module docstring's "a
  name defined twice in one file reads as its first" gains "a ctags overload reads as `#<n>`".
  Observed by AC2 and AC3.
- **S4** — Re-anchoring under `ctags`, in `tools/playbook/code_record.py#extract_facts`. Where ctags's
  definitions replace a built-in file's, each call site's scope is re-anchored to the innermost
  ctags definition whose `line` to `end` range holds the call's line, the latest-starting one, or to
  the file when none holds it, before `tools/playbook/code_record.py#render_facts` indexes it. A
  call no longer falls to the file because ctags spells its enclosing scope differently from the
  built-in extractor. Observed by AC4.
- **S5** — The per-language `none` entry. `tools/playbook/code_record.py#build_derivation` collects
  the extension of each listed entry `tools/playbook/code_record.py#derive_language` answers "" for
  and `DEFINITION_CARRYING_EXTS` holds, and `tools/playbook/code_record.py#render_code_record`
  appends each, sorted, to the header's `languages` cell as `none:<ext>`, the spelling of the landed
  `ctags:<ext>`. Under `builtin` a tree holding `a.go` reads `python,shell,javascript,none:go`; under a
  ctags value the entry is empty, since ctags reads every such extension. `code_meta`'s `languages`
  is that cell, the state TOOL-dLinkedLibrary-14 reads as "not extracted for <ext>". A degraded
  record keeps the landed config cell, its reader already on the floor. Observed by AC4.
- **S6** — The arms, in `tools/playbook/code_record.py#run_selftest`, over the landed `tags` scratch
  repository and its stub on a private `PATH` (a script, and a `.cmd` shim on Windows): the stub's
  canned tags are written per arm beside it, and it records its argv, its working directory and
  whether `CTAGS` or `ETAGS` reached it. The arms are named in section 6. Observed by AC1 to AC5.
- **S7** — The kit README. `tools/playbook/README.md`'s section "The code record" gains one paragraph:
  the `none:<ext>` entry, the Universal Ctags requirement, and a pointer to `help/code-languages.md`.
  Observed by AC6.
- **S8** — The page `help/code-languages.md`: the three values of `memory.code-languages`, what each
  extracts, that a ctags value needs Universal Ctags on `PATH` on every node, that a missing or
  non-Universal ctags stops the record, that the record names the version, and what `none:<ext>`
  means; it carries the usage anchor `python tools/govkit/docs_leg.py --list` prints for the key, and
  `help/README.md` links it. Observed by AC6.

## 3. Non-goals (OUT)

- The `memory.code-languages` key, its catalogue row and summary, the stop's exit code, the cache
  version and the `code_meta` columns: TOOL-dTotalRecall-8 S7 and S10, cited.
- Version skew: met by the landed version hash (section 2's second paragraph); nothing is built for
  it.
- Calls, imports and test edges for a ctags language: ctags gives definitions only (night-pass.md
  NP-10 answer); those languages stay at definitions plus the `git grep` floor.
- The kinds read: the landed `CTAGS_FUNCTIONS` and `CTAGS_CLASSES` are section 8 F2's closed set; a
  per-language count of the kinds left out, a refusal of an unparsable output line, and ctags's
  `language` field as a file's `lang` are outside F3's (a) and stay unbuilt.
- Installing ctags, vendoring it or pinning one version fleet-wide: an adopter installs it.
- Docstrings or purposes for ctags definitions: TOOL-dLinkedLibrary-15's enrichment reads the rows
  and derives what it can.
- The readers' fallback when a language has no extractor: TOOL-dLinkedLibrary-14's `where`.
- Every `KIT_*_VERSION` constant and `gov:kit` marker: the lander mints them at landing.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-14` — `degraded`, with the per-language entry `none:<ext>` of S5 in `code_meta`'s `languages`: the two states in which `gov_code.py` names `where`, the `git grep` floor, as the fallback; its `<language>` is the extension
- **consumes-from** external — TOOL-dTotalRecall-8 S2, S7, S9 and S10 (the `code` record, its tables, `degraded`, `memory.code-languages`, the stop and the ctags arm, landed in `tools/playbook/code_record.py`) and its dispatch `derive_language` over `BUILTIN` and TOOL-dTotalRecall-13's `DEFINITION_CARRYING_EXTS`
- **hands-off** `TOOL-dLinkedLibrary-46` — `code record selftest`, the leg that runs `code_record.py --selftest`, which holds this unit's arms; no module of its own runs (id 49)
- **hands-off** `TOOL-dLinkedLibrary-52` — `read_ctags_defs`, the landed run whose scratch copies keep each tracked path, and so its basename (id 79)

## 4. Design

### Evidence

- `git grep -il ctags -- tools skills` at the run branch's head finds four files:
  `tools/playbook/code_record.py`, its README, `tools/playbook/adopt-playbook.sh`'s comment, and the
  `memory.code-languages` row of `tools/policy/catalogue.toml` (`allowed = ["builtin",
  "builtin+ctags", "ctags"]`, default `builtin`, owner dTotalRecall). No second ctags reader exists.
- ctags is not installed on this run's node: `command -v ctags` prints nothing, so every arm runs
  the stub, as TOOL-dTotalRecall-8 AC8 does.
- The owner's NP-10 answer, "Built-in, ctags pack opt-in (Recommended)", and the session's stated
  costs: no calls or docstrings from ctags, a binary on every node, version skew, a GPL licence, and
  "a missing ctags must stop the run rather than degrade"
  (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md@4f5e5809f696:673`).

### The changes

| S | Function in `tools/playbook/code_record.py` | Change |
|---|---|---|
| S1 | `read_code_config` | refuse a non-zero `--version` or a first line not starting `Universal Ctags` |
| S2 | `read_code_config`, `read_ctags_defs` | `--options=NONE` first; `CTAGS` and `ETAGS` dropped from both spawns' environment |
| S3 | `read_ctags_defs` | `#<n>` suffix on a repeated qualified name within a file |
| S4 | `extract_facts` | call-site scope re-anchored by line range where ctags's definitions replace the built-in ones |
| S5 | `build_derivation`, `render_code_record` | `none:<ext>` entries appended to the header's `languages` cell |

F3's (a) named `read_code_config`, `read_ctags_defs` and `derive_language`; reading the code, S4's
anchor is set in `extract_facts` and S5's entries need the tree listing `build_derivation` holds, and
`derive_language` changes in none of them.

### Inventory

Minted: no module and no public name. A helper the build adds is asked of
`python tools/lexicon/lexicon.py --suggest` under `--as py.function` at the pass. New: the arms of
section 6 and `help/code-languages.md`.

### Migration

None. The cache `version` hashes `tools/playbook/code_record.py`'s bytes
(`tools/playbook/code_record.py#read_code_config`), so every repository re-derives its record once on
the next run after the change lands; a repository under `builtin` gains only the `none:<ext>` entries.

### Rollout

Dark by default for S1 to S4: they run only under a ctags value an adopter commits to its policy
file. S5's entry appears under the default `builtin`.

### Files touched (estimate)

- `tools/playbook/code_record.py`
- `tools/playbook/README.md`
- `help/code-languages.md` (new)
- `help/README.md`

### Alternatives rejected

- **A module of its own, beside `code_record.py`.** The landed arm already reads ctags; a second
  reader is the copy the charter's `[reuse]` rule refuses (section 8 F1, F3).
- **Fall back to `builtin` when ctags is missing or not Universal.** The clause and NP-10 forbid it: a
  silent fallback reads as a record that covers the language.
- **Spell the `none` entry as a key of its own in `code_meta`.** The record's header carries
  `extractors` and `languages` only, by `tools/playbook/code_record.py#parse_code_record`; a third
  cell changes its grammar for one fact the `languages` cell can hold.

## 5. Production-readiness checklist

- security — ctags runs from `PATH` with no shell, `--options=NONE`, a scratch working directory, and
  `CTAGS`/`ETAGS` dropped, so neither an adopter's option files nor its environment adds a flag; a
  non-Universal binary is refused before it reads anything.
- perf / scale — unchanged: one ctags spawn per derivation over the uncached files; S4 scans each
  file's ctags definitions once per call site, a file's own definitions only.
- error / empty / loading states — an absent, failing or non-Universal ctags refuses naming the key;
  a tag with no `end` is a one-line row.
- observability — `code_meta` names the extractors, the version, and each unread extension as
  `none:<ext>`.
- risks — a ctags parser that names no `end` yields one-line rows whose hash covers only the
  definition's first line; ctags is GPL, run as a separate program and never linked or shipped.
- testing — the arms of S6, each run by `python tools/playbook/code_record.py --selftest`.
- migration — none; one re-derivation per repository.
- user docs — `help/code-languages.md`, S8, and the kit README paragraph, S7.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/code_record.py --selftest` runs, the arm `ctags exuberant`
  stages a stub whose `--version` answers a first line starting `Exuberant Ctags`, and `--check` refuses naming `memory.code-languages` and Universal Ctags, and the arm
  `ctags version fails` stages a stub whose `--version` exits non-zero and sees the same refusal.
  Red when: either stub's run derives a record, or the refusal omits the key.
  fixture: the stub is the selftest's; this node has no ctags.
- **AC2** — When the same `--selftest` runs the arm `ctags overloads`, a stub tagging `b.java` with
  class `Shop` and three `add` methods gives `code_row` keys `b.java::Shop.add`, `b.java::Shop.add#2`
  and `b.java::Shop.add#3` in line order.
  Red when: a later overload reads as the first, or a suffix is out of line order.
- **AC3** — When the arm `ctags no end` runs, a stub tag for `c.rs`'s `main` carrying no `end` gives
  a row whose `end_line` equals its `line` and whose hash is the extractor's range hash over that one
  line.
  Red when: the row's range runs past its line, or it carries no hash.
- **AC4** — When the arm `ctags anchors` runs under `ctags`, with a stub naming `d.py`'s function
  `entry` where the built-in extractor names it `main`, the `calls` edge out of that function's body
  has `src` `d.py::entry`; and the arm `builtin none` finds `code_meta`'s `languages` reading
  `python,shell,javascript,none:go` for the tree holding `a.go` under `builtin`, and no `none:` entry
  once the value is `builtin+ctags`.
  Red when: the call's `src` is the file `d.py` while a ctags definition's range holds its line, or
  `go` is missing from `languages` under `builtin`.
- **AC5** — When the arm `ctags options` runs with a `.ctags.d` directory in the scratch repository
  and `CTAGS` set in the parent environment, the stub's recorded argv opens `--options=NONE`, its
  recorded working directory is not the repository, and neither `CTAGS` nor `ETAGS` reached it.
  Red when: the run's argv, working directory or environment lets an option file or variable apply.
- **AC6** — When `grep -n "builtin+ctags" code-languages.md` runs in `help/`, it finds the page naming all
  three values, the stop on a missing or non-Universal ctags, and `none:<ext>`; `grep -n
  "code-languages.md" help/README.md tools/playbook/README.md` finds the link in both.
  Red when: the page is missing, does not describe the stop, or either link is absent.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `code record` · `docs` · `kit epoch (shipped bytes move, the version moves)`

New arm: tools/playbook/code_record.py · covers AC1 AC2 AC3 AC4 AC5 · `code_record.py --selftest`'s ctags arms, their failing case staged by the landed arm, which accepts a non-Universal stub, keeps an overload as its first, anchors a renamed scope to the file and lists no `none` entry · none

## 8. Open questions

- **F1 — Where does the pack live?** Options: (c) inside the landed ctags arm of
  `tools/playbook/code_record.py`, each change made to the function that owns it; (b) a module of its
  own, `code_ctags.py`, beside `code_record.py`, the rev-1 pick; (a) inside the `extract_code`
  canonical block, copied into every kit its `PARITY_ROWS` row names. The rev-1 pick of (b) rested on
  no ctags reader existing; TOOL-dTotalRecall-8 S10 landed one, and F3's (a) builds on it, so (b)
  would be a second reader and (a) ships an unread reader in kits that never call it. RESOLVED
  (agent, 2026-12-07, delegated): (c), superseded by F3's (a), rung 2, reuse of the landed arm.
  options: (c) > (b) > (a) · pick: (c) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — Which ctags kinds are definitions?** Options: (b) a closed set of kinds that name a body;
  (c) the per-language kind tables of `ctags --list-kinds-full`, read at run time; (a) every tag. (a)
  floods the record with variables and fields the built-in extractors never emit; (c) varies with
  the installed version. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, met by the landed
  `CTAGS_FUNCTIONS` and `CTAGS_CLASSES` of `tools/playbook/code_record.py`, so no
  `CTAGS_DEFINITION_KINDS` is minted; the count of the kinds left out is outside F3's (a).
  options: (b) > (c) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — What does this unit build, now that the parent landed a ctags arm?** TOOL-dTotalRecall-8
  S10 built the stop, the run and the stub arm this spec assumed it would add (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 28). Options: (a) re-scope to
  what the landed arm lacks, each a change to the landed functions: the Universal Ctags check,
  `--options=NONE` with `CTAGS` and `ETAGS` stripped, overload suffixes, re-anchoring call sites
  under `ctags`, and the per-language `none` entry TOOL-dLinkedLibrary-14 reads, with no new module,
  the empty-hash rule restated to the landed one-line row, and the help page; (b) mark
  cl-dClosedLoop-0258 built by the parent except the page and the `none` entry, the unit narrowed to
  those two with a deviation naming the parent's commit; (c) build a second ctags reader beside the
  landed one. Recommendation: (a): the clause's stop and version are already met, (c) is the second
  reader the charter's `[reuse]` rule refuses, and (a) keeps the hardening the clause's security
  line asks for. RESOLVED (agent, 2026-12-04, delegated): (a), folded into sections 2 to 7 at rev-4.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 21, NP-10 and its answer
  (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md@4f5e5809f696:530`,
  its lines 658 and 673 to 679 at that blob), TOOL-dTotalRecall-8 S2, S7, S9, S10 and AC8, and scout
  C's row for cl-0258.
- rev-2 · 2026-10-26 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-46, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · section 2 preamble, S1, S4, S5 · section 3 Edges · section 4 The run, Inventory, Files touched · section 6 AC4, AC6 · section 7 New arm · section 8 F3 added, open · every path is re-homed to `tools/playbook/`, the kit version moved being the playbook-render kit's, so `tools/memory-tree/check-memory-hygiene.sh` leaves Files touched and its `branch-guard self-test` guard no longer trips; `code_row` and `code_meta` are restated as built, the ctags version read from `extractors`; the parent's landed ctags arm is stated, and what this unit still builds is the open fork F3, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 27, 28.
- rev-4 · 2026-12-07 · section 1 · section 2 S1 to S8 · section 3 · section 4 · section 5 · section 6 AC1 to AC6 · section 7 · section 8 F1, F2, F3 · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-21-alignment-brief, items R1 to R3 and its re-verification: R1, F3's (a) folded: S1 to S5 are changes to the landed `tools/playbook/code_record.py` functions, S6 its selftest arms, no new module, S3's empty-hash rule and AC3 restated to the landed one-line row, the help page kept as S8; R2, F1 re-resolved (c), superseded by F3's (a), and F2 kept with its (b) met by the landed `CTAGS_FUNCTIONS` and `CTAGS_CLASSES`; R3, the Files touched row that moved the kit version is dropped, the lander minting it; R4, F3's (a) named three functions, but S4's anchor sits in `tools/playbook/code_record.py#extract_facts` and S5's entry in `tools/playbook/code_record.py#build_derivation` and `tools/playbook/code_record.py#render_code_record`; R5, version skew (rev-3 S6, AC6) is met by the landed cache version, so it leaves scope; R6, rev-3 S2's refusal of an unparsable line, S5's ctags `language` as `lang` and F2's count of the kinds left out are outside F3's (a) and move to section 3; R7, the memory-tree README holds no code-record section, so S7's paragraph goes to `tools/playbook/README.md`; R8, the evidence's `git grep` now finds four files, and every bare line cite is blob-pinned; hand-offs: TOOL-dLinkedLibrary-14 reads the entry spelled `none:<ext>`, TOOL-dLinkedLibrary-46 runs the arms inside `code_record.py --selftest` with no module of its own, TOOL-dLinkedLibrary-52's `extract_ctags_defs` is the landed `read_ctags_defs`, whose copies already keep each tracked path.

## 10. Reuse audit

The seam extended is TOOL-dTotalRecall-8's landed ctags arm in `tools/playbook/code_record.py`:
`tools/playbook/code_record.py#read_code_config`, `tools/playbook/code_record.py#read_ctags_defs`,
`tools/playbook/code_record.py#extract_facts`, `tools/playbook/code_record.py#build_derivation`,
`tools/playbook/code_record.py#render_code_record` and the selftest
`tools/playbook/code_record.py#run_selftest`, with `tools/playbook/code_record.py#derive_language`
deciding which extensions ctags reads. Every change of section 2 is made inside those functions, and
no module or second reader is added. At rev-1 `python tools/codebase-map/reuse_lookup.py "read
definitions and line ranges from universal ctags json output for languages without a builtin
extractor"` ranked name stems only and no ctags reader; at rev-4 `git grep -il ctags -- tools skills`
finds the landed arm and nothing else that reads ctags. Scout C's proposed home inside the
`extract_code` block is the one place this spec departs from it (section 8 F1).

Recall terms used: `python tools/memory-recall/query.py "how does the ctags extractor pack add definitions for languages the builtin extractors do not read" --terms "ctags extractor pack memory.code-languages builtin+ctags code record definitions ranges night pass NP-10"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@f2203213692b class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@f2203213692b class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-21 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-3-prompt-writer.md]
