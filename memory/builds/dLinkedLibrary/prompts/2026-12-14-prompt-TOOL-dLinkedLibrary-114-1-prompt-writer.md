**Serves:** log TOOL-dLinkedLibrary-114
**Caused-by:** TOOL-dLinkedLibrary-114

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-114

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-114 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-1-prompt-writer.md role-sha=05124eca6a8e task-sha=0c187c08ffe9 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-114`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f6cc3286c91d class=claimed -->

Which single RED rule do S1 and the state table share, and which ledger case makes the New arm's failing case red?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:660cbfbefea1 class=witnessed -->

`````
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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-114`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-114.md` (rev-1) to rev-2 at the run
branch's head `88f70604a`, so a builder can build it as written. Its builder handed the unit back from run
`wf_6bcf12ac-c03` with two defects and changed nothing. The status stays `INPROGRESS`: the unit is dispatched.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
- **R1 — one RED rule.** Section 2 S1 calls a record RED when the ledger row is a red status with a head at or
  after its `Commit` and on `HEAD`'s history. The section 4 state table's third row reads "any other status, head
  descends from `Commit`", which drops the `HEAD`'s-history clause and is wider than a red status. Two inputs get
  different states: a `fail` row whose head descends from the fix but sits off `HEAD`'s history, and a row whose
  status is neither green nor red, such as `skip`. Read the statuses `tools/memory-tree/build_records.py#read_ledger_row`
  and the gate ledger it reads can hold, decide one rule, and state it the same way in S1 and the table. The choice is
  a fork in section 8.
- **R2 — an arm that can be seen red.** The section 7 `New arm:` line stages its failing case as
  `check_red_fix_seen` reading a ledger row's status without its head. In every ledger case S5 lists, the head
  follows the fix, so that break leaves the plant printing PASS and the arm can never be observed red. Add a case to
  S5 and AC1, or to AC2's exit-1 half, whose ledger row reads `ok` or `retried` at a head before its fix, or off
  `HEAD`'s history, and must read OWED. Restate the arm's failing case so that the plant reds under it.
- Verify every precondition of the section 2 table again at the head. The builder probed them at `4943e3f97` and
  found that each held.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1, R2 and this brief in the section 9 rev-2 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
- Unit 114 is at rev-2, and its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-114` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md@29810ff24bde class=claimed -->

```
- Code. A builder runs after this.
- Any spec but unit 114. Name any mirror the revision moves in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-114.md@0f49bb1dc40d class=decided -->

````
# TOOL-dLinkedLibrary-114 — a red fix's leg must be seen green whole at or after its fix before the close meets gates-green

**Status:** INPROGRESS · rev-1 · 2026-12-14 · node a · Tier-2 · base 3ebf5bc6 · streams tooling · order 2 · ratified 2026-12-14

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-prompt-TOOL-dLinkedLibrary-114-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-rev2-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-114-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Round 2 of the closing diff review confirmed, as its finding 2 (HIGH, class
`hand-named-gate-list-green-while-the-bar-reds`), that the red-fix lane admitted the record for
`a28c8c611` and the commits after it while the leg the fix names, `codebase-map kit selftest`, was
still red (`memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`).
Nothing in the lane or the close asks whether a red fix's leg ever ran green again. The leg was a held
self-test, which the close's plain bar holds, so `gates-green` would have met over it.

TOOL-dLinkedLibrary-112 makes the record say what it saw. This unit reads that back. A new verb lists
every red-fix record of a build's range whose leg has not been seen green whole at or after its fix.
The close's `gates-green` item is unmet while it lists one, after the close's own bar has run. The
move into VERIFYING prints the same list, so the main loop asks the owner for the flagged bar before
its one close rather than after it. No pass ever runs a suite for this rule: a held leg is due at
VERIFYING, where the flagged bar runs on the owner's typed opt-in.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at `3ebf5bc67` unless a unit is named:

| Precondition | Where | Built by | The shape this unit relies on |
|---|---|---|---|
| the Rerun forms and their parser | `tools/memory-tree/build_records.py#read_rerun` | TOOL-dLinkedLibrary-112 S2 | `green · run <run id> · head <40-hex>` parses as `("green", run, head)`, `OWED · VERIFYING · <reason>` as `("owed", "VERIFYING", reason)`, any other text as `("legacy", value)` |
| the ledger row | `tools/memory-tree/build_records.py#read_ledger_row` | TOOL-dLinkedLibrary-112 S1 | `(root, leg)` to `{"status", "run", "head"}` from the worktree's `gate-ledger.tsv`, or None |
| the records | `tools/memory-tree/build_records.py#read_records` with `tools/memory-tree/build_records.py#read_red_fix` | TOOL-aNimbleMend-9 | every tracked red-fix record with `Leg`, `Commit`, `Rerun`, `build`, `id` and `malformed` |
| the leg manifest | `tools/memory-tree/routed_commits.py#resolve_leg_manifest` | TOOL-aNimbleMend-15 | the conf's `LEG_MANIFEST`, else `gate-legs.json` beside the run-gates kit; a row whose `chunk` reads `selftests` is a held leg |
| the close's bar item | `tools/unattended/unattended.sh#dod_met`, its `gates-green` arm | TOOL-dDerivedDocket-24 and its line | its MET returns: a `covered` close that ran no bar, a bar exiting 0, and the `land` row of `read_gates_record`; the bar has finished and written the ledger before each |
| the VERIFYING notice | `tools/unattended/unattended.sh#verb_phase` and `tools/unattended/unattended.sh#print_resume_orientation` | TOOL-dAlignedCarrier-6 | each calls `print_selftests_owed` on VERIFYING, report only |
| the sibling-kit call | `tools/unattended/unattended.sh@3ebf5bc6:17663` | the recommendation unit | `resolve_kit_dir "$py" memory-tree build_records.py "$KIT_DIR"`, then `run_bounded "$py" -B …/build_records.py` |

- **S1** — A verb, `build_records.py seen red-fix --build <slug> --base <rev> [--root <path>]`, through
  a new `check_red_fix_seen(root, build, base)`. Its population is every tracked red-fix record of
  `build` whose `Commit` is a descendant of `base` and an ancestor of or equal to `HEAD`. Each record
  is SEEN when its `Rerun` parses green with a head at or after its `Commit` and on `HEAD`'s history,
  or when `read_ledger_row` for its `Leg` reads `ok` or `retried` with such a head. Otherwise it is
  RED when the ledger row is a red status with such a head, and OWED in every other case. Observed by
  AC1 and AC2.
- **S2** — The verb's output and exit. One line per record, then the summary as the last line. Exit 0
  when every record is SEEN, 1 when any is OWED or RED, 2 where git, the records or the manifest
  cannot be read, naming which. Observed by AC1 and AC3.

  ```text
  build-records: red-fix seen · <record stem> · <leg> · <SEEN|OWED|RED> · <held|bar> · <evidence or reason>
  build-records: red-fix seen · <n> record(s) · <s> seen · <o> owed · <r> red
  ```

- **S3** — The close. At each MET return of the `gates-green` arm, a new
  `check_red_fixes_seen` runs the verb with the run's slug and its pinned `base` fact. Exit 1 makes the
  item unmet, `DOD_OUT` holding the verb's lines and one remedy line per state: a held OWED leg is
  paid by the flagged bar, exported into this `--close` only on the owner's typed opt-in, or else the
  run parks the question and hands off with `--handoff <slug> --code owner-decision`; a RED leg, or
  an OWED leg the bar runs, is the run's to fix, its fix taking the lane again. Exit 2 makes it unmet,
  naming what could not be read. Where no memory-tree kit resolves, the item stays met and says that
  no red-fix record can exist. Observed by AC4.
- **S4** — The notice. `verb_phase` on VERIFYING and `print_resume_orientation` at VERIFYING print the
  verb's lines through a new `print_red_fixes_seen`, report only, beside `print_selftests_owed`. A
  verb that cannot run prints that the answer is unknown, never that nothing is owed. Observed by AC4.
- **S5** — A fixture plant, `red-fix-seen`, added to `tools/memory-tree/build_records.py#PLANTS`. In a
  scratch repository holding a base, fix commits of one build after it and a fix before it,
  their records written through the door, and a planted ledger, it runs the verb over: a record
  whose `Rerun` is green; an OWED record the ledger answers `ok` after its fix; an OWED record the
  ledger answers `fail` after its fix; an OWED record of a held leg with no row; and the fix before
  the base, which is outside the population. It prints `build-records: PASS red-fix-seen` or one
  `FAIL` line per case that did not hold. Observed by AC1 and AC2.
- **S6** — The page: `help/red-fix-lane.md` gains the verb, its states and the close's reading of it,
  and `tools/govkit/usage.toml` a `build_records.py#seen` row with its flags. Observed by AC5.

## 3. Non-goals (OUT)

- Writing the Rerun line, or its grammar: TOOL-dLinkedLibrary-112.
- Running a leg, held or not, from the verb, the notice or the close. The close's bar is the one run,
  and the flagged bar is the owner's to start (section 8 F2).
- Setting `GATE_SELFTESTS` anywhere in the driver.
- The protocol's `gates-green` row and the verbs page's close steps, which describe the item. They are
  governance carriers this mandate may not change (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, veto 2), so the
  sentence goes to the owner as a hands-off (section 8 F3).
- Grading a red fix in the commit lane or in hygiene check 31. Neither sees a leg run, and check 31's
  join stays as it is.
- Red-fix records outside the run's range, and records of other builds.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-112` — the `OWED · VERIFYING` and `green · run` forms, `read_rerun` and `read_ledger_row`; without them a record's Rerun is free text and the verb can read only the ledger
- **hands-off** external — one sentence in the `gates-green` row of the unattended protocol's Definition of Done and in the verbs page's Close step 3, naming the red-fix term; an owner turn, filed as an ask at this build's close

## 4. Design

### The verb

`check_red_fix_seen` reads the records through `read_records` and keeps those whose `build` is the
slug and which are not malformed; a malformed one is printed as unreadable and the exit is 2, since
check 31 owns its repair. The range test is `git merge-base --is-ancestor`, called through
`run_git`. A record's state is decided in this order, the first match winning:

| Reading | State |
|---|---|
| `read_rerun` green, head descends from `Commit` and is on `HEAD`'s history | SEEN, evidence `record run <id>` |
| ledger row `ok` or `retried`, head descends from `Commit` and is on `HEAD`'s history | SEEN, evidence `ledger run <id>` |
| ledger row of any other status, head descends from `Commit` | RED, reason `its last run was <status> at <head8>` |
| anything else | OWED, reason the record's own OWED reason, or `no green at or after the fix` for a legacy value |

The `held` or `bar` column reads the leg's manifest row `chunk`. A leg the manifest no longer holds
reads `bar` and is graded the same, since its record still names a fix.

### The close

`check_red_fixes_seen` is one shell function in `tools/unattended/unattended.sh`, called at each
MET return of the `gates-green` arm, after the bar and its ledger write. It resolves
`build_records.py` the way `--recommend` does (the precondition table) and runs it bounded, so a hung
verb cannot hold the close. Because the item is `gates-green`, an override is refused except on the
terms the inherited-red check states, so a red fix whose leg was never seen green cannot be bought
past: the owner's opt-in pays a held leg, a hand-off asks the owner, and a fix pays a red one.

### The notice

`print_red_fixes_seen` calls the same verb and prints its lines with the `unattended:` prefix. It runs
where the flagged bar's decision is made, the move into VERIFYING and a resume there, so a held OWED
leg reaches the owner's opt-in question before the one close.

### What it does not check

- That the ledger is the close's own. It is the worktree's, so a green earned by an earlier bar in
  this worktree counts, which the rule asks for: green whole at or after the fix.
- A red fix recorded on another node and never run here: its green form answers it, its OWED form
  waits for a run on this node.
- That a SEEN leg is still green at `HEAD`. A later red of a pass leg is the close's bar's to find; a
  later red of a held leg is found only when the flagged bar runs.
- A fix commit no record answers: check 31's J1 owns that.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `tools/memory-tree/build_records.py#check_red_fix_seen` | function | `lexicon naming predicates` |
| `seen` | `build_records.py` verb | `docs`, through the `tools/govkit/usage.toml` row |
| `red-fix-seen` | fixture plant, a member of `PLANTS` | AC1 |
| `check_red_fixes_seen` | shell function in `tools/unattended/unattended.sh` | `lexicon naming predicates` |
| `print_red_fixes_seen` | shell function in `tools/unattended/unattended.sh` | `lexicon naming predicates` |

### Rollout

TOOL-dLinkedLibrary-112 builds first, since both write `tools/memory-tree/build_records.py`,
`tools/govkit/usage.toml`, `help/red-fix-lane.md` and the memory-hygiene suite. This build's own
close then reads its red-fix records of the range: those of the held `codebase-map kit selftest`
leg are OWED until the flagged bar runs it green, which is the finding's instance answered by the rule.

### Files touched (estimate)

- `tools/memory-tree/build_records.py`: S1, S2, S5 and the verb's docstring paragraph
- `tools/unattended/unattended.sh`: S3 and S4
- `tools/memory-tree/check-memory-hygiene.test.sh`: the new arm
- `tools/govkit/usage.toml`: S6's row
- `help/red-fix-lane.md`: S6

### Alternatives rejected

- **A new Definition-of-Done item.** It changes the core item count, its floor and the protocol's
  table, all governance carriers (section 8 F1).
- **A J7 in check 31.** The join reads tracked records and history and sees no leg run, so it could
  grade only the Rerun text, which unit 112 already derives.
- **The lander refusing at push.** It runs after the close has written LANDING, so a refusal there
  leaves a record that cannot land.

## 5. Production-readiness checklist

- security — no new write path: the verb reads tracked records, git and one file under the worktree's
  git dir, and the close and the notice print its lines. The manifest read is the one the commit lane
  already makes.
- perf / scale — one verb run per close and per VERIFYING move, bounded; per record a few
  `merge-base` calls and one ledger read.
- error / empty / loading states — no record in the range exits 0 with `0 record(s)`; an unreadable
  population exits 2, and the close is then unmet, never met by default.
- observability — the per-record lines, at the VERIFYING notice and in the close's `DOD_OUT`.
- risks — a held leg the owner declines to run keeps the close unmet; the hand-off is the exit, and it
  is the owner's to decide whether a red fix may land unseen.
- testing — the `red-fix-seen` plant; the close's call sites by the direct reads of AC4, since the
  unattended kit's suites are waived for this build's landing.
- migration — none; legacy records are graded through the ledger alone.
- user docs — `help/red-fix-lane.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/build_records.py --fixture --plant red-fix-seen` runs, it
  exits 0 printing `build-records: PASS red-fix-seen`, the green-record and ledger-`ok` cases read
  `SEEN`, the ledger-`fail` case reads `RED`, the held no-row case reads `OWED · held`, and the fix
  before the base is not printed.
  Red when: a red ledger row or a legacy Rerun reads SEEN, or the base bound is not applied.
- **AC2** — When the `red-fix-seen` plant runs its exit cases, the verb exits 0 over a range whose records
  are all SEEN and 1 over one holding an OWED record, its last line the `red-fix seen` summary.
  Red when: an OWED record leaves the exit at 0.
- **AC3** — When `python tools/memory-tree/build_records.py seen red-fix --build dLinkedLibrary --base 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`
  runs at the pass tip, it prints one line per red-fix record of this build in that range and the
  summary, and the records of the `codebase-map kit selftest` leg read `OWED` or `RED` unless the
  ledger shows that leg green after their fixes.
  Red when: the verb reads the hand-typed Rerun of red-fix 22 as SEEN.
  fixture: the live records under `memory/builds/dLinkedLibrary/build/`, present today.
  figure: DERIVED, every count read from the verb's own summary.
- **AC4** — When `grep -n "check_red_fixes_seen\|print_red_fixes_seen" tools/unattended/unattended.sh`
  runs at the pass tip, it shows `check_red_fixes_seen` before each MET return of the
  `gates-green` arm and `print_red_fixes_seen` beside each `print_selftests_owed` call on VERIFYING,
  and `bash -n tools/unattended/unattended.sh` exits 0.
  Red when: a MET return is reached with no call, or the notice is missing at a resume.
  permission: the unattended kit's self-test suites are waived for this build's landing (the build
  README's rule), so the call sites are observed by this direct read and not by a suite.
- **AC5** — When `grep -n "seen red-fix" help/red-fix-lane.md tools/govkit/usage.toml` runs, the page
  shows the command and its states and the usage file holds the `build_records.py#seen` row.
  Red when: the page or the usage row is missing.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `policy fixtures` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `adopt program selftest` · `adopt instructions selftest` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `docs` · `help page commands` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 · a `--fixture --plant red-fix-seen` call beside the `red-fix-join` one, its failing case staged by `check_red_fix_seen` reading a ledger row's status without its head · none

## 8. Open questions

- **F1 — Which step holds the rule?** Options: (a) the close's `gates-green` arm, after its bar, with
  the VERIFYING notice printing the same list; (b) a new core Definition-of-Done item; (c) a J7 in
  check 31's red-fix join; (d) the lander at push. (b) changes the core item count, its floor and the
  protocol's Definition-of-Done table, a governance carrier (veto 2). (c) reads no leg run, so it
  cannot observe the rule and fails section 1's goal (veto 1). (d) refuses after the close wrote
  LANDING, leaving a record that cannot land (veto 1, AC4's call sites in the close).
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor.
  options: (a) the gates-green arm with the VERIFYING notice · pick: (a) the gates-green arm with the VERIFYING notice · admitted-by: principle.p18
  widens: none · relaxes: none
- **F2 — What does a held leg owe, and when?** Options: (a) the held OWED leg keeps the close unmet
  until the flagged bar, on the owner's typed opt-in, runs it green, or the run hands off for the
  owner; (b) the close meets and names the leg OWED in the wrap-up, as an owed flagged bar is named
  today; (c) the verb or the close runs the held leg. (c) starts a suite without the owner's opt-in,
  which the owner's ruling on the flagged bar refuses (veto 1). (b) lands a red fix nobody saw green,
  the instance this unit closes (veto 1). (a) never starts a suite: it asks the owner.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor; its contract with
  TOOL-dLinkedLibrary-112 is the `OWED · VERIFYING` form, which this F-item consumes as written there.
  options: (a) unmet until seen green or handed off · pick: (a) unmet until seen green or handed off · admitted-by: principle.p18
  widens: none · relaxes: none
- **F3 — Is the protocol's `gates-green` row edited here?** Options: (a) a hands-off to the owner of one
  sentence in that row and in the verbs page's Close step 3, `help/red-fix-lane.md` carrying the rule
  meanwhile; (b) the edit made by this unit. (b) changes a governance carrier, which the delegated
  mandate does not reach (veto 2).
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor.
  options: (a) the carrier sentence handed to the owner · pick: (a) the carrier sentence handed to the owner · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the spec brief 2026-12-14-prompt-TOOL-dLinkedLibrary-114-spec-brief,
  items R1 and R2, closing finding 2 (HIGH) of the review record
  2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2, read at the head `3ebf5bc67`, with
  TOOL-dLinkedLibrary-112 rev-1's Rerun forms as the contract.

## 10. Reuse audit

No existing seam fits a close-time reading of red-fix records: no step of the close or the lane reads
a red-fix record's leg against a run. The seams extended are the record factory's verb table in
`tools/memory-tree/build_records.py#main`, beside `check_red_fix_join`; the records reader
`tools/memory-tree/build_records.py#read_records`; unit 112's `read_rerun` and `read_ledger_row`; the
commit lane's manifest resolver `tools/memory-tree/routed_commits.py#resolve_leg_manifest`; and, in the
driver, the `gates-green` arm of `tools/unattended/unattended.sh#dod_met`, the VERIFYING notice beside
`print_selftests_owed`, and the sibling-kit call `--recommend` already makes. No reuse scout record
names this unit. `python tools/codebase-map/house_index.py`, run at `0305f1b7e`, listed no primitive
over red-fix records or the gate ledger.
The recall query below, started at `0305f1b7e`, printed nothing before this pass returned, so it
answered no why-question here; the regrounding step of `doc.build-method#m7-regrounding` re-runs it from the line below.

Recall terms used: `python tools/memory-recall/query.py "where does the close refuse a red fix whose leg was never seen green after the fix" --terms "red-fix lane gates-green close VERIFYING held leg flagged bar opt-in gate-ledger seen green owed"`
````

### task:reuse

<!-- gov:fact key=cmd:6e30d999b227:8885ef6c978b class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-114

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@196c9ca8ed55 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-102 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````

### task:reuse

<!-- gov:fact key=cmd:833e1a78272f:8885ef6c978b class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-114

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-1-prompt-writer.md]
