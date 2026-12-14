**Serves:** log TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-116

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-116 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-5-prompt-writer.md role-sha=05124eca6a8e task-sha=4f8a9c585691 -->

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
- unit: TOOL-dLinkedLibrary-102 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-5-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-116`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:aab1fa28f644 class=claimed -->

Revise unit 116's spec to rev-4: re-decide S8 and AC7 now that the ci-census plant outgrew a pass, decide how the build closes the adopt program selftest leg's projected ceiling breach, and re-state AC8's sentinel

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:230e8818bf18 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-102 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-116`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` (rev-3) to rev-4 at the run
branch's head, so a builder can build it as written. Its builder handed the unit back from run `wf_ebc4078c-f3d`
because S8 and AC7 cannot be carried out inside a pass. It committed nothing. The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
- **R1 — S8's reading cannot be taken in a pass.** AC7's cost line, about ten minutes PINNED to unit 47's 557.1 s,
  no longer holds:
  - The `ci-census` plant of `tools/memory-tree/adopt_program.py#PLANTS` now builds 51 scratch trees, one per case
    of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS`, `FX_CI_APPLIED_BLOCKS`, `FX_CI_BOM_TREES` and
    `FX_CI_BREAK_TREES` (DERIVED, the builder's in-process count at `e8319f496`). Each runs one `adopt census`, about
    44 s a tree on node a under `python3` 3.15 (PINNED, its return), after about 200 s of setup. The builder stopped
    it at 330.7 s with 9 of 51 trees done, so the plant projects to about 40 minutes.
  - The unit 47 reading of that plant was 79.1 s over `b0836ca38` (PINNED, the row at base). The growth is this
    build's own: units 86 to 102 added the ci-census cases (DERIVED, `git log b0836ca38..e8319f496 --
    tools/memory-tree/adopt_program.py`).
  - No command a pass runs may pass 600000 ms, so a pass cannot take the plant's reading.
  - The other eight plants read, one at a time under `python3` on node a over `e8319f496` (PINNED, the builder's
    return): census 49.4 s, practices 73.2 s, split 26.6 s, floor 18.2 s, decline 33.3 s, trailers 7.9 s,
    reconstruct 73.7 s, origin 29.4 s; they sum to 311.7 s.
  Re-decide S8 and AC7. The builder named three directions: who takes the reading (the main loop or an owner-run
  command rather than a pass), how `ci-census` is priced (for example its per-tree rate over a stated tree count, as
  an ESTIMATE), or the scope. Each option says who takes each reading, when relative to the close's bar, and what AC7
  observes.
- **R2 — the leg's own ceiling.** The projected leg cost, about 40 minutes for `ci-census` plus 311.7 s for the rest,
  is above the `adopt program selftest` leg's ceiling of 1672 s (PINNED, `tools/gate-legs.json`). The close's bar is
  then likely to time that leg out whatever the budget row says, and that red is this build's own. Decide how this
  build closes it: in this unit (the plant's cost, or the ceiling, with `tools/gate-legs.json` joining Files
  touched), in a new unit of this build, or as an owner ask. A pick that relaxes a gate's ceiling says so on its
  `relaxes:` line; a pick the delegated mandate cannot make is held as an ask, not resolved.
- **R3 — AC8's sentinel.** The builder reports that AC8 cannot hold literally: "no `--out` directory exists
  afterwards" and "a sentinel directory where `../../x` resolves is intact" conflict, since that resolved path lies
  under `--out`. Its plant keeps the sentinel at the fixture's `<top>/x`. Re-state AC8 so both halves can hold.
- **R4 — keep the built work reusable.** Everything but S8 is built and probed green, saved at
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip-pass5.patch` (1002 lines, `git apply
  --check` clean at `e8319f496`). Leave S1 to S7, S9 and S10 unchanged unless R1, R2 or R3 forces an edit, and name
  any edit in the rev-4 line.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-4 line, and name every file the picks add to Files touched:
  the main loop widens the dispatch from that list.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
- Unit 116 is at rev-4, and its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-116` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above. Run no `adopt_program.py` plant.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md@4ae5fee2f704 class=claimed -->

```
- Code. A builder runs after this.
- Any spec but unit 116. Name any mirror the revision moves, and any new unit a pick calls for, in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md@eb015e7a8ae7 class=decided -->

```
# TOOL-dLinkedLibrary-116 — round 1's mediums and low: one scout-record grade, a writer that resolves, a re-read budget row, a contained bench removal

**Status:** INPROGRESS · rev-3 · 2026-12-14 · node a · Tier-2 · base 3ebf5bc6 · streams tooling · order 3 · ratified 2026-12-14

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-4-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev2-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev3-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev3-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev4-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-116-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Close the four minor findings of the closing diff review's round 1,
`memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md`:
M1 (id 2), M2 (id 3), M3 (id 5) and L1 (id 1). Each closes by a mechanism where one exists. The
`reuse-probed` item and the reuse slot read one grade of a scout record. The record-kinds leg reds a
row whose writer program is not in the tree. The `adopt program selftest` budget row is re-declared
from one reading. The bench refuses a case field that could steer its tree removal. The removal's
bug class is catalogued.

## 2. Scope (IN)

- **S1** — One grade of a scout record. `tools/codebase-map/house_index.py` gains
  `derive_scout_grade(root, rel, sha)`. It returns a state, a reason and the record's seam lines. The
  state is one of four: `matched`, `searched`, `stale` and `not-searched`. The rules sit in section 4,
  "The grade". `render_slot` renders from it and keeps every line it prints today: a `stale` record
  still prints `not searched — <why> · <record>`. `measure_index_staleness` returns whether the sha
  resolves as well as why it is stale. The grade then reads an index naming no commit as
  `not-searched` without matching on text. Observed by AC1 and AC2.
- **S2** — The grade as a verb, `house_index.py --graded-scouts <slug>`. It prints one
  `<record> TAB <ids> TAB <state> TAB <why>` row per row of `gen_build_index.py --reuse-scouts <slug>`,
  in that reader's order, and exits 0. Where the reader does not resolve, or refuses, it exits 2 and
  names why on stderr. The module docstring's usage block names the verb. Observed by AC1.
- **S3** — `reuse-probed` reads the grade. In `tools/unattended/unattended.sh`, the item's third arm runs
  `"$_rs_py" -B "$ROOT/$MAP_CLI" --graded-scouts "$slug"` under the same 60-second `run_bounded` bound
  (PINNED, the arm's `RB_BOUND=60` at base). It stops calling `resolve_index_generator`, and the awk
  counts a row only where its third field is `matched`, `searched` or `stale` (section 8 F1). MET
  prints `<n> reuse scout record(s) name <k> of <m> unit(s)` over the counted rows. UNMET keeps
  `no reuse scout record names a unit of build <slug> (<m> unit(s))` and, where rows went uncounted,
  adds `; <j> record(s) name one and read no house index`. A non-zero exit from the verb is UNMET
  naming its exit and stderr, as the generator's is today. Observed by AC3.
- **S4** — The suite's `reuse-probed` block in `tools/unattended/unattended.test.sh` changes its stub.
  The stub at `MAP_CLI` becomes a Python script answering `--graded-scouts`, and the block writes no
  generator stub at the resolver's path. Case 2 has the stub print three rows: `matched` and
  `stale` for unit 1, and `not-searched` for unit 2. The case asserts
  `2 reuse scout record(s) name 1 of 2 unit(s)`. Case 3 prints only the `not-searched` row and asserts
  UNMET. The block makes no more `_rp_close` calls than it does today, so the shard's budget row does
  not move. Observed by AC3.
- **S5** — The definition is aligned in four places. The `reuse-probed` row of
  `tools/unattended/PROTOCOL.template.md` and its render `memory/guides/UNATTENDED-PROTOCOL.md` say the item
  counts a record graded `matched`, `searched` or `stale` by `house_index.py --graded-scouts`, the
  grade the slot renders. A record with no `## Matches` section, no `**Index:**` line, or an index
  naming no commit here does not count. The same holds for the `MAP_CLI` sentence of
  `tools/unattended/README.md` and the close bullet of `help/reuse.md`. Observed by AC4.
- **S6** — The row kind `reuse-lookups` is retired. Its `[[record-kind]]` row in
  `tools/memory-tree/record-kinds.toml` is deleted, and its writer `reuse_lookup.py` no longer ships.
  `record_kinds.py --write` re-renders the `gen:record-kinds` region of
  `tools/memory-tree/HYGIENE.template.md`, and `memory/HYGIENE.md` carries the same region bytes. The
  row's `schema.fields` is empty, so it holds no member of the step gate's `record-kind-schema` class,
  and no `[[retired]]` row is owed. The row's home, the untracked pocket `<git-common-dir>/codebase-map/`,
  is not touched by the pass (section 8 F4). It stays live until this build lands, so with the row
  deleted, `tools/memory-tree/record_kinds.py#check_pockets` reds `pocket codebase-map` on any node
  whose common dir holds it. The owner disposes of each node's pocket as an owner write, by section 4,
  "Migration": node a's at this build's close, before the close's bar, and each other node's after it
  pulls the landing. The two
  rows of `memory/project/dead-path-waivers.txt` that key the deleted lines are deleted with them: the
  `{prefix}/memory-tree/record-kinds.toml` row keying `writer = "reuse_lookup.py"` and the
  `{prefix}/memory-tree/HYGIENE.template.md` row keying the region's `reuse-lookups` line (lines 72 and
  73, PINNED, that file at `0af9a4e79`). Observed by AC5 and AC11.
  **Readers:** by name: `tools/memory-tree/record-kinds.toml`, the row itself;
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md`, each its region row;
  `memory/project/dead-path-waivers.txt`, the two waiver rows above, which
  `tools/check-dead-paths.sh` reads as stale waivers once their lines are gone;
  `tools/unattended/unattended.test.sh`, whose `reuse-probed` case 3 plants `codebase-map/lookups.jsonl`
  in its scratch repository's own common dir and reads no node's pocket, so it is unaffected.
  by value: `tools/memory-tree/record_kinds.py`, whose `--write` region counts the rows on its kinds
  line, and whose `tools/memory-tree/record_kinds.py#read_kind_schema_members` reads no member of this
  row; `tools/memory-tree/record_kinds.py#check_pockets`, which matches each entry of the common dir
  against the rows' `<git-common-dir>/` homes on the first segment, and which `reuse-lookups` alone
  homes for `codebase-map` (PINNED, `tools/memory-tree/record-kinds.toml` at `0af9a4e79`).
- **S7** — The writer-resolves arm joins the `record-kinds` leg. A new function,
  `check_writer_programs(rows, root, tool_rel)` in `tools/memory-tree/record_kinds.py`, is called from
  `check_record_kinds`. It reads each row's `writer` cell and skips `hand`. A
  `generator:<path>` cell must resolve through `resolve_prefix` to a tracked file. For any other
  cell, the first word is the program. Where it ends `.py`, `.js` or `.sh`, its basename must be the
  basename of a tracked file. A miss reds the row and names the program. The module docstring's
  "WHAT IT DOES NOT CHECK" paragraph says the arm resolves the program and still never runs it. A
  `writer-gone` plant joins `PLANTS` and `run_selftest`'s want table. Observed by AC5 and AC6.
- **S8** — The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` is re-declared
  from one reading. Each plant of `tools/memory-tree/adopt_program.py@0282fe3a1:1061` runs once, one at a time,
  by `python tools/memory-tree/adopt_program.py --fixture --plant <plant>`, on the pass's node over
  its base. The budget is the sum of those seconds, times 1.5, rounded up and floored at 60 (PINNED,
  the file's header rule). The row's text is rewritten whole as one ESTIMATE naming each plant's
  seconds, the node, the date and the base. That replaces the unit 47 reading and the proxies units 71
  and 72 stacked onto it. No stale-row check joins the budget leg (section 8 F2). Observed by AC7.
- **S9** — The bench validates the fields it builds paths from. `read_cases` checks each case's
  `slug`, `short` and `repo` as one plain path segment, matching `[A-Za-z0-9][A-Za-z0-9._-]*` whole.
  `run_bench` exits 2 naming the case id and the field before any clone is checked or any tree is
  built. Before its `shutil.rmtree`, a new `check_inside(path, top)` checks that the resolved build
  folder sits strictly under the resolved `memory/builds` of the bench tree. Where it does not,
  `run_bench` exits 2 naming the path and leaves the tree as it was. The bench paragraph of `help/reuse.md`
  states the refusal. Observed by AC8 and AC10.
- **S10** — The bug class `tree-removal-path-from-an-unvalidated-input` gets its catalogue entry,
  `memory/gotchas/tree-removal-path-from-an-unvalidated-input.md`. It is a `kind: class` record in
  the front matter and sections checks 17 to 19 of `tools/memory-tree/gotchas.py` grade. Its `from:`
  is `2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1#L1`, and its body anchors
  `tools/codebase-map/house_index.py`. It names no `gate:`, because the bench arm covers this
  instance and not the class. `memory/gotchas/INDEX.md` is re-rendered by `gotchas.py --write`.
  Observed by AC9.

## 3. Non-goals (OUT)

- No stale-row arm in `run-selftests.sh --check` (section 8 F2). The class stays a checklist class,
  `memory/gotchas/budget-row-not-remeasured-after-added-arms.md`.
- No re-reading of any budget row but `adopt program selftest`. In particular, the unattended shard
  rows stay as they are, since S4 adds no driver call.
- No change to `gen_build_index.py --reuse-scouts`, its row grammar or its order.
- No change to the slot's three printed states, `reuse.delivery`, or `handoff.py`'s call of `--slot`.
- No slug grammar from `.governance/policy.toml` in the bench. Its cases name other repositories, and
  their slug grammars are not this repository's (section 4, "Alternatives rejected").
- No edit to the CLOSED specs of units 2 and 3. Their S4 wording is superseded by this unit's S3 and
  S5, not rewritten.
- No retrofit of this build's four scout records. They carry no `**Index:**` line, and that is
  exactly what S3 now reports.

### Edges

- **consumes-from** external — `gen_build_index.py --reuse-scouts`, the scout-record row reader units 2
  and 3 landed. S2 reads it unchanged, and without it the verb exits 2.
- **hands-off** external — the main loop's close of this build. `reuse-probed` will read UNMET over this
  build's four scout records, which carry no `**Index:**` line (DERIVED, `--reuse-scouts dLinkedLibrary`
  at `0305f1b7e`). The close dispatches a reuse scout for a unit, or overrides the item with its reason.
- **hands-off** external — the main loop's close of this build, again. Before the close's bar on node a,
  it asks `python tools/roles/handoff.py owner-question --kind owner-write` for the disposal of node a's
  pocket (section 4, "Migration"), and runs the bar only once AC11's close half holds.

## 4. Design

### The grade

`derive_scout_grade(root, rel, sha)` reads the record once. Its checks run in this order, and the
first one that decides is the answer:

| order | condition | state | why |
|---|---|---|---|
| 1 | `read_matches` is None | `not-searched` | the record has no Matches section |
| 2 | sha is `-` | `not-searched` | the record carries no `**Index:**` line |
| 3 | sha names no commit here | `not-searched` | the index was rendered at `<sha>`, which names no commit here |
| 4 | Matches is `none` | `searched`, else `stale` | stale: the index was rendered at `<sha>`, and files under the dossier and entry homes or the map's symbols changed since |
| 5 | Matches holds `- ` lines | `matched`, else `stale` | as row 4 |
| 6 | otherwise | `not-searched` | the record's Matches section holds neither match lines nor none |

Today the slot checks staleness before the Matches body. Here, staleness grades only a record that
would otherwise count. As a result, a stale record whose Matches section holds neither form now prints
that reason rather than the stale one. That is the one printed change. The fixture covers no such
record today (`tools/codebase-map/house_index.py@4b1778189:632`, records 1 to 5).

`render_slot` maps the states to its current lines. `matched` prints its header and capped seam lines,
`searched` prints `searched — no match`, and `stale` and `not-searched` print `not searched — <why>`.
`--graded-scouts` prints every row the reader gives, `<why>` left empty for `matched` and `searched`.
The verb is parsed after the repository root is found, beside `--slot`, in
`tools/codebase-map/house_index.py#main`.

### Why the item counts `stale` (section 8 F1)

`measure_index_staleness` compares the record's index sha with HEAD over the dossier homes and
`symbols.json`, and `symbols.json` moves with almost every code commit. Read at a build's close, a
record written before the build's code is nearly always stale. The DoD item asks whether a scout read
an index. That is a fact a later commit cannot undo. The slot asks whether the advice is current, so it
keeps treating `stale` as not searched. Both read one grade, and each takes its own question's answer
from it.

### The writer-resolves arm

Run over the tree at `0305f1b7e`, the predicate grades 58 of the 68 rows. Ten rows are `hand`, and
one row misses: `reuse-lookups`, naming `reuse_lookup.py` (PINNED, a probe on 2026-12-14). The same
probe over the tree at `0af9a4e79` gives the same 58, 10 and one miss (PINNED, re-run 2026-12-14). The
`record-kinds` leg is an `[[exempt_leg]]` of `tools/govkit/registry.toml`, "no adopter install holds"
its registry, so the arm grades gov's tree alone and cannot red an adopter missing a kit. A basename
that matches a tracked file anywhere passes. This is recall-biased by design: the cell names a program,
not a path.

### Inventory

| name | kind | where |
|---|---|---|
| `derive_scout_grade` | function | `tools/codebase-map/house_index.py` |
| `--graded-scouts` | CLI verb | `tools/codebase-map/house_index.py` |
| `check_inside` | function | `tools/codebase-map/house_index.py` |
| `check_writer_programs` | function | `tools/memory-tree/record_kinds.py` |
| `writer-gone` | fixture plant | `tools/memory-tree/record_kinds.py#PLANTS` |
| `tree-removal-path-from-an-unvalidated-input` | bug class | `memory/gotchas/` |

Each function name was graded by `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, and
each answered OK. `grade_scout_record` and `assert_inside` were refused, since `grade` and `assert` are not
declared verbs, and were renamed. The flag, the plant and the class slug sit in no declared cell.

### Migration

No tracked data moves. The tracked change, the row and its two waiver rows deleted (S6), is undone by
reverting the pass's commit. The retired row's home, the pocket `<git-common-dir>/codebase-map/`, is
untracked and node-local. It holds `lookups.jsonl`, the query log of the retired lookup. On the run
branch no tracked program writes or reads it, but `tools/codebase-map/reuse_lookup.py` is still
tracked on `main`, so a session on a node's `main` checkout writes the pocket until this build lands
(the rev-3 brief, R1). The pass leaves the pocket where it is (section 8 F4).

The owner disposes of it, once per node, as an owner write, because a pass cannot: the hook
`tools/hooks/scratch-guard.js` admits a command's writes under the node's scratch roots alone, and a
backup there can be cleared by a reboot (R1). Keeping the log or deleting it is the owner's choice at
that ask. A kept log moves to a destination the owner names, outside the common dir. The up, run
from any worktree of the node's clone:

`d="$(git rev-parse --path-format=absolute --git-common-dir)/codebase-map"; if [ -d "$d" ]; then mv "$d" "<dest>"; fi`

The down moves it back:

`mv "<dest>" "$(git rev-parse --path-format=absolute --git-common-dir)/codebase-map"`

A deletion has no down, and only the owner decides one.

The order, node by node:

- **During the pass, node a.** The pass deletes the row and reads its own node's `record-kinds` leg
  red with `pocket codebase-map: no row's <git-common-dir>/ home matches this entry`, whose remedy
  names the move, as the builder's probe printed it at `cbf65951d`. That red is the pocket arm working,
  and AC11's pass half observes it.
- **At the close, node a.** Before the close's bar, the main loop asks
  `python tools/roles/handoff.py owner-question --kind owner-write`, which always answers `owner`
  (`tools/roles/roles_lib.py#resolve_owner_question`). The owner stops any session on the primary
  tree's `main` checkout, then runs the up or deletes the pocket. The main loop observes AC11's close
  half and runs the bar. If a session re-creates the pocket before the bar, the leg reds naming it, and
  the ask is made again. After the landing, `main` holds no writer, so the pocket stays gone.
- **Nodes b, c and d.** Each one gets the row's deletion by pulling the landing. A node whose common dir
  holds the pocket reads the same red and remedy on its `record-kinds` leg, and its owner runs the up,
  or deletes the pocket, there. A node with no pocket has nothing to do.

No upgrade step carries this. The `record-kinds` leg is gov's alone (section 4, "The writer-resolves
arm"), so an adopter's pocket reds nothing. The shipped step `codebase-map/retire-reuse-lookup`
cannot reach the pocket either, because `tools/govkit/upgrade_steps.py#check_contained` refuses any
path inside a target's git directory (section 8 F4).

### Rollout

The work is one pass, sequenced at order 3, its status header's. It shares
`memory/map/generated/symbols.json` with TOOL-dLinkedLibrary-113 and
`tools/run-gates/selftest-budgets.txt` with TOOL-dLinkedLibrary-115. Both were CLOSED at `0af9a4e79`.
The pass re-reads both files as they stand at its base.

### Files touched (estimate)

- `tools/codebase-map/house_index.py`: S1, S2, S9, and its `slot` and `bench` plants
- `tools/unattended/unattended.sh`: S3
- `tools/unattended/unattended.test.sh`: S4
- `tools/unattended/PROTOCOL.template.md`: S5
- `memory/guides/UNATTENDED-PROTOCOL.md`: S5
- `tools/unattended/README.md`: S5
- `help/reuse.md`: S5, S9
- `tools/memory-tree/record-kinds.toml`: S6
- `tools/memory-tree/HYGIENE.template.md`: S6
- `memory/HYGIENE.md`: S6
- `memory/project/dead-path-waivers.txt`: S6, its two rows keying the deleted lines
- `tools/memory-tree/record_kinds.py`: S7
- `tools/run-gates/selftest-budgets.txt`: S8
- `memory/gotchas/tree-removal-path-from-an-unvalidated-input.md`: S10
- `memory/gotchas/INDEX.md`: S10, rendered by `gotchas.py --write`
- `memory/map/generated/symbols.json`: regenerated by `gen_map.py --write`, since S1, S2, S7 and S9 add
  definitions

### Alternatives rejected

- The review's instance fix, an awk test of `$3 != "-"` in `unattended.sh`, was rejected. It leaves
  two graders of one record, so a second rule (a missing Matches section) still splits them.
- Counting only `matched` and `searched` at the close was rejected (section 8 F1, option b).
- The review's `BUILD_SLUG_RE` check on the bench slug was rejected. It comes from this repository's
  policy keys through `tools/memory-tree/id_grammar.py`, but the bench's cases name the incms and
  nicocares trees, which have grammars of their own. It would also add a cross-kit import for one
  check. The one-segment rule refuses every traversal that grammar would.
- A `[[retired]]` row for the kind was rejected. The step gate's `record-kind-schema` class has no
  member for a `generated` row with no fields, so nothing witnesses it.

## 5. Production-readiness checklist

- security — S9 is the write boundary of the one destructive call: input is validated at read, once,
  and containment is asserted before the removal, deny by default. `--graded-scouts` reads only.
- perf / scale — `--graded-scouts` costs what the slot costs per record: one `rev-parse` and one
  `git diff --name-only` for each row with an index. Today's item reads rows without them. It stays
  under the arm's 60-second bound (PINNED, `RB_BOUND=60`) for a build of tens of records.
- error / empty / loading states — No reader means exit 2 and the item reads UNMET naming it. No rows
  means the existing UNMET. A refused bench case means exit 2 naming the case and its field.
- observability — the item's MET line counts graded rows, and its UNMET line names how many records
  read no index.
- risks — This build's own close reads `reuse-probed` UNMET (the external hands-off in section 3).
  That close is the place the main loop learns it. From the pass until the owner's disposal, node a
  reads the `record-kinds` leg red, naming the entry and the move, and this build's close cannot run
  its bar until the owner has answered the owner-write ask. A session on `main` can re-create the pocket
  before the landing, and the ask is then made again. Nodes b, c and d read the same red after pulling
  the landing, until their owner disposes of the pocket there.
- testing — the `slot` and `bench` plants of `house_index.py`, the `writer-gone` plant, and the
  `reuse-probed` block of `unattended.test.sh`.
- migration — no tracked data moves, and reverting the pass's commit undoes the row's deletion. The pass
  leaves the untracked pocket `<git-common-dir>/codebase-map/` in place. The owner disposes of it once
  per node as an owner write, by the up and down of section 4, "Migration", or by a deletion only the
  owner decides: node a's at the close, before its bar, and each other node's after it pulls the
  landing (section 8 F4).
- user docs — `help/reuse.md`, its close bullet and its bench paragraph (S5, S9).

## 6. Acceptance criteria

- **AC1** — When `python tools/codebase-map/house_index.py --fixture --plant slot` runs after the
  pass, it exits 0, and the plant's new arm reads `--graded-scouts tFix` over seven records. Records
  1, 2 and 5 read `matched`, `searched` and `matched`, and record 4 reads `stale`. Record 3 has no
  Matches section, record 6 has no `**Index:**` line, and record 7 has an index naming no commit; each
  reads `not-searched` with its reason.
  Red when: the verb grades a record differently from the slot, or a record with sha `-` reads
  anything but `not-searched`.
  figure: the seven records are PINNED by the plant.
- **AC2** — When the same plant runs, every line of its existing want table in
  `tools/codebase-map/house_index.py@4b1778189:632` still holds. That includes record 4 printing
  `not searched — the index was rendered at`. Records 6 and 7 print `not searched — ` with their
  reasons.
  Red when: `render_slot` stops printing a `stale` record as not searched, or prints a line the old
  code did not for records 1 to 5.
- **AC3** — Run `bash tools/unattended/unattended.sh --close tRun` over a preflighted fixture run
  whose two-unit build `tRun`, units `ARCH-tRun-1` and `ARCH-tRun-2`, has `MAP_CLI` naming a stub that
  answers `--graded-scouts` with `matched` and `stale` rows for `ARCH-tRun-1` and a `not-searched` row
  for `ARCH-tRun-2`, the fixture S4's block stages. The
  `reuse-probed` line reads `2 reuse scout record(s) name 1 of 2 unit(s)`. With the stub printing only
  the `not-searched` row, it reads NOT MET naming `tRun` and `1 record(s) name one and read no house index`.
  Red when: a row graded `not-searched` is counted, or the arm still calls `resolve_index_generator`.
  cost: a preflighted fixture run, the driver sourced as unit 3's AC5 was.
  figure: 1, 2 and the row counts are PINNED by the stub.
- **AC4** — Running `grep -c -- "--graded-scouts"` over `tools/unattended/PROTOCOL.template.md`,
  `memory/guides/UNATTENDED-PROTOCOL.md`, `tools/unattended/README.md` and `help/reuse.md` prints at
  least 1 for each file. `grep -h "^| .reuse-probed. |" tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md | sort -u | wc -l`
  prints `1`.
  Red when: a copy still says any record naming a unit meets the item, or the two rows differ.
- **AC5** — When `python tools/memory-tree/record_kinds.py --fixture --plant writer-gone` runs, it
  reds naming `row` with the fixture row's name and `gone_writer.py`, and the baseline plant prints no
  writer red. After the pass, `python tools/memory-tree/record_kinds.py --check` prints no writer red,
  and `git grep -c "reuse-lookups" -- tools/memory-tree memory/HYGIENE.md` prints nothing.
  Red when: a writer naming an untracked program passes, or the retired row survives in a copy.
- **AC6** — When the pass runs the S7 arm over its base tree with the `reuse-lookups` row still in
  place, it reds `row reuse-lookups` naming `reuse_lookup.py`, and no other row.
  Red when: the arm reds a second row of the real tree, or reds none on the seeded instance.
  figure: one red over 58 graded rows, PINNED by the probe of 2026-12-14 at `0305f1b7e`.
- **AC7** — When `grep -P "^adopt program selftest\t" tools/run-gates/selftest-budgets.txt` runs after
  the pass, the row names the seconds of each plant of `tools/memory-tree/adopt_program.py@0282fe3a1:1061`.
  Its budget equals the sum times 1.5, rounded up and floored at 60. Its text names the node, the date
  and the base, and holds no `PINNED proxy scaled` clause.
  Red when: the row keeps the stacked proxies, misses a plant, or its arithmetic disagrees with its
  text.
  cost: the plants run one at a time, about ten minutes, PINNED by the unit 47 reading of 557.1 s in
  the row at base.
  figure: DERIVED from the pass's own reading.
- **AC8** — When `python tools/codebase-map/house_index.py --fixture --plant bench` runs, it exits 0,
  and its new arms each see `--bench` exit 2 naming the case id and the field. Three cases are run: a
  case whose `slug` is `../../x`, one whose `short` is `../h`, and one whose `repo` is `..`. In each,
  no `--out` directory exists afterwards and a sentinel directory where `../../x` resolves is intact.
  In-process, `check_inside` refuses `<top>/memory/builds/../../x` and admits
  `<top>/memory/builds/a`.
  Red when: a traversal field reaches `build_bench_tree` or `shutil.rmtree`, or the containment check
  admits a path outside the builds folder.
- **AC9** — When `python tools/memory-tree/gotchas.py --for-paths tools/codebase-map/house_index.py`
  runs, its checklist lists `tree-removal-path-from-an-unvalidated-input`, and
  `python tools/memory-tree/gotchas.py --check` exits 0.
  Red when: the record is unanchored, fails checks 17 to 19, or `INDEX.md` is stale.
- **AC10** — When `grep -n "exits 2" help/reuse.md` runs, the bench paragraph names the refusal of a
  case field that is not one plain path segment.
  Red when: the page describes only the missing-clone refusal.
- **AC11** — Two halves, each observed by whoever runs it. The pass half: after the pass, on the pass's
  node, where `ls "$(git rev-parse --git-common-dir)"` lists `codebase-map`, the pocket reds printed by
  `python tools/memory-tree/record_kinds.py --check` are `pocket codebase-map` and no other, and where it
  does not list it they are none. `grep -nE 'reuse-lookups|writer = "reuse_lookup\.py"' memory/project/dead-path-waivers.txt`
  prints nothing. The close half: the main loop runs it on node a after the owner-write ask is
  answered and before the close's bar. The same `ls` lists no `codebase-map`, and the same `--check`
  prints no `pocket codebase-map` red.
  Red when: the pass moves or deletes the pocket, the close runs its bar while the pocket stands, or a
  waiver row keys a line the pass deleted.
  figure: the two waiver rows are PINNED by `memory/project/dead-path-waivers.txt` at `0af9a4e79`.

## 7. Gates

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `record-kinds` · `dead-path carriers (deleted files still named)` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `adopt instructions selftest` · `scratch-guard self-test` · `tier2-review self-test` · `memory-hygiene self-test` · `gotchas selftest` · `adopt program selftest` · `every held leg is budgeted, every budget row resolves` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The main loop runs these at the close. A slow suite's arm is observed RED by its direct check during
the pass, and the suite itself runs only on the owner's typed opt-in.

New arm: tools/codebase-map/house_index.py · covers AC1 AC2 · the `slot` plant's `--graded-scouts` rows, staged by `render_slot` restored to read `--reuse-scouts` rows itself with record 6's sha `-` counted · none
New arm: tools/codebase-map/house_index.py · covers AC8 · the `bench` plant's three traversal cases, staged by `read_cases` restored to the base's unchecked read · none
New arm: tools/memory-tree/record_kinds.py · covers AC5 · the `writer-gone` plant, staged by the call of `check_writer_programs` cut out of `check_record_kinds` · none
New arm: tools/unattended/unattended.test.sh · covers AC3 · the `reuse-probed` block's `not-searched` row, staged by the base's awk counting every row · none, a slow suite's arm observed by AC3's direct run

## 8. Open questions

- **F1 — Which graded states meet `reuse-probed`?** The grade has four states, and the item counts
  some of them. Options: (a) `matched`, `searched` and `stale`, every record that read an index naming
  a commit here; (b) `matched` and `searched` alone, the slot's notion of current advice. Under (b),
  nearly every build that commits code after scouting reads UNMET at its close, because
  `measure_index_staleness` counts any change to `symbols.json`. That fails the PROTOCOL row's
  definition, "a reuse scout read the house index", which S5 keeps (veto 1). (a) answers the item's
  own question from the same grade the slot reads.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor.
  options: (a) matched, searched and stale counted · pick: (a) matched, searched and stale counted · admitted-by: principle.p18
  widens: none · relaxes: none
- **F2 — Does a stale-row check join the budget leg?** A candidate predicate was run over the real
  tree on 2026-12-14 at `0305f1b7e`. It reds a row where the row's last `over base <sha>` precedes a
  commit to its suite's argv file. Of 141 rows (PINNED, that probe), 115 cite no base, 9 cite a sha
  naming no commit here, and the 16 that resolve are all stale (PINNED, that probe). No row's text
  separates "added cases" from any other edit. Options: (a) no arm; the class stays the catalogued
  checklist class `budget-row-not-remeasured-after-added-arms`, and S8 re-reads this instance; (b) the
  arm as probed, which reds 16 rows outside this unit's write set on its first run (veto 1, the budget
  leg in section 7, and veto 3, a re-reading of 16 suites) and grades nothing for 124 rows, an empty
  population read as coverage; (c) the arm with the 16 seeded as exemptions, an exemption read as
  coverage, which the charter's gate rule refuses. (a) is the one survivor.
  RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) no arm, the class kept on the checklist · pick: (a) no arm, the class kept on the checklist · admitted-by: principle.p18
  widens: none · relaxes: none
- **F3 — Does a writer-resolves check join the `record-kinds` leg?** Options: (a) S7, the program's
  basename resolved against the tracked tree; (b) the writer joined to the file surfaces of
  `tools/govkit/registry.toml`'s `[[retired]]` rows, which catches only a writer retired with a row.
  Both red exactly `reuse-lookups` at `0305f1b7e` (PINNED, the probe of 2026-12-14). (a) also catches a
  writer deleted with no retired row. The leg is gov's alone (section 4), so (a) carries no adopter
  risk. (a) grades 58 rows and (b) grades the 2 programs the retired rows name (PINNED, that probe).
  RESOLVED (agent, 2026-12-14, delegated): (a), the most feature-rich survivor.
  options: (a) resolved against the tracked tree > (b) joined to retired surfaces · pick: (a) resolved against the tracked tree · admitted-by: principle.p18
  widens: none · relaxes: none
- **F4 — How does the retirement treat the pocket `<git-common-dir>/codebase-map/`?** On node a the
  common dir holds `codebase-map/`, holding `lookups.jsonl`, and `reuse-lookups` is the one row whose
  `<git-common-dir>/` home matches it (PINNED, `tools/memory-tree/record-kinds.toml` at `0af9a4e79`). With
  the row dropped, `tools/memory-tree/record_kinds.py#check_pockets` reds `pocket codebase-map` (PINNED,
  the builder's probe at `cbf65951d`). Re-decided at rev-3 on three facts of the rev-3 brief's R1. The
  hook `tools/hooks/scratch-guard.js` refuses rev-2's destination, since a command writes only under the
  node's scratch roots. The pocket is live until the landing, because `main` still tracks the writer.
  And the upgrade step `codebase-map/retire-reuse-lookup` already ships, its row in
  `tools/codebase-map/kit.toml`. Options:
  (a) the pass deletes the row and leaves the pocket; the owner disposes of each node's pocket as an
  owner write by section 4, "Migration": node a's at the close, asked by
  `python tools/roles/handoff.py owner-question --kind owner-write` before the close's bar, and nodes b,
  c and d's after each pulls the landing. Node a's leg reads red from the pass to that answer, and the
  close's bar runs after it. Keeping or deleting the log is the owner's choice at the ask;
  (b) re-home the pocket to another row, whose writer would then be declared for a log no tracked program
  writes after the landing, leaving that dead log as a follow-up;
  (c) the pass moves the pocket under a scratch root the hook admits; a reboot can clear it, so the owner's
  log is lost without the owner's decision, and a session on `main` re-creates the pocket before the
  close, so the move does not hold to AC11 (veto 1);
  (d) keep the row until a unit after the landing; S7's arm reds `reuse-lookups` on the run branch (AC6),
  so this build's bar reds unless the row is exempted, an exemption read as coverage, which the charter's
  gate rule refuses (veto 1);
  (e) widen the shipped upgrade step to move the pocket; `tools/govkit/upgrade_steps.py#check_contained`
  refuses every path inside a target's git directory, and the step runs on a node only after the
  landing, so it cannot clear node a's close (veto 1). Rev-2's (d) is superseded by this fact.
  (a) leaves no follow-up and declares no false writer, so it ranks above (b).
  RESOLVED (agent, 2026-12-14, delegated): (a), the most feature-rich survivor. The pick moves or deletes
  nothing and acts on no node: every disposal is the owner's, held as the owner-write ask.
  options: (a) row deleted, owner disposes per node > (b) re-homed to another row · pick: (a) row deleted, owner disposes per node · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the spec brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-116-spec-brief, items R1 to R4. It closes M1 (id 2), M2
  (id 3), M3 (id 5) and L1 (id 1) of the review record
  2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1, written against `3ebf5bc67`. The four
  are batched into one unit by `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`.
  They are not split, because S5 and S9 share `help/reuse.md`, and S1, S2 and S9 share
  `tools/codebase-map/house_index.py`.
- rev-2 · 2026-12-14 · S6 · §4 · §5 · §7 · §8 · AC3 · AC11 · from the rev-2 brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev2-brief, on the builder's hand-back from run
  `wf_fec34e2b-fb5`. R1: S6 moves the pocket `<git-common-dir>/codebase-map/` out of each node's common
  dir by section 4's Migration one-off (section 8 F4), and names `check_pockets` among its readers. R2:
  S6 and Files touched delete the two waiver rows of `memory/project/dead-path-waivers.txt` keying the
  deleted lines, the `record-kinds.toml` writer row found beside the brief's `HYGIENE.template.md` row,
  and section 7 names the `dead-path carriers` leg. R3: AC3 runs build `tRun`, units `ARCH-tRun-1` and
  `ARCH-tRun-2`. S6's readers and section 4's writer-resolves arm were re-read at `0af9a4e79`; the
  Rollout's stale order figures were corrected to the status header's.
- rev-3 · 2026-12-14 · S6 · §3 · §4 · §5 · §8 · AC11 · from the rev-3 brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-116-rev3-brief, on the builder's hand-back from run
  `wf_ea09c674-13f`. R1: section 8 F4 is re-decided to (a). The pass deletes the row and leaves the pocket,
  and the owner disposes of each node's pocket as an owner write: node a's at the close, before its bar,
  and each other node's after the landing. S6, section 4's Migration, section 5's migration and risks
  lines and AC11 are re-stated to agree, and AC11 splits into a pass half and a close half. Section 3
  gains the close's owner-write hand-off edge. Files touched gains no file. R2: S1, S2, S3, S4, S5, S7
  and S9 are unchanged. R3: S8 is unchanged.

## 10. Reuse audit

This unit extends existing seams; it adds no new one. Units 2 and 3 landed these seams on the reuse
scout record `2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md`. That record's clause table
names `render_house_index`, the slot's delivery and the `reuse-probed` re-pointing, and the units built
them. No scout ran for unit 116.

The seams extended are:

- `tools/codebase-map/house_index.py#render_slot`, whose grading moves into `derive_scout_grade`
  in place;
- `tools/codebase-map/house_index.py#measure_index_staleness`;
- `tools/codebase-map/house_index.py#run_bench` and `tools/codebase-map/house_index.py#read_cases`;
- `tools/memory-tree/record_kinds.py#check_row`'s row loop, which the new arm sits beside in
  `check_record_kinds`, and the plant table `tools/memory-tree/record_kinds.py#PLANTS`;
- the proxy-reading practice of units 47, 71 and 72 in the `adopt program selftest` row;
- the catalogue `memory/gotchas/`.

Every claim above was read in source at `0305f1b7e`. `python tools/memory-tree/gotchas.py --for-paths`
over the four product paths selected 35 classes (PINNED, 2026-12-14), among them
`two-answers-to-one-question` and `budget-row-not-remeasured-after-added-arms`, the two this unit acts
on.

The recall probe answered nothing: `python tools/memory-recall/query.py` outran a 400-second bound
twice and printed no line (PINNED, 2026-12-14). Composing the terms is the costly half, so they are
kept here for M7's re-run.

Recall terms used: `--terms "reuse-probed render_slot scout record Index line house index grade stale slot DoD"`
```

### task:reuse

<!-- gov:fact key=cmd:064d22568ee6:3e29841d41ae class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-116

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@bba22470501e class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-102 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:bd01f893035c:3e29841d41ae class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-116

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-5-prompt-writer.md]
