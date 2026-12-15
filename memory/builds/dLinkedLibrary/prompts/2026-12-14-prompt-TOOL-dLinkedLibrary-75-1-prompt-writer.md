**Serves:** log TOOL-dLinkedLibrary-75
**Caused-by:** TOOL-dLinkedLibrary-75

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-75

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-75 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-1-prompt-writer.md role-sha=05124eca6a8e task-sha=2c9a36e86d41 -->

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
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-75`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:2311fec585af class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-75`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-75.md` (rev-2) to rev-3 at the run
branch's head `a92696c8e`, so its build pass reads every unit it repairs as that unit now stands. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired, carries no row,
and if none is left to build, retire the unit instead, as unit 57 was.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
- **R1 — unit 74 is at rev-6, and building.** Read its spec rev-6 as the contract its pass builds to: its S20, the
  tag sweep this unit's S1 re-reads, is held by the built tree there, and its AC16 carries no row. Re-read S1, S2
  and S3 against that: whether a hyphenated tag the predicate admits survives at the head, and whether the plant
  still guards a class the tree can regress into.
- **R2 — the closed units.** `TOOL-dLinkedLibrary-19` and `-60` are CLOSED: their reuse-tag writers are the code
  this unit's predicate grades. Re-observe each row against that code and their acceptance ledgers.
- **R3 — unit 80 is at rev-4.** It keeps S5 and S6, which re-run this unit's predicate and plant at its own tip;
  say whether its consumes-from bullet still reads true of what this revision keeps, and name a moved mirror in
  the return.
- **R4 — every other row.** Re-observe each remaining row and criterion at `a92696c8e`: a criterion already green
  there carries no row.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
- Unit 75 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-75` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-rev3-brief.md@6c11991d6e61 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 75; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-75.md@ba515da18bd9 class=claimed -->

```
# TOOL-dLinkedLibrary-75 — the reuse-tag sweep reads a hyphenated feature name, and shows its red on a planted tag

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 31 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-75-deviation-751.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-75-deviation-751.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
finding **id 25 at HIGH**, report item **H1**. Ids 12 and 41 bind the same defect at MEDIUM, item M3,
and are items of the minors batch `TOOL-dLinkedLibrary-80`.

`TOOL-dLinkedLibrary-74` S20 rewrites every hyphenated reuse-entry tag `unit.reuse.<feature>-<n>` to the
dotted `unit.reuse.<feature>.<n>`, and its AC16 certifies the sweep with `git grep -nE
'unit\.reuse\.[A-Za-z0-9_]+-[0-9]+'`. That feature class holds no hyphen, so the tag of any hyphenated
feature never matches: `unit.reuse.memory-tree-hygiene-1` survives while AC16 reads green. 25 of the 32
dossiers under `memory/map/features/` carry a hyphenated name (PINNED, `ls memory/map/features/*.md`,
2026-10-27). The same grep prints nothing at base, so AC16 is also green before 74 is built.

This unit runs the sweep with a predicate that reads every feature name the dossiers spell, rewrites what
it finds, shows the predicate's red on a planted hyphenated tag, and gives the reuse-entry check a
durable plant drawn from the same hardest member. It repairs `TOOL-dLinkedLibrary-74` and builds one step
after it (order 31).

## 2. Scope (IN)

- **S1** — The predicate. The sweep's population is `tools` and `memory/map`, and its predicate is
  `git grep -nE 'unit\.reuse\.[A-Za-z0-9_-]+-[0-9]+([^0-9A-Za-z_]|$)' -- tools memory/map`: the feature
  class admits a hyphen, and the part number ends at a character that is not a word character or at the
  end of the line. It matches `unit.reuse.memory-tree-hygiene-1` and `unit.reuse.playbook-1`, and never
  the dotted `unit.reuse.run-gates.2` or the bare `unit.reuse.media-picker`. Observed by AC1 and AC3.
- **S2** — The rewrite. Each tag S1 prints at this pass's tip is rewritten to `unit.reuse.<feature>.<n>`,
  `<feature>` being the longest dossier stem under `memory/map/features/` that the tag's name opens with
  followed by a hyphen, so `unit.reuse.run-gates-turnstile-1` reads `run-gates-turnstile` and part 1. A tag
  that no stem opens is not guessed: it is named in this unit's acceptance ledger and AC2 stays red until
  it is resolved. Observed by AC2.
- **S3** — The durable plant. `reuse_entries.py --fixture --plant hyphen-tag` writes a scratch tree whose
  `memory/map/features/` holds the dossier `memory-tree-hygiene.md` and the part
  `memory-tree-hygiene.1.reuse.toml` with the tag `unit.reuse.memory-tree-hygiene-1`, and runs
  `check_reuse_entries` (`TOOL-dLinkedLibrary-1` S2, as `TOOL-dLinkedLibrary-38` S1 reads a part's stem):
  the part is reported, naming the tag; a twin tree whose part carries `unit.reuse.memory-tree-hygiene.1`
  reports nothing. Observed by AC3.

## 3. Non-goals (OUT)

- Reuse-entry proposal records under `memory/builds/`: a proposal names its part `<feature>.<n>` by
  `TOOL-dLinkedLibrary-60` S3, and the record is history, not a tag reader's input.
- A spec-audit rule that every population grep carries a planted red: the report's left-shift is a
  review-protocol change, outside this build's write set.
- The re-observation at the batch's tip: `TOOL-dLinkedLibrary-80`'s items for ids 12 and 41.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-74` — S20's tag sweep and AC16's population, which S1 re-reads with a hyphen-admitting feature class and S2 completes (id 25)
- **hands-off** `TOOL-dLinkedLibrary-80` — S1's predicate and AC3's scratch plant, which unit 80 re-runs at its own tip for ids 12 and 41
- **hands-off** `TOOL-dLinkedLibrary-86` — S2's remainder rule and part-file stem, S3's plant literal, AC2's population count and §10's recall line, which unit 86 corrects (ids 38, 21, 25, 7, 23, 11 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

- `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md:146` writes the seam's
  destination as `unit.reuse.<feature>-<n>`; `TOOL-dLinkedLibrary-60` S1 admits `<feature>-<n>` as a
  `--name` and composes the part `<feature>.<n>`.
- `TOOL-dLinkedLibrary-1` S2 reports a part whose `tag` is not `unit.reuse.<file stem>`, and
  `TOOL-dLinkedLibrary-38` S1 makes a part's stem `<feature>.<n>`, so a hyphenated tag inside a dotted
  part is a finding of the existing check; S3 plants that case.
- The predicate, probed on 2026-10-27 over six lines with `grep -nE`: it printed
  `unit.reuse.memory-tree-hygiene-1"`, `unit.reuse.playbook-1` and `tag unit.reuse.run-gates-2.`, and not
  `unit.reuse.run-gates.2`, `unit.reuse.media-picker` or `unit.reuse.foo-2fa`. Over `tools memory/map` at
  base it printed nothing, rc 1.

### Files touched (estimate)

- `tools/memory-tree/reuse_entries.py`: S3
- `memory/map/features/`: S2, each part S1 prints
- any file under `tools/` S1 prints: S2

### Alternatives rejected

- **The report's trailing class `([^0-9.]|$)`.** It matches `unit.reuse.foo-2fa`, a feature whose name
  holds a hyphen before a digit; excluding word characters keeps that out and still matches a tag ending a
  sentence.
- **Deriving each stem and grepping it alone.** It reads only stems that exist today, so a tag on a
  feature whose dossier was renamed is never seen.
- **A repository-wide tag gate.** The reuse-entry check already reads every part, which is where a tag
  lives; S3 holds that check to the hardest stem.

## 5. Production-readiness checklist

- security — none: the sweep reads tracked text and rewrites tags.
- perf / scale — one `git grep` over two directories.
- error / empty / loading states — an unresolvable tag is named, never guessed (S2).
- observability — the grep prints each surviving tag with its file and line.
- risks — a tag inside a quoted example is rewritten too; the ledger lists every rewrite.
- testing — AC3's scratch plant and the `hyphen-tag` fixture plant.
- migration — S2's rewrite, in this unit's own commit.
- user docs — none under `help/`: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When `git grep -nE 'unit\.reuse\.[A-Za-z0-9_-]+-[0-9]+([^0-9A-Za-z_]|$)' -- tools memory/map`
  runs at this pass's tip, it prints nothing. Hyphenated feature names are inside its population.
  Red when: a hyphenated tag of any feature, hyphenated stems included, survives in the tree.
- **AC2** — When `grep -n 'unit\.reuse\.'` runs over this unit's acceptance ledger, every tag S1 printed
  before S2 is listed beside the dotted tag it became, and no tag is listed unresolved.
  Red when: a tag no stem opens is rewritten by guess, or left unnamed.
- **AC3** — When the AC1 predicate runs in a scratch git repository under `%TEMP%/rt75`, holding a copy of
  `tools` and `memory/map` with `unit.reuse.memory-tree-hygiene-1`, `unit.reuse.run-gates-2` and
  `unit.reuse.run-gates.2` planted on three lines, it prints the two hyphenated lines and not the dotted
  one; and `python reuse_entries.py --fixture --plant hyphen-tag` reports the part naming
  `unit.reuse.memory-tree-hygiene-1` and reports nothing for the dotted twin.
  Red when: the predicate misses a hyphenated stem, or the check passes a tag that is not its part's stem.

## 7. Gates

`build-index selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/reuse_entries.py · covers AC3 · the `hyphen-tag` plant, the failing case staged by a tag check that compares the tag with the stem's first hyphen-free segment · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  the repaired unit carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung
  3, the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, id 25 (HIGH, item
  H1).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-74` S20's sweep, read with a wider predicate, and
`TOOL-dLinkedLibrary-1` S2's `check_reuse_entries` with its `--fixture --plant` harness, which gains one
plant. `python tools/codebase-map/reuse_lookup.py "rewrite a reuse entry tag to its dotted part stem"`
ranked `stems` (`tools/codebase-map/map_lib.py`), `resolve_entry`, `read_stem` and `render_dotted`, none a
reuse-tag reader or rewriter, so no existing seam fits beyond the two this unit extends.

Recall terms used: `python tools/memory-recall/query.py "how does a census refuse a ci job whose text or credentials come from a block it does not read" --terms "census ci-job refused opaque step credentials default variables block scalar fold header promoted"`
```

### task:reuse

<!-- gov:fact key=cmd:4f3606a725f8:68ce69b66a81 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-75

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@a1bc0fa7bc57 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-74 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:e71327cddb23:68ce69b66a81 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-75

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-75-1-prompt-writer.md]
