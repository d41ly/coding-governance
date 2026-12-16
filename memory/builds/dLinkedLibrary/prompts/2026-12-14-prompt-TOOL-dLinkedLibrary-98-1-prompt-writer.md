**Serves:** log TOOL-dLinkedLibrary-98
**Caused-by:** TOOL-dLinkedLibrary-98

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-98

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-98 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-1-prompt-writer.md role-sha=05124eca6a8e task-sha=d6b2fb1f28c7 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-98`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:5d82d5fd658b class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-98`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-98.md` (rev-1) to rev-2 at the run
branch's head `4b5a63a17`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds, or whose subject no unit builds, carries no row, and if none is left
to build, retire the unit instead, as units 92 and 99 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
- **R1 — unit 96 is at rev-4, committed at `aa5f5875c`.** Its rev-4 keeps only its S15 and holds no row for its S5,
  S6 or S8, nor for its AC6 or AC8: unit 90 at rev-4 built no `ci_lines`, no decode walk exists, and
  `tools/memory-tree/tree_lib.py#read_blobs_at` has no `raw` keyword, nor does the census read through it. Read at
  the head how `tools/memory-tree/adopt_program.py#read_ci_jobs` and its callers get a CI file's text, and re-decide
  S1 to S4 of this unit on what the tree holds. A row that only extends the filter-free blob and the raw compare of unit 96 has no subject.
- **R2 — the finding.** If the defect this unit's finding names still reaches the census by the route the tree does
  build, say so in section 8 as a fork, resolved under the delegated mandate: keep a row that closes it against the
  built route, or retire it with the reason. Probe with `python -I` over scratch trees under `%TEMP%/<short>` where
  a reading decides it.
- **R3 — the mirrors.** Say whether its consumes-from edge to unit 96 and its hands-off edge to unit 101 still read true of what this revision keeps, and name every moved
  mirror in the return, unit 102's among them.

- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
- Unit 98 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-98` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md@ec08ddddab94 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 98; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-98.md@a5f93910bd89 class=claimed -->

```
# TOOL-dLinkedLibrary-98 — the raw blob read is observed over a blob proved to hold its CR LF bytes

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-98-deviation-981.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-98-deviation-981.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 10 at HIGH**, report item **H2**. Id 29 shares the item and is its own unit,
`TOOL-dLinkedLibrary-101`.

Id 10 is the grounding half of the item. `TOOL-dLinkedLibrary-96` AC8 commits a blob holding `EF BB BF`,
CR LF line ends and a byte `FF` into its own scratch repository and asserts that `read_blobs_at` with
`raw` returns "exactly the committed bytes". It never says how the CRs reach the blob. On this node the
system and global git configs set `core.autocrlf=true`, and git drops every CR at `git add`, the `FF`
byte notwithstanding. The committed blob then holds no CR, and a `raw` mode that still folds CR LF
returns exactly the committed bytes: AC8 certifies CR preservation it never exercised.

This unit writes AC8's blob with every filter off, proves the CRs are in the object before the read, and
compares the raw return with the bytes written rather than with the blob. It repairs
`TOOL-dLinkedLibrary-96` and builds one step after it (order 38).

## 2. Scope (IN)

- **S1** — The blob, written filter-free. AC8's probe writes its bytes to a file in a scratch repository
  made by `tempfile.mkdtemp` under a short absolute scratch root, stores them with `git hash-object -w
  --no-filters <file>`, enters the object with `git update-index --add --cacheinfo 100644,<oid>,<path>`
  and commits. No `git add` touches the bytes, so neither `core.autocrlf`, `core.attributesFile` nor a
  `.gitattributes` can fold them. The probe cleans up the directory after the read. Observed by AC1.
- **S2** — The precondition. Before `read_blobs_at` is called, the probe reads the object with `git
  cat-file -p <rev>:<path>` as bytes and asserts it equals the bytes written, `\r\n` count included: the
  written bytes are `EF BB BF`, `jobs:\r\n`, `# `, `FF`, `\r\n` and `  t:\r\n`, three CRs, each before an
  LF. A failed precondition stops the probe naming it, and no raw verdict is printed. Observed by AC1 and
  AC2.
- **S3** — The compare. `read_blobs_at(root, [(rev, path)], raw=True)` must return the bytes written, held
  in memory by the probe, and the probe prints the CR count of the return, `cr=3`. Observed by AC1.
- **S4** — The record. 96's acceptance ledger carries an amendment line citing this unit, re-answering
  96 AC8 with S1 to S3's observation and its `cr=3`. Observed by AC3.

## 3. Non-goals (OUT)

- The staged red that a folding `raw` branch must fail, and the default path's own discriminating blob:
  id 29, `TOOL-dLinkedLibrary-101`, which reads this unit's blob.
- A fixture-builder check that every scratch repository a criterion commits into sets
  `core.autocrlf=false`: the report's left-shift, a separate mechanism; unit 92 S1 covers the
  `adopt_program.py --fixture` repository only.
- Changing `read_blobs_at`: 96 S8 builds `raw`; this unit corrects how it is observed.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S8's `raw` keyword and AC8's probe, which S1 to S3 observe over a blob proved to hold its CRs (id 10)
- **hands-off** `TOOL-dLinkedLibrary-101` — S1's filter-free blob and S2's precondition, which unit 101 reuses for its staged folding copy and its no-`FF` default-path blob (id 29)

## 4. Design

### Evidence

- `git config --show-origin --get-all core.autocrlf` on this node printed `true` from both
  `C:/Program Files/Git/etc/gitconfig` and `C:/Users/d41ly/.gitconfig` (PINNED, 2026-10-27).
- The report's skeptic committed `EF BB BF jobs:\r\n# FF\r\n  t:\r\n` in a scratch repository and `git
  cat-file -p HEAD:f.yml | od -c` showed no `\r` (finding ids 10 and 29).
- `tools/memory-tree/tree_lib.py@dc878549:328` defines `read_blobs_at`; its default path at `:364` decodes UTF-8 and
  applies `.replace("\r\n", "\n")`, and returns None on `UnicodeDecodeError`.
- 96 AC8 (`2026-10-27-spec-TOOL-dLinkedLibrary-96.md`, AC8) names CR LF line ends and sets no config and
  checks no precondition.

### Why `--no-filters` and not only `core.autocrlf=false`

A repository-level `core.autocrlf=false` outranks the system and global values, which is what unit 92 S1
relies on. It does not reach a `core.attributesFile` naming `text`, which folds at `git add` too.
`hash-object --no-filters` writes the object from the bytes as given, so S1 holds on every node, and S2's
precondition names any other path that loses a byte.

### Rollout

Order 38, one step after `TOOL-dLinkedLibrary-96`. The pass writes no product code: it runs S1 to S3's
probe by `python -I -c` and writes S4's line, and `TOOL-dLinkedLibrary-101`'s pass follows it.

### Files touched (estimate)

- `memory/builds/dLinkedLibrary/build/`: S4's amendment line and this unit's acceptance ledger

### Alternatives rejected

- **Comparing the raw return with the committed blob.** It is the defect: a folded blob and a folding
  reader agree.
- **An `od -c` reading typed into the criterion by hand.** S2 compares bytes in the probe itself and
  stops it on a mismatch.

## 5. Production-readiness checklist

- security — keeps 90's and 93's CR handling honest: 96 S8's raw read is the bytes `ci_lines` strips and
  scans.
- perf / scale — one scratch repository, three git calls.
- error / empty / loading states — a blob missing its CRs stops the probe naming the precondition.
- observability — the probe prints the CR count of the raw return.
- risks — none beyond the probe: no product code changes.
- testing — AC1 to AC3 by the probe and a ledger grep.
- migration — none.
- user docs — none under `help/`: no behaviour changes.

## 6. Acceptance criteria

- **AC1** — When the probe of S1 to S3 runs by `python -I -c` on a node whose global `core.autocrlf` is
  `true`, the precondition holds, `git cat-file -p` returns the three-CR bytes written, and
  `read_blobs_at` with `raw=True` returns those bytes, printing `cr=3`.
  Red when: the blob or the raw return holds fewer CRs than were written.
  figure: PINNED, three CRs in the written bytes.
- **AC2** — When the same probe runs with S1's `hash-object --no-filters` replaced by a plain `git add`
  under the inherited `core.autocrlf=true`, it stops at S2's precondition and prints no raw verdict.
  Red when: the probe reaches a verdict over a blob that lost its CRs.
- **AC3** — When `grep 'TOOL-dLinkedLibrary-98'` runs over 96's acceptance ledger, it prints the line
  re-answering 96 AC8 with `cr=3`.
  Red when: 96 AC8 stands answered over a folded blob.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does the blob keep its CRs?** Options: (a) `git config core.autocrlf false` in the scratch
  repository before `git add`; (b) `git hash-object -w --no-filters` with `update-index --cacheinfo`.
  Both are the report's. (a) leaves an attributes file able to fold; (b) satisfies every criterion
  either does and leaves no follow-up. RESOLVED (agent, 2026-10-27, delegated): (b), S1. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 10 (HIGH, item
  H2, which id 29 shares).

## 10. Reuse audit

The seam extended is 96 AC8's probe of `read_blobs_at` (`tools/memory-tree/tree_lib.py@dc878549:328`), the kit's
one `<rev>:<path>` bytes reader. `deviation_join.py`'s `check_blob_reader` (`:1450`) builds a scratch
repository through its `Fixture.write_commit` and reads no CR, so it proves nothing about folding.
`python tools/codebase-map/reuse_lookup.py "write a git blob without line ending conversion"` ranked
`git`, `write`, `write_text` and `run_git`, none a filter-free object writer, so no existing seam fits
beyond the probe being corrected.

Recall terms used: `python tools/memory-recall/query.py "how does a scratch repository keep crlf bytes for a raw blob read" --terms "read_blobs_at raw crlf autocrlf scratch repository hash-object no-filters cat-file od precondition"`
```

### task:reuse

<!-- gov:fact key=cmd:b79ecfc5f358:d4f91b314494 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-98

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@a0fd1eec32b7 class=claimed -->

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

<!-- gov:fact key=cmd:47152eee190a:d4f91b314494 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-98

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-1-prompt-writer.md]
