**Serves:** log TOOL-dLinkedLibrary-57
**Caused-by:** TOOL-dLinkedLibrary-57

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-57

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-57 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-1-prompt-writer.md role-sha=05124eca6a8e task-sha=dc13e638f7a3 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-57`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:2148b790930e class=claimed -->

Revise unit 57 to rev-3 per the brief's B1 and B2, or retire it; which population and outcome set frame that job?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:b851b9a49ab0 class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-57`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-57.md` (rev-2) to rev-3 at the run
branch's head `51efd6fa8`, so its build pass builds only the gap still open, or retire the unit if none is. The status
stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
- **B1 — what unit 42 already built.** At `51efd6fa8`, `tools/govkit/steps/retire_reuse_lookup.py#cmd_up` re-points
  only a `MAP_CLI` naming the lookup and leaves a blank or foreign value byte for byte, and
  `tools/govkit/steps/retire_reuse_lookup.py#cmd_witness` (TOOL-dLinkedLibrary-42, `74a38311b`) reds a
  `MAP_CLI` naming the lookup and a `MAP_CLI` naming a missing `house_index.py`. A main-loop probe at `51efd6fa8`,
  over scratch targets holding `codebase-map/map_lib.py` at the root where
  `tools/govkit/upgrade_steps.py#resolve_kit_dir` probes, observed AC1, AC2 and AC3 as written: all three hold. S3
  is built, and S2's first two table rows hold through the current-value read alone.
- **B2 — the gap still open.** S1 is unbuilt: the witness never reads the before-image, and its own docstring
  says so ("nor the value the before-image recorded"). S2's third row is the one behaviour only S1 gives: a
  foreign `MAP_CLI` hand-edited after `up` to another foreign value, such as `other/cli.py` to
  `other/cli2.py`, passes the witness at `51efd6fa8` and should exit 1 naming the value. No criterion stages it.
- Narrow section 1, section 2, section 6 and section 7 to B2: restate S3 and AC1 to AC3 as built by
  TOOL-dLinkedLibrary-42, keep them as regression observations, and give S1 and S2's third row a criterion whose
  failing case the code at `51efd6fa8` stages, the foreign-to-foreign edit above. Settle as a fork under the delegated
  mandate whether that behaviour earns a build at all, given units 69, 70 and 74 re-point and complete this
  witness; check their Edges and mirror any change.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in
  section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1, B2 and this brief in the section 9 rev-3 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
- Unit 57 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-57` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-rev3-brief.md@dc6615696ea5 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 57, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-57.md@9a5ed1675cd2 class=claimed -->

```
# TOOL-dLinkedLibrary-57 — the reuse-lookup step's witness keyed on the `MAP_CLI` value its before-image recorded

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 26 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-build-TOOL-dLinkedLibrary-57-deviation-571.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-57-deviation-571.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 4 at HIGH**, report item **H2**. Id 29 shares the item and is its own unit,
`TOOL-dLinkedLibrary-58`.

`TOOL-dLinkedLibrary-42` S2 tightens the `codebase-map/retire-reuse-lookup` step's witness to exit 0 only
when `house_index.py` exists and `MAP_CLI` names it. The step lives in `tools/codebase-map/kit.toml`
(`TOOL-dLinkedLibrary-3` S6), a kit that requires only `memory-tree` (:7). `MAP_CLI` is the unattended
kit's key, and its shipped example reads `MAP_CLI=""` (`tools/unattended/.unattended.conf.example:202`),
while `up` re-points only a `MAP_CLI` that names the lookup. So a codebase-map adopter with a blank
`MAP_CLI` gets a witness that exits 1 on every update, and the step fails or repeats for ever.

This unit keys the witness on the `MAP_CLI` value the step's before-image recorded: unit 3's witness
where that value named no lookup, unit 42's where it named the lookup. It repairs `TOOL-dLinkedLibrary-42`
and builds one step after it (order 26).

## 2. Scope (IN)

- **S1** — The recorded value. `retire_reuse_lookup.py up` (`tools/govkit/steps/retire_reuse_lookup.py`,
  `TOOL-dLinkedLibrary-3` S6) reads `MAP_CLI` from the `.unattended.conf` bytes its before-image keeps
  (TOOL-dSafePassage-1 §4, `.governance/steps/<entry>/<slug>.before.json`), the last `MAP_CLI=` line
  winning, a value in double quotes or bare. Observed by AC1.
- **S2** — The witness table, `witness` reading the value S1 reads from the image and the target's
  `MAP_CLI` now:

  | `MAP_CLI` in the before-image | `witness` exits 0 when |
  |---|---|
  | blank, or no `MAP_CLI=` line | both lookup files are absent and `MAP_CLI` names no lookup |
  | names the lookup | both files are absent, `{prefix}/codebase-map/house_index.py` exists, and `MAP_CLI` names it |
  | names any other file | both files are absent and `MAP_CLI` is unchanged |

  Any other state exits 1 naming the file or the value. Observed by AC1, AC2 and AC3.
- **S3** — `up` keeps 42's re-point: it rewrites only a `MAP_CLI` naming the lookup, and leaves a blank
  or foreign value byte for byte. Observed by AC1 and AC3.

## 3. Non-goals (OUT)

- A target holding no `.unattended.conf` at all: `TOOL-dLinkedLibrary-58`'s (id 29), the same table's
  absent-file row.
- Which file `MAP_CLI` names in gov's own conf: `TOOL-dLinkedLibrary-42` S1, unchanged.
- `down`: it restores the before-image as TOOL-dSafePassage-1 §4 states, unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-42` — S2's re-point of `MAP_CLI` and its tightened `witness`, which S2 keys on the before-image (id 4)
- **consumes-from** `TOOL-dLinkedLibrary-3` — `retire_reuse_lookup.py` and its before-image, which S1 reads (id 4)
- **hands-off** `TOOL-dLinkedLibrary-69` — S1's read of `MAP_CLI` and S2's witness table, which unit 69 re-points onto `read_map_cli` (id 19 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-70` — S3's re-point rule for `up`, which unit 70 tests through `read_map_cli` and widens to every spelling (id 35 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — the before-image read and the witness, which unit 74 completes (ids 13, 36 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/codebase-map/kit.toml@420488cf:7`: `requires = ["memory-tree"]`; `tools/unattended/kit.toml@852e460c:12` requires
  memory-tree, review-harness, settings-merge and kickoff-manifest, so the map installs without the
  unattended kit.
- `tools/unattended/.unattended.conf.example:202`: `MAP_CLI=""`.
- TOOL-dSafePassage-1 §4 "The before-image": every path an up will write or remove, with its bytes,
  base64, `null` for absent; an existing image is never overwritten.

### Rollout

Order 26 beside `TOOL-dLinkedLibrary-58` and `TOOL-dLinkedLibrary-40`. This unit and unit 58 both write
`retire_reuse_lookup.py`, so `doc.build-method#m6-passes-commits-parallelism`'s clause 1 sequences the two passes; each owns its own rows
of S2's table and neither reads the other's output.

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S1 to S3

### Alternatives rejected

- **The witness reads the target's `MAP_CLI` alone.** A blank value after `up` cannot tell an adopter
  that never declared the map from one whose re-point was undone; the image records which it was.
- **`up` writes `MAP_CLI` for every map adopter.** It declares the unattended kit's key in a tree that
  may not hold that kit, a write surface the step's `surfaces` line does not price.

## 5. Production-readiness checklist

- security — the witness reads; `up`'s write set is 42's, unchanged.
- perf / scale — one more read of a file the image already holds.
- error / empty / loading states — an image that does not parse exits 1 naming it.
- observability — each non-zero witness names the row of S2 it failed and the value it read.
- risks — an operator who hand-edits `MAP_CLI` after `up` gets a witness that names the edit.
- testing — AC1 to AC3 over scratch targets.
- migration — S2 is the step's own migration contract.
- user docs — none under `help/`: the step program's docstring states the table.

## 6. Acceptance criteria

- **AC1** — When `python retire_reuse_lookup.py up <target>` runs over a scratch target
  under `%TEMP%/rl57a` holding both lookup files, `house_index.py` and a `.unattended.conf` reading
  `MAP_CLI=""`, then `witness <target>`, the witness exits 0 and `MAP_CLI=""` is unchanged.
  Red when: a blank `MAP_CLI` fails the witness.
- **AC2** — When the target under `%TEMP%/rl57b` holds a `MAP_CLI` line naming the map kit's
  `reuse_lookup.py` by its repository path, `up` re-points it to `house_index.py` and `witness` exits 0; with `house_index.py` then removed, `witness`
  exits 1 naming it.
  Red when: the lookup-naming row passes over a `MAP_CLI` that names nothing.
- **AC3** — When the target under `%TEMP%/rl57c` holds a `MAP_CLI` line naming another kit's `cli.py`
  under `tools/other`, `up` leaves it and
  `witness` exits 0; with `MAP_CLI` hand-edited back to the lookup after `up`, `witness` exits 1 naming
  the value.
  Red when: a foreign value is rewritten, or a re-named lookup passes.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: the step program has no test home at base, since `tools/govkit/steps/` is absent until
unit 3 and TOOL-dSafePassage-1 land, so AC1 to AC3 are this pass's probes over scratch targets.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 4 (HIGH, item
  H2).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-69, TOOL-dLinkedLibrary-70, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.

## 10. Reuse audit

The seam extended is TOOL-dSafePassage-1's before-image, which every step's `up` writes and which already
holds `.unattended.conf`'s prior bytes; the witness reads it rather than adding a record. `python
tools/codebase-map/reuse_lookup.py "find which kit directory an installed file lives in"` ranked
`resolve_kit_dir`, `kit_rel` and `kit_dir`; the witness tests a repo-relative conf value with a file test,
so none is the seam here, and no existing seam fits beyond the image and the step being repaired.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
```

### task:reuse

<!-- gov:fact key=cmd:16da3973568e:a5f3a26b45cd class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-57

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@c8613c942140 class=claimed -->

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

<!-- gov:fact key=cmd:0928cbfc2e94:a5f3a26b45cd class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-57

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-57-1-prompt-writer.md]
