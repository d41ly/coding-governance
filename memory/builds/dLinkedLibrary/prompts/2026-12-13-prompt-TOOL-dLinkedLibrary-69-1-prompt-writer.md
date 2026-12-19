**Serves:** log TOOL-dLinkedLibrary-69
**Caused-by:** TOOL-dLinkedLibrary-69

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-69

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-69 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-1-prompt-writer.md role-sha=05124eca6a8e task-sha=9f7af076b4b8 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-69`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:65c69289ee49 class=claimed -->

Frame unit 69's rev-3: how the spec re-aligns its reader and witness to the step unit 42 built and to unit 57's retirement, which rows stay to build, and whether the unit retires

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:ce181c14c16c class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-69`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-69.md` (rev-2) to rev-3 at the run
branch's head `9ec2e8e05`, so its build pass reads the step as it now stands. The status stays `DEFERRED` until its
dispatch; if no row is left to build, retire it instead, as unit 57 was.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
- **R1 — unit 57 is WONTDO.** `TOOL-dLinkedLibrary-57` retired at rev-3 by its section 8 F2: its S1, the witness
  keyed on the before-image's `MAP_CLI`, earns no build, and its F2 hands the rescope of this unit's S2 to the main
  loop. S2 as written selects "57 S2's row" on a before-image value no witness reads. Re-word S2 against the witness
  `TOOL-dLinkedLibrary-42` built at `74a38311b`, or drop it; say which.
- **R2 — the step exists.** `tools/govkit/steps/retire_reuse_lookup.py` was built by `TOOL-dLinkedLibrary-42` at
  `74a38311b`. It reads `MAP_CLI` through the byte pattern `tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE`
  in `parse_lookup_cli` and `read_lookup_clis`, which `render_conf`, `derive_kit_dirs`, `derive_paths`, `cmd_up`
  and `cmd_witness` all reach. That pattern is the second reading id 19 names. Re-cite S1 to the names the file
  holds, say whether `read_map_cli` replaces those two functions or sits beneath them, and say whether `render_conf`,
  the writer, is in scope: a single-quoted or `export` lookup value it cannot match is left un-repointed.
- **R3 — stale cites.** `tools/govkit/govkit.py@ad5cb225:5143` and `:5210-5213` no longer hold `parse_conf_assignment` and
  `read_conf_key_gaps`; cite each by `path#symbol`.
- **R4 — AC2.** It stages a before-image the witness does not read. Re-word it to the witness the step holds.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  R1 to R4 leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
- Unit 69 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-69` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md@fa929465dc54 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 69, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-69.md@24e3ec672a4c class=claimed -->

```
# TOOL-dLinkedLibrary-69 — the lookup's retirement step reads `MAP_CLI` the way bash `source` reads it

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-69-deviation-691.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-69-deviation-691.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 19 at HIGH**, report item **H4**. Id 35 shares the item and is its own unit,
`TOOL-dLinkedLibrary-70`.

`TOOL-dLinkedLibrary-57` S1 reads `MAP_CLI` as "the last `MAP_CLI=` line winning, a value in double
quotes or bare". `.unattended.conf` is sourced by the unattended kit (`. "$CONF"`), so single quotes, an
`export` prefix, a trailing `# comment`, a BOM and a CR are all legal there. A value the step reads
another way grades a value the kit never sees: `MAP_CLI='tools/codebase-map/reuse_lookup.py'` keeps its
quotes, falls to 57 S2's "names any other file" row, and the witness passes a conf that still names the
deleted lookup. `govkit.parse_conf_assignment` already reads one conf line by bash's word rule, pinned to
bash by a parity selftest.

This unit gives the step one reader of `MAP_CLI` built on that function, and has the witness read both the
before-image's conf and the target's conf through it. It repairs `TOOL-dLinkedLibrary-57` and builds one
step after it (order 27).

## 2. Scope (IN)

- **S1** — The reader. `read_map_cli(text)` in `tools/govkit/steps/retire_reuse_lookup.py` strips one
  leading BOM, splits the text into lines with `splitlines`, passes each through
  `parse_conf_assignment` (`tools/govkit/govkit.py@ad5cb225:5143`), and returns the value of the last assignment
  whose key is `MAP_CLI`, or `None` when no line assigns it, as `read_conf_key_gaps` (:5210-5213) keeps the
  last value per key. `govkit.py` is loaded by its file path, as each step program loads
  `upgrade_steps.py` (TOOL-dSafePassage-1 §4). Observed by AC1.
- **S2** — The witness. `witness` reads the before-image's `.unattended.conf` bytes, decoded as UTF-8, and
  the target's `.unattended.conf` now, each through `read_map_cli`, and selects 57 S2's row and its
  "unchanged" test on those two values; no other read of `MAP_CLI` exists in the step. Observed by AC2.

## 3. Non-goals (OUT)

- `up`'s re-point and its rewrite of the assignment line: `TOOL-dLinkedLibrary-70` (id 35), which
  calls S1's reader.
- Whether `up` images the conf on every row, and what a missing image entry means:
  `TOOL-dLinkedLibrary-74`'s items for ids 13 and 36.
- The witness table's rows: 57 S2, unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-57` — S1's read of `MAP_CLI` and S2's witness table, which S1 replaces with `read_map_cli` and S2 selects through it (id 19)
- **hands-off** `TOOL-dLinkedLibrary-70` — `read_map_cli`, which `up`'s lookup-naming test calls (id 19)
- **hands-off** `TOOL-dLinkedLibrary-80` — `read_map_cli` and AC1's variants, which unit 80 corrects (ids 14, 38 of the spec audit of units 65 to 74)

## 4. Design

### Evidence

- `tools/unattended/unattended.sh@2c9ec03f:617`: `. "$CONF"`, so the kit reads `MAP_CLI` as bash does.
- `tools/govkit/govkit.py@ad5cb225:5139-5170`: `CONF_KEY_RX` admits an `export` prefix; `parse_conf_assignment`
  returns `(key, value)` "as bash reads it under `source`": whitespace after `=` is an empty value, a
  quoted value ends at its matching quote, an unquoted value ends at a `#` after whitespace.
- `tools/govkit/govkit.py@ad5cb225:5172-5213`: `read_conf_key_gaps` reads a conf with `splitlines` and keeps the
  last value per key.
- `CONF_KEY_RX` opens `^\s*`, and a BOM is not whitespace to it, so S1 drops the BOM first.
- TOOL-dSafePassage-1 §4: step programs load `upgrade_steps.py` by their own file's path, "because the
  runner's `-I` drops the script directory from `sys.path`".

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S1, S2

### Alternatives rejected

- **Sourcing the conf in a `bash` subprocess.** It executes whatever the conf holds, a write surface a
  read-only witness does not price.
- **A second parser in the step.** `parse_conf_assignment` is already the copy the govkit selftest pins
  to bash; a third copy is the duplicate the charter's reuse rule refuses.

## 5. Production-readiness checklist

- security — the reader parses text and executes nothing.
- perf / scale — one pass over two small files.
- error / empty / loading states — conf bytes that do not decode exit 1 naming the file.
- observability — the witness names the value it read and the row it selected.
- risks — a conf line bash would treat differently from `parse_conf_assignment` is the parity selftest's
  to catch, not this step's.
- testing — AC1 and AC2 by probe over scratch targets.
- migration — none.
- user docs — none under `help/`: the step program's docstring states the table.

## 6. Acceptance criteria

- **AC1** — When `python -I -c` loads `retire_reuse_lookup.py` by its path and calls `read_map_cli` on
  four conf texts, a single-quoted lookup value, an `export` line with a trailing comment, a blank value
  followed by `# left blank`, and two assignments, each result equals what `bash -c '. <file>; printf %s
  "$MAP_CLI"'` prints for the same text written to a scratch file under `%TEMP%/rl69`; and the same four
  texts with a leading BOM and with CRLF line ends return the same four results.
  Red when: any result differs from bash's, or a BOM or a CR changes one.
- **AC2** — When `python retire_reuse_lookup.py witness <target>` runs over a scratch target whose
  before-image records a conf assigning `MAP_CLI` the lookup in single quotes and whose conf still assigns
  it so, it exits 1 naming the value.
  Red when: a single-quoted lookup value reads as a foreign one and the witness exits 0.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: the step program has no test home at base, as 57 §7 (PINNED) records, so AC1 and AC2 are this pass's
probes.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 19 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-80, promoted from the spec
  audit of units 65 to 74; nothing else moved.

## 10. Reuse audit

The seam extended is `govkit.parse_conf_assignment` (`tools/govkit/govkit.py@ad5cb225:5143`), the conf-line reader
the govkit selftest pins to bash, with `read_conf_key_gaps`'s last-value rule. `python
tools/codebase-map/reuse_lookup.py "read a kit conf assignment line the way bash source reads it"` ranked
`read`, `read_text`, `load_conf`, `resolve_kit_dir` and `parse_conf`; `parse_conf` (`tree_lib.py`) is the
memory-tree kit's reader of whole files, and the probe missed `parse_conf_assignment`, found by reading
`govkit.py`, a miss recorded here as M5 asks.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
```

### task:reuse

<!-- gov:fact key=cmd:c96c5c42c676:02dd8e0210bb class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-69

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@2ee2b4776aad class=claimed -->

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

<!-- gov:fact key=cmd:a14702685525:02dd8e0210bb class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-69

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-1-prompt-writer.md]
