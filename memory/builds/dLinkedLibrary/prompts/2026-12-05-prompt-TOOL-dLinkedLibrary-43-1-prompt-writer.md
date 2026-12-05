**Serves:** log TOOL-dLinkedLibrary-43
**Caused-by:** TOOL-dLinkedLibrary-43

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-43

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-43 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-1-prompt-writer.md role-sha=05124eca6a8e task-sha=6db1daed1638 -->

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
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-43`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:754776b2bae9 class=claimed -->

Frame the spec-writer's rev-3 revision of TOOL-dLinkedLibrary-43 from the revision brief: fold R1 to R4 so the spec builds at HEAD on unit 18's factory as built.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:af4f84a42515 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-43`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-43.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. It consumes TOOL-dLinkedLibrary-18's factory and census. That unit is
now CLOSED at `94a19caa5` and red-fixed at `ae7e9561b`, and at its rev-6 it renamed and re-scoped what this
spec names. Fold each change below, and re-read every other claim the spec makes about code at HEAD. Settle
each fork under the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
- **R1 — the renamed factory names.** Unit 18 rev-6 renamed the factory's functions for the lexicon:
  `is_marker_line` became `check_marker_line`, `find_pair` became `scan_pair`, `splice_region` became
  `set_region`, `iter_regions` became `scan_regions`, `iter_family` became `scan_family`, and the shell
  `region_nth` became `print_block`. `print_block` sits outside the parity blocks of `tools/lib/region.sh`,
  so only gov-internal suites source it. Replace every old spelling here, the Edges block's included, and
  ask `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for every name this spec mints.
- **R2 — the census as built.** Read `tools/lib/region.py#scan_census` and `tools/lib/region.py#read_block_lines`
  at HEAD. The census exempts the factory's three files (derived from its own location) and every line
  inside a `region_py`, `region_sh`, `gen_region_awk` or `region_js` block. At the unit-18 pass tip it
  printed 65 sites (DERIVED by `python tools/lib/region.py --census`). Re-run it at HEAD, and state this
  spec's predicate and exclusions against that output rather than the rev-2 population.
- **R3 — what unit 18 handed here.** Unit 18's §3 hands this unit the install-site scan,
  `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`, as an opener read that counts and slices nothing (its
  §8 F7). Its §8 F9 hands this unit's census arm the tree-wide `region census — 0 site(s)` assertion, the
  arm in `tools/lib/resolve-python.test.sh` part `2s`, beside the plants unit 18 added. Fold both into scope
  and acceptance.
- **R4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them
  `tools/check-microformats.sh` and `tools/run-gates/run-gates.test.sh` (S3). Re-cite each as `path#symbol`
  or blob-pinned. A kit-version bump on the branch is not owed (`tools/push-main.sh`'s head comment,
  TOOL-aMendedFleet-65); if the spec names one, drop it into §3.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/lib/region.py --census` for the population, `python tools/check-spec-tokens.py`
for the spec's own names, and `python tools/playbook/positional.py check` with
`python tools/playbook/writing_practice.py check pinned-facts` over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md@f7ca513c2eb8 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R4 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-43.md@c6eae12f8162 class=claimed -->

```
# TOOL-dLinkedLibrary-43 — the region census stated exactly, its exclusions written as rules, and the two parsers it missed re-pointed

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-43-deviation-431.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-43-deviation-431.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 20 at HIGH**, report item **R7**. No other id shares the item; id 30 (item R9, govkit's
`find_block`) is `TOOL-dLinkedLibrary-45`'s.

`TOOL-dLinkedLibrary-18` §4 "The population" pins two queries and an 18-row table. Run at HEAD, the
queries return sites outside the table and miss `tools/hooks/format-guard.js`, whose `const FENCE_OPEN =`
the leading `^[A-Z_]*` cannot match. Two of the extra hits are region parsers: `tools/check-microformats.sh`
slices its block with awk `$0 == o`, and the run-gates suite slices the `mempause_sh` block. So that
unit's AC8, `0 site(s) outside the factory`, cannot be reached, and the standing census arm either stays
red or is narrowed by ad hoc exclusions while real parsers stay outside the factory.

This unit states the census predicate exactly, widens it to indented JavaScript constants, writes each
exclusion as a rule the census prints rather than hides, and re-points the two parsers it missed. It
repairs `TOOL-dLinkedLibrary-18` and builds one step after it (order 3).

## 2. Scope (IN)

- **S1** — The predicate. `region.py --census` (`TOOL-dLinkedLibrary-18` S7) reads three arms over tracked
  files under `tools/` and `skills/`: a marker CONSTANT, a line matching
  `^\s*((const|let|var)\s+)?[A-Z_]*(OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*(, [A-Z_]+)?\s*=\s*['"](<!--|#)`; an
  awk or shell MARKER TEST, `index(ln, o) == 1`, `$0 == <var>` inside an awk range or flag program, or a
  `/^# >>> <stem>/,/^# <<< <stem>/` range; and a `GEN_REGION_AWK=` assignment or a `>>> ` opener read
  by a regex. A hit inside `tools/lib/region.*` or inside a `region_py`, `region_sh`, `gen_region_awk` or
  `region_js` block is the factory. Observed by AC1, AC2 and AC3.
- **S2** — The exclusions, each a rule the census applies to a hit and prints as `excluded <rule> —
  <path>:<line>`, counted beside the site count and never in it: X1, a constant its module writes and
  never locates in a text; X2, a `## ` heading constant; X3, a comment line; X4, a copy discovery, a `git
  grep -l` or `grep -c` over a block opener that lists or counts files and slices nothing; X5, a
  single-line find, one line located by equality with no second marker in its program, so no region
  is read; X6, a suite scan that
  skips the lines of a `PARITY_ROWS` block to grade the rest, the block's bytes graded by its parity row.
  Observed by AC1 and AC4.
- **S3** — The parsers re-pointed. `tools/check-microformats.sh` sources `tools/lib/region.sh` (it is a
  gov-internal tool at the tool root) and reads its block with `region`, its exactly-one-pair check
  kept; the `mempause_sh` slice of `tools/run-gates/run-gates.test.sh` (:3600) reads the block with
  `region_nth` from `tools/lib/region.sh`. Observed by AC5.
- **S4** — The table at the pass. The census's own output at this pass's tip is the population: §4's
  reading at HEAD `823440497` names every hit and its disposition, and `TOOL-dLinkedLibrary-18`'s
  acceptance ledger answers its AC8 citing this unit. Observed by AC1.

## 3. Non-goals (OUT)

- govkit's `find_block` and `write_block`, which take synthesized markers no constant names:
  `TOOL-dLinkedLibrary-45`'s behavioural arm and re-point (id 30).
- The factory's contract, its twins and the parity rows: `TOOL-dLinkedLibrary-18`'s.
- Re-pointing an excluded site: a rule's population is printed so the next reader can contest it.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `region.py --census`, the factory and `region_nth`, whose predicate S1 states and whose population S3 completes (id 20)
- **hands-off** `TOOL-dLinkedLibrary-54` — S3's re-point of `tools/check-microformats.sh`, which unit 54 makes carry the `region_sh` block inline (id 3 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-56` — S3's re-point of the `mempause_sh` slice, which unit 56 makes read through an inline `region_nth` block (id 17 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `region.py --census` and the §4 table, whose arm names and ledger reconciliation unit 64 completes (ids 10, 13 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

Read at HEAD `823440497` with the two queries of `TOOL-dLinkedLibrary-18` §4 and S1's awk arm, 7 hits of
`git grep -nE '\$0 ?== ?[a-zA-Z_]+[ ;{)]'`, every hit opened at its line. PINNED at that commit; the
census of S1 re-derives it.

| Hit | Disposition |
|---|---|
| `tools/check-microformats.sh@b2f9e51b:28-29` and its awk at :49 | a site: S3 |
| `tools/run-gates/run-gates.test.sh@f010fc0e:3600` | a site: S3 |
| `tools/hooks/format-guard.js@bba75725:95-96`, missed by `^[A-Z_]*` | the table's `format-guard.js` row, now found |
| `tools/memory-tree/gen_build_index.py@6a67168a:91-174`, `tools/playbook/render_playbook.py@2df6acc4:121-128`, `tools/roles/check_roles.py@467eb01a:114`, `tools/roles/roles_lib.py@fbd3b68a:60`, :88, `tools/runlog/prose.py@6719a755:25-26`, `tools/unattended/unattended.sh@0b27a1ed:1279-1299` | constants of table rows |
| `tools/memory-tree/gotchas.py@82d6698b:61` | X1: written at :463 and :481, never located |
| `tools/workflows/review_replay.py@9b75a42f:64` | X2 |
| `tools/lib/pyrun.sh@da2eb384:15` | X3 |
| `tools/lib/resolve-python.test.sh@0b216a75:226`, :232, :550; `tools/memory-tree/merge-rows.test.sh@db54b405:396`; `tools/unattended/unattended.test.sh@38d29292:3220` | X4 |
| `tools/unattended/check-unattended.test.sh@3c2363c8:3705` and its uses at :567, :578, :3754, :3784, :3815; `tools/unattended/unattended.sh@0b27a1ed:9108` | X5 |
| `tools/lib/resolve-python.test.sh@0b216a75:600`, :678; `tools/unattended/unattended.test.sh@38d29292:3221` | X6 |

### Why rules and not a path list

A path list exempts a line and keeps exempting whatever moves onto it; a rule exempts a SHAPE, so a new
hit is graded by what it does. Every excluded hit is printed, so an exemption is never read as coverage.

### Files touched (estimate)

- `tools/lib/region.py`: S1, S2
- `tools/lib/resolve-python.test.sh`: the census arm's plants
- `tools/check-microformats.sh`: S3
- `tools/run-gates/run-gates.test.sh`: S3

### Alternatives rejected

- **Re-pointing every X4 and X6 hit.** A discovery grep slices no text, and a parity-block skip reads the
  complement of a block whose bytes are already graded identical; re-pointing them adds sources of
  `tools/lib/region.sh` to suites the unattended waiver leaves unobserved for this landing.
- **Exempting by path.** §4 "Why rules and not a path list".

## 5. Production-readiness checklist

- security — read-only census; the two re-points read as before and refuse a malformed pair.
- perf / scale — one pass over the tracked tree, as `TOOL-dLinkedLibrary-18` S7.
- error / empty / loading states — a census over no hit prints `0 site(s)` and its exclusion counts.
- observability — each site, each exclusion and its rule printed.
- risks — a rule too wide hides a parser; AC4 plants one shaped like each rule that does slice.
- testing — the census plants in the parity suite.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python region.py --census` runs from `tools/lib` at this pass's tip, it prints
  `region census — 0 site(s) outside the factory` and one `excluded X<n>` line per excluded hit of §4,
  with a count per rule, and exits 0.
  Red when: a site of §4 is left outside, or an exclusion is applied without its line.
  figure: DERIVED at the pass by the census; §4's reading gives 18 excluded hits at `823440497`.
- **AC2** — When a scratch copy of the tree gains a tool module holding an indented
  `const FOO_OPEN = '<!-- foo -->'` and `lines.indexOf(FOO_OPEN)`, `python region.py --census` exits 1 naming that line.
  Red when: an indented JavaScript constant is missed.
- **AC3** — When a scratch tool script gains `awk -v o="$OPEN" '$0 == o {f=1; next} f' "$F"` or an awk
  range `/^# >>> foo/,/^# <<< foo/`, the census exits 1 naming each.
  Red when: an awk region read outside the factory passes.
- **AC4** — When the planted script of AC3 carries its range inside a `git grep -l` line's neighbour, a
  comment above it, and a heading constant beside it, the census still names the range and excludes
  only the three neighbours.
  Red when: a rule excludes a line that slices a region.
- **AC5** — When `grep -n "region.sh" tools/check-microformats.sh` and
  `grep -n "region_nth" tools/run-gates/run-gates.test.sh` run, each prints the re-pointed read, and the
  microformats check exits as it did at base over the charter.
  Red when: either parser keeps its own slice.

## 7. Gates

`micro-format definitions` · `micro-format gate selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `run-gates canary` · `govkit acceptance matrix` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/lib/resolve-python.test.sh · covers AC2 AC3 AC4 · the census plants, the failing case staged by the rev-1 constant query and by an X4 rule matching any line near a grep · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 20
  (HIGH, item R7).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-54, TOOL-dLinkedLibrary-56, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-18`'s census in `tools/lib/region.py` and its arm in the
parity suite; the two re-points call the factory's shell twin. `python tools/codebase-map/reuse_lookup.py
"census of region parsers outside a factory"` ranked `parse`, `parse_args`, `census` (`merge-rows.py`,
a row census) and `parse_conf`, none a region census, so no existing seam fits beyond the one being
repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@384652fe5f6a class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@384652fe5f6a class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-12 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-1-prompt-writer.md]
