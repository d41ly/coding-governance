**Serves:** log TOOL-dLinkedLibrary-92
**Caused-by:** TOOL-dLinkedLibrary-92

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-92

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-92 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-1-prompt-writer.md role-sha=05124eca6a8e task-sha=dc0cb8a3ba36 -->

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
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-92`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:d5d75f6e7c87 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-92`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-92.md` (rev-2) to rev-3 at the run
branch's head `9e18a4576`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
- **R1 — unit 90 is CLOSED, merged at `cbd49d6ae`, at its rev-4.** Its S3 trees live in `FX_CI_BOM_TREES`, each
  opening with U+FEFF and ending every line with CR LF, and `check_ci_census_plant` joins them into its whole-file
  trees. Read how `tools/memory-tree/adopt_program.py#check_ci_census_plant` writes and commits a plant's files at
  the head, the encoding, newline and `core.autocrlf` it uses, and probe with `python -I` over scratch trees whether
  each committed blob of those trees keeps its leading `efbbbf` and its CR bytes. Re-decide S1 to S3 on what the
  probe shows.
- **R2 — the proof.** Say whether any built check already compares a planted file's bytes with its committed blob,
  or would go red if a plant's bytes were rewritten on commit, and keep S2's proof by object id only if none does.
- **R3 — the mirrors.** Unit 90's rev-4 dropped its per-line CR strip, held by the built reader: re-read every line of
  this spec that names it. The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
- Unit 92 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-92` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-rev3-brief.md@645b1920f110 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 92; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-92.md@09746a6b859a class=claimed -->

```
# TOOL-dLinkedLibrary-92 — the census fixture commits every planted file byte for byte, and proves it by object id before any plant is graded

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-92-deviation-921.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-92-deviation-921.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
finding **id 7 at HIGH**, report item **H1**. No other id shares the item.

`TOOL-dLinkedLibrary-90` S3 plants BOM-led CRLF CI files, and unit 8 S11's fixture commits each plant
into a scratch repository. Git for Windows sets `core.autocrlf=true` at system and global level, so
`git add` folds every CR LF to LF in the blob. The census reads the blob at the scanned SHA, so on a
Windows node 90's per-line CR strip is never exercised: a `ci_lines` that strips no CR passes 90 AC1 to
AC3, and 90 AC2's red arm, a CR on `- bash: |`, cannot fire.

This unit makes the fixture's scratch repository commit raw bytes, and makes the fixture refuse to run
any plant whose committed blob differs from the bytes it planted. It repairs `TOOL-dLinkedLibrary-90`
and builds one step after it (order 35).

## 2. Scope (IN)

- **S1** — Raw commits. The scratch repository `python adopt_program.py --fixture --plant <case>` builds
  (unit 8 S11) sets `core.autocrlf` to `false` in its own repository config before its first `git add`,
  as `tools/govkit/matrix.py@71f6de99:453` does for its fixture. A repository-level value outranks the system and
  global ones, so the setting holds on every node. Observed by AC1 and AC2.
- **S2** — The round-trip proof. After each plant's commit, and before the census runs over it, the
  fixture compares, for every file the plant wrote, `git hash-object --no-filters <path>` with `git
  rev-parse HEAD:<path>`. On a match it prints `fixture: blob kept <case> <path> bom=<0|1> cr=<n>`,
  `bom` saying whether the planted bytes open `EF BB BF` and `cr` counting the planted CR bytes. On a
  mismatch it exits non-zero, printing `fixture: committed blob differs from planted bytes <case>
  <path>`, and grades no plant. Observed by AC1 to AC3.
- **S3** — Every plant. S1 and S2 cover every case of the fixture, so 90 S3's three trees and every
  later plant holding a CR, a BOM or any other byte git could filter are committed and proved the same
  way. Observed by AC1 and AC3.

## 3. Non-goals (OUT)

- A repo-wide gate that every selftest's scratch repository sets `core.autocrlf=false` or `* -text`: the
  report's left-shift gate, a separate mechanism this unit does not build. It is a follow-up for the
  owner's wrap-up.
- Reading a blob's bytes: S2 compares object ids and reads no blob, so the kit's one bytes reader,
  `read_blobs_at` (`tools/memory-tree/tree_lib.py@dc878549:328`), gains no sibling.
- What the census reads: 90 S1's decoder is unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-90` — S3's BOM-led CRLF plants, which S1 commits as raw bytes and S2 proves kept before 90 AC1 to AC3 grade them (id 7)
- **hands-off** `TOOL-dLinkedLibrary-102` — S1 to S3 with AC1 and AC2, which unit 102's S1 to S3 settle at this unit's pass, §3, §4 and §10, which its S11 to S14 record, and the naming leg at this pass, by its S21 (ids 1, 11, 23, 15, 5, 13, 22, 20)

## 4. Design

### Evidence

- `git config --show-origin --get-all core.autocrlf` on this node printed `true` from both
  `C:/Program Files/Git/etc/gitconfig` and `C:/Users/d41ly/.gitconfig` (PINNED, 2026-10-27).
- A scratch repository under `%TEMP%` on this node, holding `EF BB BF` then `jobs:\r\n  t:\r\n`:
  committed under the inherited `core.autocrlf=true`, `git rev-parse HEAD:b.yml` printed `1e65d824`
  while `git hash-object --no-filters b.yml` printed `38f47949`; re-committed after `git config
  core.autocrlf false`, both printed `38f47949` (PINNED, 2026-10-27). The object id compare tells a
  folded blob from a kept one, and the repository-level setting keeps it.
- `tools/govkit/matrix.py@71f6de99:453` and `tools/branch-reconcile/selftest.py@397df574:58` each set `core.autocrlf` to
  `false` for a scratch repository they commit into.
- Unit 8 S11 (`2026-10-26-spec-TOOL-dLinkedLibrary-8.md:131-133`) builds the fixture as a scratch
  repository with committed files; `tools/memory-tree/adopt_program.py` is absent at base.

### Why the proof and not only the setting

The setting closes the Windows case. A `core.attributesFile` or a planted `.gitattributes` holding
`text` would still fold the bytes, and a plant would grade green over a blob it never held. The S2
compare names that case wherever it happens, so no plant is certified over bytes the census never
read.

### Rollout

Order 35, one step after `TOOL-dLinkedLibrary-90`, beside `TOOL-dLinkedLibrary-91` and
`TOOL-dLinkedLibrary-93`. All three write `adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences
the passes; none reads another's plant. If the pass adds a function, it re-renders the generated map
with `python tools/codebase-map/gen_map.py --write` where its `--check` exits 1, in the pass commit.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S3
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`: the Rollout re-render

### Alternatives rejected

- **A committed `.gitattributes` holding `* -text` in each scratch tree.** It adds a file to every
  plant's tree that the census then scans; the repository config does the same work with no planted
  file, and S2 catches what either misses.
- **Reading each blob back and comparing bytes.** It needs a `<rev>:<path>` bytes read beside
  `read_blobs_at`, which decodes and folds CRLF; the object id compare needs neither.
- **An `od -c` precondition typed into each criterion of 90.** It checks three files by hand once;
  S2 checks every planted file on every run.

## 5. Production-readiness checklist

- security — keeps 90's deny-by-default plants honest on Windows nodes; no census behaviour changes.
- perf / scale — two git calls per planted file.
- error / empty / loading states — a mismatch stops the fixture naming the case and path; a plant
  writing no file prints no line.
- observability — one `fixture: blob kept` line per planted file.
- risks — a node whose attributes fold bytes now fails the fixture loudly instead of passing it.
- testing — AC1 to AC3 over the fixture and a scratch copy.
- migration — none.
- user docs — none under `help/`: the fixture is a developer surface.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs on a node whose global
  `core.autocrlf` is `true`, it prints `fixture: blob kept` with `bom=1` and a non-zero `cr=` for each of
  90 S3's three BOM-led CRLF files, before the census lines 90 AC1 to AC3 read.
  Red when: the blob lost its CRs and the plant is graded anyway.
- **AC2** — When a scratch copy of `adopt_program.py` without S1's config call runs the same plant by
  `python -I`, with `GIT_CONFIG_GLOBAL` pointing at a scratch gitconfig holding `autocrlf = true`, it exits
  non-zero printing `fixture: committed blob differs from planted bytes` and the case and path of 90's
  GitLab plant.
  Red when: a folded blob passes the compare on any node, Linux included.
- **AC3** — When a scratch copy whose S2 compare is absent runs under the same scratch gitconfig, it
  exits 0 and prints no `fixture: blob kept` line, while the unmodified fixture under that gitconfig
  prints one for every planted file.
  Red when: the `blob kept` line prints with no compare behind it.

## 7. Gates

`codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the fixture's object-id compare over every planted file, the failing case staged by a scratch gitconfig with `autocrlf = true` and no repository-level setting · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, id 7 (HIGH, item
  H1).
- rev-2 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.

## 10. Reuse audit

The seam extended is unit 8 S11's fixture scratch repository in `tools/memory-tree/adopt_program.py`,
with the repository setting copied from `tools/govkit/matrix.py@71f6de99:453`. `python
tools/codebase-map/reuse_lookup.py "commit fixture files byte for byte without line ending conversion"`
ranked `fixture`, `build_commit`, `build_fixture` and `check_line`; none is a byte-preserving commit
helper the census fixture could call, so no existing seam fits beyond the fixture being extended. The
one blob reader `read_blobs_at` (`tools/memory-tree/tree_lib.py@dc878549:328`) decodes and folds CRLF, so S2
compares object ids instead of reading a blob.

Recall terms used: `python tools/memory-recall/query.py "how does a fixture scratch repository keep crlf bytes when git autocrlf is set" --terms "fixture scratch repository autocrlf crlf blob cat-file selftest gitconfig line ending census"`
```

### task:reuse

<!-- gov:fact key=cmd:dd13d66e272a:11ec3e338d3d class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-92

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@17e40099aa7b class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:0c070dcaace3:11ec3e338d3d class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-92

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-92-1-prompt-writer.md]
