**Serves:** log TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-52

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-52 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-1-prompt-writer.md role-sha=05124eca6a8e task-sha=8e964c6f93da -->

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
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-52`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:61625538b775 class=claimed -->

Frame unit 52's rev-9: which of S1 to S53 the passes built since rev-8 already hold, which gaps stay open to build, whether the open rows fit under the size ceiling or split, and whether retirement is a live fork

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:a57f186af259 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-52`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-8) to rev-9 at the run
branch's head `4f18f76e3`, so its build pass builds only the gaps still open and observes each row against the tree
as it now stands. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
- **B1 — every unit it consumes from is terminal.** Each unit its Edges block names but TOOL-dLinkedLibrary-59 and
  TOOL-dLinkedLibrary-64 is CLOSED at the head (DERIVED, line 3 of each spec). Since rev-8 the passes of
  TOOL-dLinkedLibrary-9, -42, -83, -84, -85 and -89 landed, the last four on `tools/memory-tree/adopt_program.py`.
  Re-check each of S1 to S53 against `4f18f76e3`: keep it, narrow it to the gap still open, or drop it where a
  built unit already holds it, naming that unit and its commit. A row its own section 4 says another unit now
  lands (S33's rev-8 note) stays dropped.
- **B2 — the spec sits at its size ceiling.** It is 49107 bytes against the 49152-byte live-spec ceiling (DERIVED,
  `wc -c` and `tools/memory-tree/check-memory-hygiene.sh` check 12). Tighten the prose you touch and drop what B1
  drops; add nothing beside it. If the rows still open cannot fit under the ceiling, the split is a fork: settle it
  under the delegated mandate, name the rows each half takes in section 8, and say so in section 1 and section 9;
  the main loop runs `--rescope add`.
- **B3 — the dead-path waivers.** TOOL-dLinkedLibrary-53's pass (`7f712e138`, merging before this unit dispatches)
  keys rows of `memory/project/dead-path-waivers.txt` by the exact text of lines in
  `tools/codebase-map/kit.toml`, `tools/memory-tree/HYGIENE.template.md`, `tools/memory-tree/check-memory-hygiene.sh`
  and its suite, and `tools/memory-tree/record-kinds.toml`. Where a row still open here edits such a line, its Files
  touched names `memory/project/dead-path-waivers.txt` and its criterion re-keys that row; say which rows, or that
  none do.
- **B4 — the retired units.** TOOL-dLinkedLibrary-57 and -58 are WONTDO (`8831882e5`, `31eb055e7`); drop any clause
  that waits on them.
- If B1 to B3 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in section
  1 and section 9: the main loop runs `--rescope`.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag, never by its number. A new
  fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1 to B4 and this brief in the section 9 rev-9 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
- Unit 52 is at rev-9; its section 9 rev-9 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-52` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-rev9-brief.md@68c3292a8337 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 52, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md@e5bca0a28457 class=claimed -->

```
# TOOL-dLinkedLibrary-52 — the code half of the round-1 audit's minors: 53 findings closed where the built code holds them

**Status:** DEFERRED · rev-8 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-52-deviation-521.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-52-deviation-521.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-52-deviation-522.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-52-deviation-522.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
50 MEDIUM and 14 LOW findings. `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` batches them; they split into two disjoint write sets by
M6 (§4 "Why two units"), so this unit takes the 53 that change built code, a kit file, a generated map
artifact or the decision log, and `TOOL-dLinkedLibrary-53` takes the 11 that touch none of these.

This unit's findings, each its own scope item, by report id: MEDIUM 5, 24, 6, 7, 9, 40, 63, 11, 14, 15,
21, 60, 23, 25, 28, 31, 32, 33, 34, 37, 39, 44, 74, 45, 46, 47, 48, 52, 53, 55, 62, 61, 68, 69, 70, 71,
72, 73, 75, 78, 79, 80; LOW 17, 18, 19, 29, 41, 36, 38, 42, 54, 66, 81. Each item names its id and the
report item it shares (R16 to R71). It lands after every unit (order 27): its items land on many units,
so it repairs none in particular.

## 2. Scope (IN)

Where an item corrects what a unit's criterion asserts, that unit's acceptance ledger answers the
criterion AMENDED, naming this unit and the item.

- **S1** — id 5, R16. `adopt_program.py --fixture --plant split` (`TOOL-dLinkedLibrary-8` AC3) rates 20
  candidates: 18 agreed (5 `major`, 5 `minor`, 4 `waiver`, 4 `process-rule`) and 2 split, (`major`,
  `minor`) and (`waiver`, `process-rule`); p_o 0.9, p_e 0.25. Observed by AC1.
- **S2** — id 24, R16. The plant pins `kappa 0.867 over 20 rows · pass`, both split rows settle `split`
  with `Major` `no`, `--ratify` lists none under `author-rubric` and the 5 major and 2 split under
  `docs-owner-ratifies`. Observed by AC1.
- **S3** — id 38, R66. `decision_rubric.py` exports `read_labels(path)` and `derive_settled_rows(rows_a, rows_b,
  split_major=True)`, the reader and settler `agree` and `route` use; `adopt decisions --rate` calls both
  with `split_major=False`, holding no labels parser of its own. Observed by AC1.
- **S4** — id 6, R17. `derive_decision_rows` (`tools/memory-tree/row_grammar.py`, `TOOL-dLinkedLibrary-22`
  S6) takes a row whose current text no commit added from the first commit adding its id,
  `git log --reverse -m -S'<id> ·'` over the log and its archives; TOOL-aMendedLedger-8, -9 and
  TOOL-aFoldedQuarry-9 are that population at base. Observed by AC2.
- **S5** — id 19, R63. A row's segment is `· decides=<target>[,<target>]` at the row's end, the one lead
  `derive_decision_rows` parses; `TOOL-dLinkedLibrary-1`'s pointer row carries it in that form. Observed by
  AC2.
- **S6** — id 32, R31. One producer of a `Decided:` trailer's `decides` edge: the trailer half of
  `derive_decision_rows` reads PLAY-dOrderedCharter-28 S5's `read_trailer_edges`; one ask row in
  `memory/builds/dOrderedCharter/BACKLOG.md` asks that adapter to read through
  `commit_trailers.decided`. Observed by AC3.
- **S7** — id 34, R33. The decision log's rule (`memory/DECISIONS.md:6`) holds: the rows
  `TOOL-dLinkedLibrary-25` S3 moved and the ids its S4 re-keyed return to their bytes and positions at
  base `5fede642`; each misfiled row and each duplicated id is recorded by an appended note (I26), and
  `ROW_DUPLICATE_PIN` reads its base value, so the log's diff against base is additive. Observed by AC4.
- **S8** — id 28, R29. Check 27 over this unit's commit carrying S7 reports no unsatisfied near match for
  the five ids S4 of unit 25 re-keyed; the lines are recorded in this unit's ledger. Observed by AC4.
- **S9** — id 7, R18. `tools/memory-tree/ANNOTATION-STYLE.template.md` and its render
  `memory/guides/ANNOTATION-STYLE.md` name, in A1, the `annotations` leg's resolve arm and its
  `annotation-resolve-legacy` population where `TOOL-dLinkedLibrary-25` S7 named the drift signal unit 11
  takes out of the tree. Observed by AC5.
- **S10** — id 9, R19. `adopt_instructions.py` writes and parses the paragraph ruling `drop`, the value
  `TOOL-dLinkedLibrary-8` §4 closes the set with, in place of `discard`.
  **Readers:** by name: READER NOT IN TREE, since `discard` is spelled only by `TOOL-dLinkedLibrary-23`'s
  module and help page, which land with that unit · by value: the factory's closed-set refusal on the
  `ruling` row (S11), `--rule`'s parser and `help/adopting-instructions.md`'s option list, each reading
  the value. Observed by AC6.
- **S11** — id 40, R19. The paragraph `Ruling` values sit once, on the `ruling` row of the factory's
  per-kind table in `tools/memory-tree/build_records.py` (PLAY-dOrderedCharter-42 S2), where
  `TOOL-dLinkedLibrary-8` §4 puts every subject's closed set. TOOL-dTotalRecall-1's `ruling` row in
  `record-kinds.toml` carries no value column and its field check grades presence and order alone (its
  S4), so it reads no value.
  **Readers:** by name: READER NOT IN TREE, the row lands with `TOOL-dLinkedLibrary-8` · by value:
  `read_record`'s closed-set refusal (PLAY-dOrderedCharter-7 S7), which the door runs at its write
  boundary (TOOL-dTotalRecall-2 S4), and `--rule`'s parser. Observed by AC6.
- **S12** — id 63, R19. `core.py adopt instructions --rule <key> drop` passes the door's write-boundary
  refusal, the factory's `read_record` over the `ruling` row's closed set (TOOL-dTotalRecall-2 S4), and
  writes its `ruling` record.
  **Readers:** by name: READER NOT IN TREE, as S10 · by value: that refusal, through `gov_record.py new
  ruling`. Observed by AC6.
- **S13** — id 21, R26. A harness file carrying the `gov:playbook` marker pair, or byte-equal to the
  charter at any revision of its history, is stale wiring: the capture re-wires it and holds no pair for
  it. Observed by AC7.
- **S14** — id 60, R26. A captured body holding a line `is_marker_line` reads as a registered region
  marker is refused, naming the file and line; the `stale-copy` plant keeps `--check-render` green.
  Observed by AC7.
- **S15** — id 62, R47. The capture reads tracked regular files, and symlinks resolving inside the
  repository; an ignored or untracked harness file is refused naming it, and a dangling symlink is named
  and left for S2's refusal. Observed by AC7.
- **S16** — id 61, R48. A repeated paragraph's key carries an ordinal, `<src>#p<hash>.<n>`, so each
  occurrence is ruled; a plant of two identical `---` paragraphs under `refuse` drains to zero. Observed by
  AC8.
- **S17** — id 36, R65. The paragraph key is `<src>#p` + `derive_pin_hash(text)`
  (`tools/memory-tree/design_lib.py`, PLAY-dOrderedCharter-24 S7), carried inline in
  `adopt_instructions.py` under a `pin_hash_py` row of `PARITY_ROWS` in `tools/lib/resolve-python.test.sh`
  whose canonical is the marked block in `design_lib.py` (§8 F4). Observed by AC8.
- **S18** — id 11, R20. `reuse_entries.py --fixture --plant convention-part` tracks
  `memory/map/conventions/x.reuse.toml` in a scratch clone; hygiene check 3 names it without
  `D:conventions` and is silent with it. Observed by AC9.
- **S19** — id 14, R23. `annotations.py`'s selftest composes each planted word at run time,
  `"gov:" + "planted-word"`, so no tracked file spells it and the census sees none. Observed by AC10.
- **S20** — id 15, R24. Where `TOOL-dLinkedLibrary-17`'s deviation record 171 exists, the `ARMS` table
  holds no `span` entry and `check` prints `annotations: span: not built — hybrid loses`. Observed by
  AC10.
- **S21** — id 31, R30. `check_resolve` takes its defined set from `corpus_ids.walk(...)['defs']` as
  `gotchas.load_defined_ids` does (`tools/memory-tree/gotchas.py@61e3431e:162`), and honours the `missing:`
  citation form; `derive_defined_ids` is deleted with its one caller re-pointed.
  **Readers:** by name: READER NOT IN TREE, the function lands with `TOOL-dLinkedLibrary-4` · by value:
  `check_resolve`'s verdicts and the legacy population `TOOL-dLinkedLibrary-11` seeds from them.
  Observed by AC11.
- **S22** — id 68, R49. The citation cut: a `memory/` path loses trailing punctuation and a
  `:<line>[,<line>]` tail; a token holding `*`, `<` or `{` is not a citation; a directory resolves when
  `git ls-files <dir>/` lists anything. Observed by AC11.
- **S23** — id 69, R50. With no compare base, `resolve_compare_base` answering `(None, why)`, the budget
  and `required` print `annotations: budget: unarmed — <why>` and exit 0, never a green count. Observed by
  AC12.
- **S24** — id 70, R51. `derive_block_anchor` keys a block by its first line that is not a banner, a
  comment line of one repeated punctuation character, so a banner block inserted above shifts no key.
  Observed by AC12.
- **S25** — id 23, R27. RETIRED at rev-5: moved whole into TOOL-dLinkedLibrary-5's S3, whose pass builds
  the holds-now view and its fixture case. NOT OBSERVED here: this unit builds nothing for it.
- **S26** — id 52, R43. `LIBRARY_VIEWS` moves to the catalogue key `memory.library-views`, read through
  `read_policy_value`; gov's `.governance/policy.toml` sets it, and `.memory-tree.conf` and its example
  hold no `LIBRARY_VIEWS` line.
  **Readers:** by name: `.memory-tree.conf` · by value: `library_views.py`'s switch and the
  `gen_build_index.py` calls `TOOL-dLinkedLibrary-6` S3 adds, re-pointed. Observed by AC13.
- **S27** — id 53, R44. `GOTCHA_FIELDS` moves to the catalogue key `gotchas.fields`, read through
  `read_policy_value`; `.memory-tree.conf` and its example hold no `GOTCHA_FIELDS` line.
  **Readers:** by name: `.memory-tree.conf` · by value: `gotchas.py`'s required-field check and
  `memory/HYGIENE.md`'s sentence, re-pointed. Observed by AC14.
- **S28** — id 17, R61. `GOTCHA_KEYS` in `gotchas.py` is the admitted set, `gotchas.fields` its required
  subset; `TOOL-dLinkedLibrary-24`'s `gate:`, `planted:`, `shape:` and `observed:` join `GOTCHA_KEYS`.
  Observed by AC14.
- **S29** — id 18, R62. `parse_front_matter`'s `kind: note` refusal names `kind: class` alone. Observed
  by AC14.
- **S30** — id 25, R28. The leg-named classes are a derived population: `gotchas.py --report` prints
  `leg-named classes — <n>: <stems>`, the classes whose prose holds a backticked leg name of
  `LEG_MANIFEST` in a sentence matching `gated by|in|at`; each carries `gate:` or reads `partly-gated`.
  Observed by AC15.
- **S31** — id 33, R32. One class-to-leg fact read twice and compared: a class whose `gate:` names a leg
  whose `tests` (TOOL-dWitnessedBar-22) lacks `class.<name>`, and a `class.<name>` in a leg's `tests`
  whose record's `gate:` names another leg, each red; one ask row in `memory/builds/dWitnessedBar/BACKLOG.md`
  proposes recording `observed:` as a seen-red record (TOOL-dWitnessedBar-7). Observed by AC15.
- **S32** — id 37, R35. The legs units 7, 9, 10 and 23 add stay one declaration each, written by
  `leg_factory.py new` at those units' passes in `tools/memory-tree/kit.toml`, `tools/hooks/kit.toml` and
  `tools/playbook/kit.toml` and rendered into `tools/gate-legs.json`, each carrying the `enforces` its
  unit names: `annotations` `["practice.one-fact"]`, `record origin (stored origin against history)`
  `["practice.derive"]`, and `annotations selftest`, `annotations-read self-test`, `record origin
  selftest`, `retrofit progress selftest` and `adopt instructions selftest` `["practice.verify"]`
  (TOOL-dWitnessedBar-51 S12). S33 to S36 edit those declarations and no manifest row, and
  `leg_factory.py --check` exits 0. Observed by AC16.
- **S33** — id 45, R39. `TOOL-dLinkedLibrary-9`'s two legs land declared by that unit's S4 (its
  rev-6, section 8 F5) with their subject, ceiling, `enforces`, the check leg's chunk, their claim in
  `memory/map/features/memory-tree-hygiene.md` and their rows in `tools/govkit/subject-pins.tsv`,
  `tools/run-gates/selftest-budgets.txt` and `tools/run-gates/ceiling-evidence.txt`; this item adds
  the row left, `record origin selftest`'s entry in `WHOLE_RUN` of
  `tools/run-gates/foreign-prefix.gov.test.sh`. The meta rows S34 and S35 name are a leg's rows in
  `subject-pins.tsv`, `selftest-budgets.txt`, `ceiling-evidence.txt` and `WHOLE_RUN`. Observed by
  AC16.
- **S34** — id 46, R40. `TOOL-dLinkedLibrary-10`'s `retrofit progress selftest` leg, declared with its
  argv, chunk, subject, ceiling and `enforces` by that unit's S7, gains its guard and S33's meta rows.
  Observed by AC16.
- **S35** — id 47, R41. `TOOL-dLinkedLibrary-23`'s `adopt instructions selftest` leg, declared in
  `tools/playbook/kit.toml` by that unit's S11, gains S33's meta rows and the playbook dossier's claim.
  Observed by AC16.
- **S36** — id 48, R42. `TOOL-dLinkedLibrary-7`'s `annotations selftest` and `annotations-read
  self-test` legs gain `WHOLE_RUN` rows; the map's generated artifacts are re-rendered. Observed by AC16.
- **S37** — id 55, R45. `tools/codebase-map/gen_map.py@62dab4a8:121` (render `memory/map/README.md:30`) and
  `tools/codebase-map/INVENTORY-DERIVATION.md:67`, :105 point at the moved prose record and the reuse
  entries in place of `## Shared seams` prose. Observed by AC17.
- **S38** — id 80, R59. `gen_map.py --write` renders `memory/map/README.md` only where its bytes equal a
  past render of `_README`; otherwise it prints `README.md is authored — not rendered` and leaves it.
  Observed by AC17.
- **S39** — id 66, R70. `dossier_move.py apply` writes one dossier's proposals and record, then shrinks
  it; a re-run skips a seam whose proposal exists, keyed `<feature>.<n>`. Observed by AC18.
- **S40** — id 44, R38. The rows of `memory/project/encoding-posture-sites.txt` for `rank_harness.py`
  and `replay-phrases.py`, the ledger's two `subprocess` rows keyed by those paths, are drained in the deletion's commit. Observed by AC19.
- **S41** — id 74, R38. `tools/codebase-map/kit.toml`'s two `[[files]]` rows (:48, :57) and the arms of
  `tools/codebase-map/selftest.py` (:1905, :2129, :2535, :2577) that load the three deleted files are
  deleted.
  **Readers:** by name: `tools/codebase-map/kit.toml`, `tools/codebase-map/selftest.py` · by value: govkit's
  install walk over `[[files]]` and the selftest's arm count. Observed by AC19.
- **S42** — id 29, R64. `house_index.py` reads the legs by running `gotchas.py --leg-names`, a verb this
  item adds to memory-tree's `gotchas.py` printing `load_leg_names`'s set one name per line, or exiting
  3 with one line when `LEG_MANIFEST` is blank, as a subprocess found by its inline `resolve_kit_dir`
  (§8 F4); it holds no manifest reader of its own. Observed by AC20.
- **S43** — id 41, R64. The scout role's body is measured as `check_roles.py` measures it; this unit's
  ledger records the figure against the 1536-byte ceiling. Observed by AC20.
- **S44** — id 54, R68. `HOUSE_INDEX_DIRS` and `HOUSE_INDEX_KINDS` move to catalogue keys
  `reuse.house-index-dirs` and `reuse.house-index-kinds`; one ask row in
  `memory/builds/aScoutedSeam/BACKLOG.md` names them; `memory/map/features/review-harnesses.md` claims
  `reuse-bench.js` in `workflow-scripts`.
  **Readers:** by name: READER NOT IN TREE, both keys land with `TOOL-dLinkedLibrary-2` · by value:
  `house_index.py`'s directory and kind lists. Observed by AC20.
- **S45** — id 81, R71. The `matched` slot keeps only lines matching the scout's `## Matches` grammar,
  at most 2 KiB (PINNED) then `… <n> more`; a malformed section renders `not searched — the Matches section is
  malformed`. Observed by AC20.
- **S46** — id 71, R52. `grep_words` returns `({}, None)` without calling git when the stripped word list
  is empty, in every copy under its parity row; `gov_code.py where ""` exits 2. Observed by AC21.
- **S47** — id 72, R53. `show <bare name>` resolving to no key, with an extractor-`none` language listed or
  the record degraded, prints the floor's line and `where`'s hits. Observed by AC21.
- **S48** — id 39, R36. `derive_source_purpose` reads a non-Python header from
  `extract_comment_spans`, the span ending at `line - 1`. Observed by AC22.
- **S49** — id 79, R58. `extract_ctags_defs` writes each blob as `<blob>/<original basename>`, and a file
  ctags names no language for is listed under extractor `none`. Observed by AC22.
- **S50** — id 73, R54. The read hook takes at most 50 tracked files from a directory, nearest first,
  passes paths to the launcher on stdin, reads a pathless Grep as its working directory, and appends to
  the pushed list only the paths it emitted. Observed by AC23.
- **S51** — id 42, R67. One definition of a shell read, `derive_read_paths(command)` in
  `tools/runlog/extract.py` over `_derive_program` and `_derive_segment` (:479, :506), printed by a
  `runlog.py read-paths` verb this item adds, one path per line for the command on stdin. The hook's
  `annotations.py lookup --command` runs that verb as a subprocess found by its inline `resolve_kit_dir`
  (§8 F4), printing `shell reads — runlog not installed` where it does not resolve; the code replay's
  `measure_read_files` reaches it as `TOOL-dLinkedLibrary-16` reaches runlog's readers. Observed by AC23.
- **S52** — id 78, R57. `splice_region` raises `RegionError` naming the body line when a body line is a
  marker line for the call's marks, labelled or not, in every `region_py` copy. Observed by AC24.
- **S53** — id 75, R55. `drained` is derived per key after `carry_renames` maps period-start keys to
  their keys now. Observed by AC25.

## 3. Non-goals (OUT)

- The 11 minors that touch no code, kit file, map artifact or decision log: `TOOL-dLinkedLibrary-53`'s.
- The report's left-shift gates: each is a checker change outside this build's clauses.
- Rewriting a closed spec's prose: each item lands in code, a kit file, a record or a ledger answer.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-8` — `adopt_program.py` and its `split` plant, which S1 to S3 resize and re-point (ids 5, 24, 38)
- **consumes-from** `TOOL-dLinkedLibrary-1` — `decision_rubric.py` and its pointer row, which S3 exports from and S5 re-spells (ids 38, 19)
- **consumes-from** `TOOL-dLinkedLibrary-22` — `derive_decision_rows`, which S4 to S6 complete (ids 6, 19, 32)
- **consumes-from** `TOOL-dLinkedLibrary-25` — the S3 and S4 edits of `memory/DECISIONS.md`, the guide sentence and the `kind: note` refusal, which S7 to S9 and S29 restore or re-point (ids 7, 18, 28, 34)
- **consumes-from** `TOOL-dLinkedLibrary-11` — the deleted drift signal and `derive_block_anchor`, which S9 and S23 to S24 follow (ids 7, 69, 70)
- **consumes-from** `TOOL-dLinkedLibrary-107` — its stamp and empty-line skip, with which S24's banner skip composes in the one anchor rule (id 70)
- **consumes-from** `TOOL-dLinkedLibrary-23` — `adopt_instructions.py`, its capture, its paragraph key and its leg, which S10 to S17 and S35 harden (ids 9, 40, 63, 21, 60, 62, 61, 36, 47)
- **consumes-from** `TOOL-dLinkedLibrary-12` — `annotations.py`'s selftest plants, which S19 composes at run time (id 14)
- **consumes-from** `TOOL-dLinkedLibrary-17` — deviation record 171's route, which S20 reads (id 15)
- **consumes-from** `TOOL-dLinkedLibrary-4` — `check_resolve` and `derive_defined_ids`, which S21 and S22 re-point (ids 31, 68)
- **consumes-from** `TOOL-dLinkedLibrary-44` — `scan_comment_lines`, the population S22's citation cut reads (id 68)
- **consumes-from** `TOOL-dLinkedLibrary-5` — the `holds-now` and `reuse` names it adds to `LIBRARY_VIEWS`, which S26 carries into `memory.library-views` (id 52)
- **consumes-from** `TOOL-dLinkedLibrary-6` — `LIBRARY_VIEWS`, which S26 moves to the catalogue (id 52)
- **consumes-from** `TOOL-dLinkedLibrary-24` — `GOTCHA_KEYS`, `gate:` and `--observe`, which S28, S30 and S31 settle (ids 17, 25, 33)
- **consumes-from** `TOOL-dLinkedLibrary-7` — the legs and the read hook, which S32, S36 and S50 complete (ids 37, 48, 73)
- **consumes-from** `TOOL-dLinkedLibrary-9` — the two `record origin` legs, landed with the check leg's chunk, their dossier claim and their pin, budget and ceiling rows by that unit's S4, which S32 re-reads and S33 completes with the selftest leg's `WHOLE_RUN` row (ids 37, 45)
- **consumes-from** `TOOL-dLinkedLibrary-10` — the `retrofit progress selftest` leg and `drained`, which S34 completes and S53 defines (ids 46, 75)
- **consumes-from** `TOOL-dLinkedLibrary-19` — the dossier move's readers and `apply`, which S37 and S39 complete (ids 55, 66)
- **consumes-from** `TOOL-dLinkedLibrary-38` — the `<feature>.<n>` proposal names S39 keys its re-run on (id 66)
- **consumes-from** `TOOL-dLinkedLibrary-50` — `apply`'s `--build` and `--unit`, under which S39's re-run writes (id 66)
- **consumes-from** `TOOL-dLinkedLibrary-3` — the deletion of the three harness files, whose readers S40 and S41 drain (ids 44, 74)
- **consumes-from** `TOOL-dLinkedLibrary-2` — `house_index.py`, its conf keys and its slot, which S42 to S45 re-point (ids 29, 41, 54, 81)
- **consumes-from** `TOOL-dLinkedLibrary-14` — `grep_words` and `show`, which S46 and S47 guard (ids 71, 72)
- **consumes-from** `TOOL-dLinkedLibrary-15` — `derive_source_purpose`, which S48 re-points (id 39)
- **consumes-from** `TOOL-dLinkedLibrary-21` — `extract_ctags_defs`, whose temp names S49 fixes (id 79)
- **consumes-from** `TOOL-dLinkedLibrary-16` — `measure_read_files`, which S51 re-points (id 42)
- **consumes-from** `TOOL-dLinkedLibrary-18` — `splice_region` and its copies, which S52 guards (id 78)
- **consumes-from** external — the asks S6, S31 and S44 file in dOrderedCharter, dWitnessedBar and aScoutedSeam
- **hands-off** `TOOL-dLinkedLibrary-59` — S7's restoration and AC4, which unit 59's `log-diff` measures relative to unit 1's rotation (id 1 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — S39's re-run, S33 to S36's legs, S41's deletion, S44's key move and S52's `splice_region`, which unit 64 completes (ids 7, 9, 14, 19, 23, 33 of the spec audit of units 37 to 53)

## 4. Design

### Why two units

M6 admits two units only over disjoint write sets. Every item here writes a kit file, which moves that
kit's version constant, or the map's generated artifacts, or `memory/DECISIONS.md`; any two such items
share a path, so they are one unit. `TOOL-dLinkedLibrary-53`'s eleven items write none of those: its
paths are `.gitattributes`, `tools/dead-path-waivers.txt`, `WIRE-INTO-PROJECT.md`, one spec's §7 line, the
template high-water row and its own ledger, none of which this unit writes, and neither reads the other's
output.

### Evidence

- S1: with the four planted rows of unit 8 AC3, p_o 0.5 and p_e 0.25 give kappa 0.333, under the 0.8
  floor; S1's twenty give (0.9 − 0.25) / 0.75 = 0.867.
- S7: `memory/DECISIONS.md:6` reads "the file is never re-sorted and a landed row is never edited";
  `ROW_DUPLICATE_PIN="3"` at `.memory-tree.conf:693`.
- S37: `tools/codebase-map/gen_map.py@62dab4a8:121` and `tools/codebase-map/INVENTORY-DERIVATION.md:67`, :105 tell
  authors to write `## Shared seams` prose.
- S40, S41: `memory/project/encoding-posture-sites.txt`, the shrink-only ledger keyed by site path and
  arm, its rows for `tools/codebase-map/rank_harness.py` and `tools/codebase-map/replay-phrases.py`;
  `tools/codebase-map/kit.toml@420488cf:48`, :57.
- S51: `_derive_program` (`tools/runlog/extract.py@603ebe7d:479`) and `_derive_segment` (:506).

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`, `tools/memory-tree/decision_rubric.py`: S1 to S3
- `tools/memory-tree/row_grammar.py`, `memory/DECISIONS.md`, `.memory-tree.conf`: S4 to S8, S26, S27
- `tools/memory-tree/ANNOTATION-STYLE.template.md`, `memory/guides/ANNOTATION-STYLE.md`: S9
- `tools/playbook/adopt_instructions.py`, `help/adopting-instructions.md`: S10 to S17
- `tools/memory-tree/design_lib.py` (the `pin_hash_py` markers), `tools/lib/resolve-python.test.sh` (its `PARITY_ROWS` row): S17
- `tools/memory-tree/reuse_entries.py`: S18
- `tools/memory-tree/annotations.py`: S19 to S24, S51's `--command`
- `tools/memory-tree/library_views.py`, `tools/memory-tree/gen_build_index.py`: S26
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `.governance/policy.toml`, `.governance/policy.json`, `tools/memory-tree/.memory-tree.conf.example`: S26, S27, S44
- `tools/memory-tree/gotchas.py`, `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`, `memory/gotchas/INDEX.md`: S27 to S31, S42's `--leg-names`
- the declarations units 9 and 10 wrote in `tools/memory-tree/kit.toml`, and `tools/gate-legs.json`, rendered by `leg_factory.py --write`: S33, S34
- `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt`, `tools/run-gates/ceiling-evidence.txt`, `tools/run-gates/foreign-prefix.gov.test.sh`: S33 to S36
- `tools/codebase-map/gen_map.py`, `tools/codebase-map/INVENTORY-DERIVATION.md`, `memory/map/README.md`: S37, S38
- `tools/codebase-map/dossier_move.py`, `tools/codebase-map/house_index.py`: S39, S42 to S45
- `memory/project/encoding-posture-sites.txt`, `tools/codebase-map/kit.toml`, `tools/codebase-map/selftest.py`: S40, S41
- `memory/map/features/memory-tree-hygiene.md`, `memory/map/features/review-harnesses.md`, `memory/map/generated/MAP.md`, `memory/map/generated/inventories.json`, `memory/map/generated/symbols.json`: S33 to S36, S44, regenerated
- `tools/memory-tree/gov_code.py`, `tools/drift-audit/drift_report.py` (the `grep_words` copy): S46, S47
- `tools/memory-tree/code_enrich.py`, `tools/memory-tree/code_ctags.py`: S48, S49
- `tools/hooks/annotations-read.js`, `tools/runlog/extract.py`, `tools/runlog/runlog.py` (`read-paths`), `tools/workflows/replay_scorer.py`: S50, S51
- `tools/lib/region.py` and every `region_py` copy `TOOL-dLinkedLibrary-18` S6 placed: S52
- `tools/memory-tree/retrofit_progress.py`: S53
- `memory/builds/dOrderedCharter/BACKLOG.md`, `memory/builds/dWitnessedBar/BACKLOG.md`, `memory/builds/aScoutedSeam/BACKLOG.md`: one ask row each
- the kit version constants of memory-tree, playbook, codebase-map, drift-audit, hooks, runlog and workflows, with their markers

### Alternatives rejected

- **One unit per report item.** M4 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling (TOOL-aEvidencedLens-17)
  promotes every minor and folds none.

## 5. Production-readiness checklist

- security — S13 to S15 narrow what install captures; S45 caps agent text copied into a prompt; S52
  refuses a write that would leave an unreadable pair.
- perf / scale — S50 bounds the hook's argv; the rest change no complexity.
- error / empty / loading states — S23, S20 and S45 print a named line where an arm cannot run.
- observability — each refusal names its file, line or row.
- risks — S7 reverts bytes unit 25 moved; its AC compares the log to base, row by row.
- testing — AC1 to AC25 by fixture, plant and probe.
- migration — S7's restoration and S26, S27 and S44's key moves, each in its own commit.
- user docs — S9's guide, S10's help page, `memory/HYGIENE.md` for S27 and S31.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant split` runs, it prints
  `kappa 0.867 over 20 rows · pass`, both split rows read `split` and `Major` `no`, the `--ratify` listings match S2, and
  `grep -n "def read_labels\|def derive_settled_rows" decision_rubric.py` in `tools/memory-tree` prints both.
  Red when: the plant cannot reach the floor, or the router parses labels itself.
- **AC2** — When `python row_grammar.py --decisions` runs at this pass's tip, it prints
  `0 with no decides target`, the three edited rows each with a commit, and a planted row ending `· decides=feature.roles`
  yields that target.
  Red when: an edited row has no target, or a segment with another lead is read.
- **AC3** — When `grep -c "read_trailer_edges" row_grammar.py` runs in `tools/memory-tree`, it prints 1 or
  more, and the dOrderedCharter backlog holds the ask row.
  Red when: the trailer half keeps its own parse.
- **AC4** — When `git diff 5fede642 -- memory/DECISIONS.md` runs at this pass's tip, every changed line is
  an added line, `grep -n "^ROW_DUPLICATE_PIN" .memory-tree.conf` prints `3`, and the ledger records check
  27's lines for the five ids.
  Red when: a landed row is moved or edited relative to base.
- **AC5** — When `grep -n "annotation-resolve-legacy" memory/guides/ANNOTATION-STYLE.md` runs, it prints
  A1, and `grep -c "source_cited_ids_resolving_to_no_record" memory/guides/ANNOTATION-STYLE.md` prints 0.
  Red when: the guide names a deleted signal.
- **AC6** — When `python adopt_instructions.py --fixture --plant rule-drop` runs `--rule <key> drop`, it
  writes a `ruling` record; `--rule <key> discard` exits 2.
  Red when: the two spellings both pass, or `drop` is refused.
- **AC7** — When `--plant stale-copy`, `--plant ignored-file` and `--plant marker-body` run, the stale copy
  is re-wired with no pair, the ignored `.cursorrules` is refused by name, a body holding a region marker
  is refused naming its line, and `--check-render` stays green on the first.
  Red when: a stale copy or an untracked file is captured, or a marker-bearing body is written.
- **AC8** — When `--plant repeat-under-refuse` rules both `---` paragraphs, the pair drains to zero; each
  key ends with `derive_pin_hash`'s eight hex and an ordinal on the repeat.
  Red when: a repeated paragraph cannot be ruled.
- **AC9** — When `python reuse_entries.py --fixture --plant convention-part` runs, check 3 names the
  part with `D:conventions` absent and is silent with it.
  Red when: the staged probe cannot fail.
- **AC10** — When `git grep -n "gov:planted-word" -- tools` runs, it prints nothing; with record 171 planted
  in a scratch clone, `python annotations.py check` prints `span: not built — hybrid loses`.
  Red when: a tracked file spells a plant word, or the leg's arm set is undefined on `lose`.
- **AC11** — When `python annotations.py --fixture --plant citation-shapes` runs `check --only resolve`,
  a glob, a `<placeholder>`, a `:12` tail, a trailing period and a tracked directory each yield no finding,
  and an id defined only as a backlog row resolves.
  Red when: an ordinary citation shape reds, or the defined set differs from `corpus_ids`'.
- **AC12** — When `--plant no-remote` runs the budget arm in a repository with no remote, it prints
  `budget: unarmed —` and exits 0; `--plant banner-insert` adds a `# ----` block above and the rows keep
  their keys.
  Red when: a missing base grades every block or none silently, or a banner moves a key.
- **AC13** — When `python policy.py get memory.library-views` prints gov's value,
  `grep -c "LIBRARY_VIEWS" .memory-tree.conf` prints 0.
  Red when: the key stays in the conf.
- **AC14** — When `python policy.py get gotchas.fields` prints gov's value,
  `grep -c "GOTCHA_FIELDS" .memory-tree.conf` prints 0, `python -c` prints `GOTCHA_KEYS` holding `gate`, and a `kind: note` record
  is refused naming `kind: class` alone.
  Red when: a required field sits outside the admitted set, or the remedy names a retired prose arm.
- **AC15** — When `python gotchas.py --report` runs, it prints the `leg-named classes` line, every class it
  names carries `gate:` or reads `partly-gated`, and a planted class whose `gate:` leg's `tests` omits it
  reds `--check`.
  Red when: the population is not derived, or the two spellings disagree silently.
- **AC16** — When `python leg_factory.py --check` runs in `tools/run-gates`, it exits 0;
  `python -c "import json,sys; [print(r['name'], r.get('enforces')) for r in json.load(open(sys.argv[1], encoding='utf-8')) if r['name'] in sys.argv[2:]]" tools/gate-legs.json <leg>…`
  run at the root over S32's seven legs prints `['practice.one-fact']` for `annotations`,
  `['practice.derive']` for `record origin (stored origin against history)` and `['practice.verify']`
  for each of the five self-test legs; and for each leg of S33 to S36
  `grep -c "<leg>" tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt tools/run-gates/foreign-prefix.gov.test.sh`
  prints 1 or more per file.
  Red when: a leg is hand-written, carries an `enforces` other than its unit's, or owes a meta row.
- **AC17** — When `grep -n "Shared seams" tools/codebase-map/gen_map.py tools/codebase-map/INVENTORY-DERIVATION.md`
  runs, it prints no instruction to write that prose; an edited map README survives `gen_map.py --write`
  with the `authored` line.
  Red when: an instruction to write refused prose remains, or authored bytes are overwritten.
- **AC18** — When `python dossier_move.py --fixture --plant fail-third` fails the stub on its third
  `propose` and `apply` runs again, no proposal is filed twice.
  Red when: a re-run after a partial failure duplicates a proposal.
- **AC19** — When
  `grep -c "rank_harness\|replay-phrases" memory/project/encoding-posture-sites.txt tools/codebase-map/kit.toml` runs at this pass's tip, it prints 0 for each.
  Red when: a reader of a deleted file remains.
- **AC20** — When `grep -c "LEG_MANIFEST" house_index.py` runs in `tools/codebase-map`, it prints 0, and
  `python gotchas.py --leg-names` in `tools/memory-tree` prints the manifest's leg names;
  `python house_index.py --slot` over a 9 KiB (PINNED) `## Matches` section prints at most 2 KiB and `… <n> more`;
  and `python policy.py get reuse.house-index-dirs` prints a value.
  Red when: the index re-reads the manifest, copies agent text uncapped, or keeps conf keys.
- **AC21** — When `python gov_code.py where ""` runs, it exits 2; `show Run` over the `x.go` plant prints
  the floor's line and `where`'s hits.
  Red when: an empty word matches every line, or a bare name answers a false `none`.
- **AC22** — When `python code_enrich.py --fixture` reads a `#` line inside a heredoc above a function, it
  is no purpose; the ctags plant's `Makefile` rule is listed or its file is listed under `none`.
  Red when: a string reads as a header, or an extensionless file degrades silently.
- **AC23** — When the hook's fixture pipes a pathless Grep payload over a 200-file tree, the launcher call
  carries at most 50 paths on stdin and the pushed list holds only the emitted paths; `python -c` calls
  `derive_read_paths("git show HEAD:a.py")` and gets `a.py`, and `python runlog.py read-paths` given that
  command on stdin prints `a.py`.
  Red when: argv grows with the tree, or the two counters read reads two ways.
- **AC24** — When `splice_region` is called with a body holding the open marker line, it raises naming
  the body line, in the canonical and in each copy the parity discovery finds.
  Red when: a body can write its own marker.
- **AC25** — When `python retrofit_progress.py --fixture --plant rename` renames a file holding three rows,
  `drained` reads 0.
  Red when: a rename reads as a drain.

## 7. Gates

`policy check` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `annotations-read self-test` · `recall floor` · `recall floor arms` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `foreign-prefix parity (every self-test at three prefixes)` · `every held leg is budgeted, every budget row resolves` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `encoding posture (text IO names its encoding)` · `drift-audit selftest` · `playbook render selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `marker contracts` · `gotchas selftest` · `kit/dogfood doc parity` · `kit version markers` · `kit epoch (shipped bytes move, the version moves)` · `spawn-guard self-test` · `format-guard self-test` · `hook destinations self-test` · `pre-push run-log line` · `review-join self-test` · `run-gates run-log line` · `runlog selftest` · `scratch-guard self-test` · `straggler-guard arms` · `tier2-review self-test` · `transition-audit arms` · `unattended-build self-test` · `verifier fan-out self-test` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC10 AC11 AC12 · the `citation-shapes`, `no-remote` and `banner-insert` plants, the failing case staged by the rev-1 cut and ordinal key · none
New arm: tools/playbook/adopt_instructions.py · covers AC6 AC7 AC8 · the `rule-drop`, `stale-copy`, `ignored-file`, `marker-body` and `repeat-under-refuse` plants, the failing case a captured marker-bearing body · none
New arm: tools/memory-tree/marker-contract.test.sh · covers AC24 · the marker-bearing body case, the failing case a `splice_region` that writes it · none
New arm: tools/lib/resolve-python.test.sh · covers AC8 · the `pin_hash_py` `PARITY_ROWS` row, staged by one byte changed in `adopt_instructions.py`'s copy · that suite's assertion count, raised by the row

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How is the log's rule restored after unit 25's S3 and S4?** Options: (a) restore the moved and
  re-keyed rows to their base bytes and positions, record each by an appended note; (b) keep them with a
  deviation naming the lifted rule. (b) needs an owner grant this run does not hold (veto 2). RESOLVED
  (agent, 2026-10-26, delegated): (a), rung 3, the one survivor. widens: none · relaxes: none
- **F3 — Where do `LIBRARY_VIEWS`, `GOTCHA_FIELDS` and the two house-index keys live?** Options: (a)
  catalogue keys read through `read_policy_value`; (b) conf keys, red under `policy check`'s shrink-only
  legacy list. (b) fails that leg (veto 1). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  report's sound fix. widens: none · relaxes: none
- **F4 — How do S17, S42 and S51 reach another kit's code, when a kit imports no sibling kit
  (TOOL-dGroundRules-1 §4)?** Options: (a) S17 carries `derive_pin_hash` inline under a `PARITY_ROWS`
  row, the rule's own path for shared code, and S42 and S51 run a verb this unit adds to the owning
  module, `gotchas.py --leg-names` and `runlog.py read-paths`, as subprocesses; (b) declared
  `requires_if` rows on the playbook, codebase-map and memory-tree descriptors, as
  `tools/memory-tree/kit.toml@d1b28e15:8` declares its own, keeping the in-process reads; (c) asks to the owning
  builds for the verbs. Both modules are this build's to edit, so (c) asks for nothing; (b) keeps an
  import the rule admits only as a graded declaration, where a verb needs none. RESOLVED (agent,
  2026-10-28, delegated): (a), rung 1 for S17, TOOL-dGroundRules-1 §4's inline carry, and rung 3 for
  S42 and S51, the option needing no admitted edge. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, 42
  MEDIUM and 11 LOW findings batched, split by write set from `TOOL-dLinkedLibrary-53`.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-59, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-10-28 · §2 S10 to S12, S17, S32 to S35, S42, S51 · §3 Edges · §4 Files touched · §6
  AC16, AC20, AC23 · §7 arm line · §8 F4 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 80, 81 and 82: the `Ruling` set is
  closed by the factory's per-kind `ruling` row and `read_record`'s refusal the door runs, not by
  TOOL-dTotalRecall-1's check, which reads no value; the legs of units 7, 9, 10 and 23 are declared at those units' passes with the `enforces` S32
  names and AC16 reads; and S17, S42 and S51 reach other kits by an inline parity copy and two
  subprocess verbs.
- rev-4 · 2026-12-03 · §2 S40 · §4 Evidence · §6 AC16 · §7 · the leg line names `spawn-guard self-test` for `agent-cap self-test`, the leg TOOL-dBoundRoles-25 renamed when it retired `agent-cap.js`, and that leg's guard `tools/workflows/replay_scorer.py` is met; the encoding-posture rows are cited by their ledger keys, not by line; AC16's probe passes the manifest path as an argument, not inside the `-c` text, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-5 · 2026-12-06 · §2 S25 · §3 Edges · §4 Files touched · §6 AC13 · D2: S25 is retired as moved to
  TOOL-dLinkedLibrary-5's S3, AC13 drops its bare-slug probe, and the edge from unit 5 and the
  `library_views.py` line name S26 alone; no other item renumbered, by the brief
  2026-12-06-prompt-TOOL-dLinkedLibrary-5-divergence-brief.
- rev-6 · 2026-12-07 · §3 Edges · the Edges block gains the bullet mirroring TOOL-dLinkedLibrary-107;
  no S-item moved, their re-alignment owed when this unit is next, by the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief, item E3.
- rev-7 · 2026-12-07 · §3 Edges · the edge from TOOL-dLinkedLibrary-107 names its stamp and empty-line
  skip alone: that unit no longer puts the `budget` arm on the bar, so S23 reads no bar case from it;
  no S-item moved, by TOOL-dLinkedLibrary-107's rev-3 and the brief
  2026-12-07-prompt-TOOL-dLinkedLibrary-107-divergence-brief, item R1 · section 7 · the leg line gains
  `annotations-read self-test`, the leg unit 7 landed, whose guard names `tools/memory-tree/annotations.py`, by
  the main loop.
- rev-8 · 2026-12-08 · section 2 S33 · section 3 Edges · S33 no longer lands TOOL-dLinkedLibrary-9's
  dossier claim, check-leg chunk or pin, budget and ceiling rows, which that unit's S4 now lands
  (its rev-6, section 8 F5), and keeps the selftest leg's `WHOLE_RUN` row; the edge from unit 9 says
  so; by TOOL-dLinkedLibrary-9's rev-6 and the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief,
  items D1 and D3. S32's sentence that S33 edits those declarations, and the S33 cites on the
  `tools/memory-tree/kit.toml` and dossier lines of section 4 Files touched, are owed to this unit's
  next revision.

## 10. Reuse audit

Every item extends the seam its finding names: `derive_kappa`'s module, `derive_decision_rows`,
`read_trailer_edges`, `corpus_ids.walk` through `gotchas.load_defined_ids` (`tools/memory-tree/gotchas.py@61e3431e:162`),
`derive_pin_hash`, `resolve_compare_base` (`tools/lib/compare_base.py@59e9c1c8:16`), `carry_renames`, the leg
factory, `read_policy_value`, `load_leg_names` (`tools/memory-tree/gotchas.py@61e3431e:191`), `extract_comment_spans`,
`_derive_program` and `_derive_segment` (`tools/runlog/extract.py@603ebe7d:479`, :506) and `splice_region`; no item
mints a second implementation of any. `python tools/codebase-map/reuse_lookup.py "read the paths a shell
command reads"` ranked `read`, `read_text`, `read_conf` and `read_journal`, none a shell-read classifier,
so no existing seam fits S51's function beyond runlog's segment classifier it extends.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=cmd:230af71158e8:5e31f5cf5144 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-52

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@9c57b71e35d8 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:6be40e078100:5e31f5cf5144 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-52

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-1-prompt-writer.md]
