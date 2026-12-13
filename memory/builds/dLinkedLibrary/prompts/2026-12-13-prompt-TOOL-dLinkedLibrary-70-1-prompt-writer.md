**Serves:** log TOOL-dLinkedLibrary-70
**Caused-by:** TOOL-dLinkedLibrary-70

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-70

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-70 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-1-prompt-writer.md role-sha=05124eca6a8e task-sha=d2cb302190e9 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-70`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:899f45e2e79d class=claimed -->

Frame unit 70's rev-2: how the spec re-aligns its rewrite to unit 57's retirement and to unit 69's reader, which rows stay to build, and whether the unit retires

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:8a4cabd0e068 class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-70`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-70.md` (rev-1) to rev-2 at the run
branch's head `5ccb2fbc2`, so its build pass reads the step and its reader as they will stand when it runs. The
status stays `DEFERRED` until its dispatch; if no row is left to build, retire it instead, as unit 57 was.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
- **R1 — unit 57 is WONTDO.** `TOOL-dLinkedLibrary-57` retired at rev-3 by its section 8 F2, so "57 S1's
  double-quoted-or-bare rule" and "57 S3" name rows that never built. The reader this unit calls is
  `TOOL-dLinkedLibrary-69` S1's `read_map_cli` (spec 69 rev-3, section 4): it sits beneath `read_lookup_clis` in
  `tools/govkit/steps/retire_reuse_lookup.py` and reaches `tools/govkit/govkit.py#parse_conf_assignment` through
  `tools/govkit/upgrade_steps.py#load_govkit`. Unit 69 is building now (workflow run `wf_ba07fcb9-8f6`, pass base
  `5ccb2fbc2`) and is not at head yet: cite its reader by spec 69's S1, and say what this unit needs from it.
- **R2 — `render_conf` is this unit's.** Spec 69's section 8 F2 leaves `render_conf` out of 69's scope and hands it
  here; spec 69's Rollout records the interim, where `up` over an `export` lookup line takes the lookup files out and
  writes the conf unchanged, and its witness then exits 1 naming the conf. Re-word S1 to S3 against the step as
  `TOOL-dLinkedLibrary-42` built it (`74a38311b`) plus 69's reader, and name every function the rows change.
- **R3 — stale cites.** The goal cites `tools/unattended/unattended.sh@2c9ec03f:10557-10559`, a bare `path:line`; cite it by
  `path#symbol` or blob-pinned, after checking it still says what the goal claims.
- **R4 — acceptance.** Re-observe each criterion's red at `5ccb2fbc2`, and say for each whether it stays red once 69
  lands; a criterion 69 alone turns green belongs to 69, not here.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-2 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
- Unit 70 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-70` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md@568380c589cb class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 70, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-70.md@025b18c86793 class=claimed -->

```
# TOOL-dLinkedLibrary-70 — the lookup's retirement step re-points every spelling of a lookup-naming `MAP_CLI`

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-70-deviation-701.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-70-deviation-701.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 35 at HIGH**, report item **H4**. Id 19 shares the item and is its own unit,
`TOOL-dLinkedLibrary-69`.

`TOOL-dLinkedLibrary-57` S3 keeps `TOOL-dLinkedLibrary-42`'s re-point: `up` rewrites only a `MAP_CLI`
naming the lookup, read by 57 S1's double-quoted-or-bare rule. A conf the unattended kit sources may
spell that value in single quotes, after `export`, or before a trailing comment, and `up` then leaves the
lookup in place. Once the lookup files are deleted the conf names a file that is gone, and the driver
silently treats the map as not adopted (`tools/unattended/unattended.sh@2c9ec03f:10557-10559`).

This unit has `up` decide "names the lookup" through `read_map_cli` and rewrite the assignment line that
bash would read, whatever its spelling. It repairs `TOOL-dLinkedLibrary-57` and builds one step after it
(order 27).

## 2. Scope (IN)

- **S1** — The test. `up` (`tools/govkit/steps/retire_reuse_lookup.py`) decides whether `MAP_CLI` names
  the lookup by calling `read_map_cli` (`TOOL-dLinkedLibrary-69` S1) on the target's conf, never by
  matching the line's text. Observed by AC1.
- **S2** — The rewrite. Where it names the lookup, `up` rewrites the last line whose
  `parse_conf_assignment` key is `MAP_CLI`, and only that line: an `export ` prefix and a trailing `#`
  comment it held are kept, the value is written double-quoted as `{prefix}/codebase-map/house_index.py`
  (42 S2), and the file's line ends and every other byte are unchanged. Observed by AC1 and AC2.
- **S3** — The blank and foreign rows. A value `read_map_cli` reads as blank or as naming another file is
  left byte for byte, including a blank value whose line carries a trailing comment. Observed by AC2.

## 3. Non-goals (OUT)

- The witness and the one reader: `TOOL-dLinkedLibrary-69` (id 19).
- The before-image's coverage of the conf: `TOOL-dLinkedLibrary-74`'s item for id 13.
- Which value `MAP_CLI` takes in gov's own conf: `TOOL-dLinkedLibrary-42` S1, unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-57` — S3's re-point rule for `up`, which S1 tests through the shared reader and S2 widens to every spelling (id 35)
- **consumes-from** `TOOL-dLinkedLibrary-69` — `read_map_cli`, the one reader S1 calls (id 35)

## 4. Design

### Evidence

- `tools/govkit/govkit.py@1ea6dc99:5139-5143`: `CONF_KEY_RX` admits an `export` prefix, and
  `parse_conf_assignment` returns the key a line assigns.
- `tools/unattended/unattended.sh@2c9ec03f:617`: the kit sources the conf, so the last assignment is the one it
  reads.
- `tools/unattended/unattended.sh@2c9ec03f:10557-10559`: a `MAP_CLI` that names no file reads as "the map's range
  reader is not adopted here", with no refusal.

### Rollout

Order 27 beside `TOOL-dLinkedLibrary-69`. Both write `retire_reuse_lookup.py` and this unit calls 69's
reader, so `doc.build-method#m6-passes-commits-parallelism`'s clauses 1 and 2 sequence the two passes, 69 first.

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S1 to S3

### Alternatives rejected

- **Rewriting every `MAP_CLI` line.** Bash reads the last, so an earlier line is not the kit's value and
  rewriting it edits a byte the step does not need.
- **Writing the value back in its original quoting.** A double-quoted repository path is what 42 S2 and
  the shipped example (`tools/unattended/.unattended.conf.example:202`) spell; the original quoting
  carries no meaning bash keeps.

## 5. Production-readiness checklist

- security — `up`'s write set is 42's, one line of one file, imaged before the write.
- perf / scale — one pass over the conf.
- error / empty / loading states — a conf that does not decode makes `up` exit 1 naming it, before any
  write.
- observability — `up` prints the line it rewrote, before and after.
- risks — an operator's comment on the `MAP_CLI` line survives the re-point.
- testing — AC1 and AC2 by probe over scratch targets.
- migration — S2 is the step's own migration.
- user docs — none under `help/`: the step program's docstring states the rule.

## 6. Acceptance criteria

- **AC1** — When `python retire_reuse_lookup.py up <target>` runs over a scratch target under
  `%TEMP%/rl70a` whose conf assigns `MAP_CLI` the map kit's `reuse_lookup.py` in single quotes, then over
  one under `%TEMP%/rl70b` whose conf spells it `export` with a trailing `# map` comment, each conf
  afterwards yields the house index path under `bash -c '. <conf>; printf %s "$MAP_CLI"'`, and the second
  still opens `export` and ends `# map`.
  Red when: a lookup-naming value in either spelling is left in place.
- **AC2** — When the same `up` runs over a target under `%TEMP%/rl70c` whose conf reads a blank
  `MAP_CLI` followed by `# left blank`, the conf's bytes are unchanged, as `git hash-object` before and
  after shows.
  Red when: a blank value with a comment is rewritten or read as naming a file.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: the step program has no test home at base, as 57's Gates section records, so AC1 and AC2 are this pass's
probes.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 35 (HIGH, item
  H4).

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-69`'s `read_map_cli` and `govkit.parse_conf_assignment`
(`tools/govkit/govkit.py@1ea6dc99:5143`), the reader `up`'s test and its line choice both rest on. `python
tools/codebase-map/reuse_lookup.py "read a kit conf assignment line the way bash source reads it"` ranked
`read`, `read_text`, `load_conf`, `resolve_kit_dir` and `parse_conf`, none a line rewriter, so no existing
seam fits beyond the reader and the step being repaired.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
```

### task:reuse

<!-- gov:fact key=cmd:861a286f0eae:58cca34294aa class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-70

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@dc8ae7020a92 class=claimed -->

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

<!-- gov:fact key=cmd:169ca237ec34:58cca34294aa class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-70

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-1-prompt-writer.md]
