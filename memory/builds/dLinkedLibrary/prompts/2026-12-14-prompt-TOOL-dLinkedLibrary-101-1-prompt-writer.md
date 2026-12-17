**Serves:** log TOOL-dLinkedLibrary-101
**Caused-by:** TOOL-dLinkedLibrary-101

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-101

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-101 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-1-prompt-writer.md role-sha=05124eca6a8e task-sha=e5ce8a87d16c -->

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
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-101`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:bdc4484dad38 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-101`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-101.md` (rev-1) to rev-2 at the run
branch's head `4b5a63a17`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds, or whose subject no unit builds, carries no row, and if none is left
to build, retire the unit instead, as units 92 and 99 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
- **R1 — unit 96 is at rev-4, committed at `aa5f5875c`.** Its rev-4 keeps only its S15 and holds no row for its S5,
  S6 or S8, nor for its AC6 or AC8: unit 90 at rev-4 built no `ci_lines`, no decode walk exists, and
  `tools/memory-tree/tree_lib.py#read_blobs_at` has no `raw` keyword, nor does the census read through it. Read at
  the head how `tools/memory-tree/adopt_program.py#read_ci_jobs` and its callers get a CI file's text, and re-decide
  S1 to S5 of this unit on what the tree holds. Unit 98 is re-aligned at the same head and rests on the same rows of 96, so decide each row that consumes 98 S1 or S2 on whether 98 can keep them under R1. A row that only extends the staged reds of the raw read of unit 96 has no subject.
- **R2 — the finding.** If the defect this unit's finding names still reaches the census by the route the tree does
  build, say so in section 8 as a fork, resolved under the delegated mandate: keep a row that closes it against the
  built route, or retire it with the reason. Probe with `python -I` over scratch trees under `%TEMP%/<short>` where
  a reading decides it.
- **R3 — the mirrors.** Say whether its consumes-from edges to units 96 and 98 still read true of what this revision keeps, and name every moved
  mirror in the return, unit 102's among them.

- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
- Unit 101 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-101` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md@6b90fa5aa69d class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 101; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-101.md@5c173d048a44 class=claimed -->

```
# TOOL-dLinkedLibrary-101 — the raw blob read's two arms each fail on their own staged break

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-101-deviation-1011.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-101-deviation-1011.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 29 at HIGH**, report item **H2**. Id 10 shares the item and is its own unit,
`TOOL-dLinkedLibrary-98`.

Id 29 is the failure-envelope half of the item. `TOOL-dLinkedLibrary-96` AC8's red clause, "the raw mode
decodes or folds, or the default changes for an existing caller", names two breaks and stages neither.
Its "folds" arm cannot fire over a blob git already folded, and its "default changes" arm reads only a
blob holding `FF`, for which the default path returns None whether it decodes, folds or does neither. On
this repository's Windows nodes neither arm of AC8 is ever seen red.

This unit stages each arm's break against the blob unit 98 proves: a copy of `read_blobs_at` whose raw
branch folds CR LF must fail 98's compare, and a second blob without `FF` makes the default path's decoded,
folded text observable, so a default that changed fails too. It repairs `TOOL-dLinkedLibrary-96` and
builds one step after it (order 38).

## 2. Scope (IN)

- **S1** — The folding red. A scratch copy of `tools/memory-tree/tree_lib.py` whose `raw` branch returns
  the body with `.replace(b"\r\n", b"\n")` applied, imported in place of the real module by `python -I`
  with the copy's directory first on `sys.path`, runs unit 98's probe over 98's blob; the probe prints a
  mismatch naming `cr=0` against the three CRs written and exits non-zero. Observed by AC1.
- **S2** — The decoding red. A second scratch copy whose `raw` branch returns `body.decode("utf-8",
  "replace")` runs the same probe, which prints a mismatch naming the type returned, `str` for `bytes`.
  Observed by AC1.
- **S3** — The default arm, made discriminating. A second blob, written filter-free and proved by 98 S1
  and S2, holds `EF BB BF`, `jobs:\r\n` and `  t:\r\n` with no `FF`. `read_blobs_at` without `raw` returns
  for it the text `"\ufeffjobs:\n  t:\n"`, the default path's strict decode with CR LF folded and the BOM
  kept, exactly as `tree_lib.py:364` gives it today; for 98's `FF` blob it returns None. Observed by AC2.
- **S4** — The default red. A scratch copy whose default path no longer folds CR LF returns
  `"\ufeffjobs:\r\n  t:\r\n"` for S3's blob, and the probe exits non-zero naming the default arm.
  Observed by AC2.
- **S5** — The record. 96's acceptance ledger carries an amendment line citing this unit, recording AC8's
  two arms each seen red on its staged copy. Observed by AC3.

## 3. Non-goals (OUT)

- How the blob keeps its CRs and the precondition before the read: id 10, `TOOL-dLinkedLibrary-98`.
- Changing `read_blobs_at`: 96 S8 builds `raw`; the staged copies live under the run's scratch root and
  are deleted after the read.
- A repo-wide check that a staged red exists for every arm a red clause names: the report's left-shift
  class, a separate mechanism.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S8's `raw` keyword and AC8's red clause, whose two named breaks S1 to S4 stage (id 29)
- **consumes-from** `TOOL-dLinkedLibrary-98` — S1's filter-free blob and S2's precondition, which S1 and S3 read the staged copies against (id 29)

## 4. Design

### Evidence

- `tools/memory-tree/tree_lib.py@dc878549:364` is `out[(rev, path)] = body.decode("utf-8").replace("\r\n", "\n")`,
  inside a `try` whose `except UnicodeDecodeError` stores None (`:365-366`); the codec is `utf-8`, so a
  leading U+FEFF is kept.
- 96 AC8 (`2026-10-27-spec-TOOL-dLinkedLibrary-96.md`, AC8) reads one blob holding `FF`, for which the
  default path returns None under every variant of the decode.
- The report's skeptic showed on this node that a plain `git add` under the inherited `core.autocrlf=true`
  drops every CR of such a blob (finding id 29).

### The four reads

| Copy of `tree_lib.py` | 98's `FF` blob, `raw=True` | S3's blob, no `raw` | Verdict |
|---|---|---|---|
| the real module | the written bytes, `cr=3` | `"\ufeffjobs:\n  t:\n"` | held |
| raw branch folds (S1) | bytes, `cr=0` | as real | red, raw arm |
| raw branch decodes (S2) | a `str` | as real | red, raw arm |
| default stops folding (S4) | as real | `"\ufeffjobs:\r\n  t:\r\n"` | red, default arm |

### Rollout

Order 38, one step after `TOOL-dLinkedLibrary-96`, after `TOOL-dLinkedLibrary-98`'s pass, whose blob it
reads. The pass writes no product code: it runs the four reads by `python -I -c` under a short absolute
scratch root and writes S5's line.

### Files touched (estimate)

- `memory/builds/dLinkedLibrary/build/`: S5's amendment line and this unit's acceptance ledger

### Alternatives rejected

- **A selftest arm in `tree_lib.py`'s callers.** `deviation_join.py`'s `check_blob_reader` grades the
  join's reader, not `raw`; a durable arm for one keyword's two arms is scaffolding no later unit reads.
- **Dropping the `FF` byte from 98's blob.** It loses the case 96 S9 exists for, a non-UTF-8 file the raw
  read must still return; S3 adds a blob instead.

## 5. Production-readiness checklist

- security — keeps the raw read the census's CR scan depends on from passing while it folds.
- perf / scale — four reads over two blobs.
- error / empty / loading states — each staged copy exits non-zero naming its arm.
- observability — the probe names the arm and the CR count or type it read.
- risks — none beyond the probe: no product code changes.
- testing — AC1 to AC3 by the probe, its staged copies and a ledger grep.
- migration — none.
- user docs — none under `help/`: no behaviour changes.

## 6. Acceptance criteria

- **AC1** — When the probe runs by `python -I` against S1's folding copy and then S2's decoding copy of
  `tree_lib.py`, each run exits non-zero over 98's blob, the first naming `cr=0` and the second naming a
  `str` return, while the real module prints `cr=3`.
  Red when: a copy whose raw branch folds or decodes passes the compare.
- **AC2** — When the probe reads S3's blob without `raw`, the real module returns `"\ufeffjobs:\n  t:\n"`
  and S4's copy returns text holding `\r`, and the run over S4's copy exits non-zero naming the default
  arm.
  Red when: the default arm reads only a blob for which every variant returns None.
- **AC3** — When `grep 'TOOL-dLinkedLibrary-101'` runs over 96's acceptance ledger, it prints the line
  recording AC8's raw and default arms each seen red.
  Red when: AC8 stands answered with no arm ever seen red.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 29 (HIGH, item
  H2, which id 10 shares).

## 10. Reuse audit

The seam extended is 96 AC8's probe of `read_blobs_at` (`tools/memory-tree/tree_lib.py@dc878549:328`), as unit 98
corrects its blob. `python tools/codebase-map/reuse_lookup.py "write a git blob without line ending
conversion"` ranked `git`, `write`, `write_text` and `run_git`, none a staged-copy harness for a module,
so no existing seam fits beyond the probe; the staged copies are scratch files of one run.

Recall terms used: `python tools/memory-recall/query.py "how does a scratch repository keep crlf bytes for a raw blob read" --terms "read_blobs_at raw crlf autocrlf scratch repository hash-object no-filters cat-file od precondition"`
```

### task:reuse

<!-- gov:fact key=cmd:f80407e10f6a:b420a0db0e8f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-101

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@60d2fc2c0645 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-95 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:da82eeb4aec9:b420a0db0e8f class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-101

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-1-prompt-writer.md]
