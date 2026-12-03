**Serves:** log TOOL-aMendedHold-24
**Caused-by:** TOOL-aMendedHold-24

# gov-prompt-writer handoff — TOOL-aMendedHold-24

<!-- gov:handoff role=gov-prompt-writer build=aMendedHold unit=TOOL-aMendedHold-24 item=- path=memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-1-prompt-writer.md role-sha=05124eca6a8e task-sha=37ccf65294d8 -->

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
- build: aMendedHold
- unit: TOOL-aMendedHold-24 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-24.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:002b170b2874 class=claimed -->

memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:9fd938b6ca2a class=witnessed -->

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
- build: aMendedHold
- unit: TOOL-aMendedHold-24 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-24.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]

This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-24`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
> Revise the spec of TOOL-aMendedHold-24 at rev-2 so that fork F1 carries the owner's resolution
> mark in its own span, with the `ratified` pointer and a revision-log line, and change nothing else
> of its design.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
The owner answered fork F1 in this session on 2026-12-03. Asked "May a suite's exit table gain
exempt: rows for exits that can write no run-log line?", the owner typed "Approve rows", which is
option (a). The builder's pass was refused at commit by the hygiene check 12: a terminal status with
F1 carrying no conforming resolution mark in its own span. `memory/TEMPLATE-SPEC.md` gives the form,
`RESOLVED (owner, 2026-12-03): (a)`, and asks for the `ratified 2026-12-03` pointer on the header
tail. The builder's staged change matches the spec as written, so no scope item, criterion or design
choice moves. The status header stays as the dispatcher left it in the tree.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
1. Each unit of the build README's roster names one leg, or the legs that share one cause, and the
   leg's first failing reading. The spec diagnoses that reading to its cause.
2. The spec says whether the defect is in the product code or in the suite, and why.
3. The fix lands at the cause. Where the product is wrong the product changes; where the suite's
   fixture or expectation went stale against a deliberate product change, the suite changes to
   assert the current contract at least as strictly.
4. A leg that can close only by one of the forbidden moves is not fixed: the spec states the
   evidence, and the unit's outcome is a row of the owner-decision record.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
The leg's argv from `tools/gate-legs.json`, with `{prefix}` = `tools`, run alone exits 1 at the
build's base `41554698f` and 0 at the fix commit. The count of assertions the suite prints at the
fix commit is not below the count at the base. A unit over several legs holds for each of them.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
Each in-scope leg, alone. The pass legs after each unit's commit. No merge bar is run in this build
unless the owner asks for one.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md@ea377a700166 class=claimed -->

```
No speed-up of a slow leg. Not the twelve legs that reach their ceiling alone, nor any leg over
1000 s (PINNED) (TOOL-aDietedBar-1). Not the seven standing owner decisions: `routed commits name a specced unit`, `portability
(shell lines only shrink)`, `shell hygiene (a quoting hazard)`, `slow suites carry the opt-in
block`, `roles catalogue`, `writing practice (records and units)`, `instruction envelopes`. Not
`govkit acceptance matrix`, `routed commits`, `spawn budget` or `leak shapes`, which two sibling
branches own. No charter change.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-24.md@45007102bc95 class=claimed -->

````
# TOOL-aMendedHold-24 — the run-log suite's exit table names the two exits the opt-in cut added below the trap

**Status:** INPROGRESS · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `run-gates run-log line` fails three arms of its exit scan, because the runner gained two
`exit 77` sites below its EXIT trap and the suite's exit table has a row for neither. The table
gains a row for each, and the one that ends the runner gains the arm its row names, so the scan
holds again and the opt-in cut's run-log line is observed for the first time.

## 2. Scope (IN)

- **S1** — The exit table of `tools/run-gates/run-gates.runlog.test.sh` gains one row for the text
  `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77`, count 1, arm `AC2 optin`.
  Observed by AC1.
- **S2** — The table gains one row for the text `exit 77`, count 1, marked `exempt:` as the six
  subshell rows beside it are, naming `check_suite_grant` and TOOL-aWarnedSuite-2. Observed by AC1.
  This row is the subject of fork F1.
- **S3** — `run-gates.runlog.test.sh#check_ac2_honest` gains the arm `AC2 optin`: one bar over a
  manifest of one leg whose script exits 77, with four checks and an `add_arm_seen` call. Observed
  by AC2 and AC3.
- **S4** — `FLOOR_ASSERTIONS` rises from 230 to 234, with its comment line in the house form.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/run-gates/run-gates.sh`. Both exits are the product working as
  TOOL-aWarnedSuite-2 specified, and section 4 says why.
- No change to `run-gates.runlog.test.sh#scan_exit_sites` or `#check_exit_table`. The scan is the
  grader that reads red, and it is right.
- No row deleted or recounted, and no existing check moved.
- No arm for the `GATE_SELFTESTS` hold pass, which reaches the same exit by a second route. One
  observed route arms the row.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 and ended `FAILED (233 assertions)` with three failing checks,
all of `check_ac8_exits`. Each names the same two texts as exits below the trap with no row.

The scan reads every `exit` in command position below the line `trap cleanup EXIT`
(`tools/run-gates/run-gates.sh@4d21462399e0:2798`) and joins each to the table by its trimmed text
and its site count (`tools/run-gates/run-gates.runlog.test.sh@ff722fbe030e:1103`). A text with no
row is reported as unknown.

A probe ran the suite's own `scan_exit_sites` and `check_exit_table` over the live runner on
2026-12-03, outside the suite. It printed 21 sites and exactly the two unknown texts, with no
miscount and no stale row. PINNED, measured 2026-12-03 on node `a`.

| Text | Site | What it is |
|---|---|---|
| `exit 77` | `tools/run-gates/run-gates.sh@4d21462399e0:3587` | the last line of the inline `check_suite_grant` block |
| `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77` | `tools/run-gates/run-gates.sh@4d21462399e0:6664` | the runner's own exit when the opt-in cut a held leg |

Both arrived with commit 6076f42ea, TOOL-aWarnedSuite-2, on 2026-11-17. That commit added the
refusal block to this suite's own head and added no row to its table.

### Product or suite

The defect is in the suite. Its table is the declared inventory of the runner's exits, and it went
stale against a deliberate product change.

The first site is reached only inside a subshell. The block's one call in the runner is `( check_suite_grant … )`
(`tools/run-gates/run-gates.sh@4d21462399e0:3616`), because the block exits to refuse. A subshell
runs no trap of the runner's, which is the class the table's six `exempt:` rows already name.

The second site is a real end of the runner. A leg that exits 77 is counted into `optins`
(`tools/run-gates/run-gates.sh@4d21462399e0:4641`), a green verdict with any such leg becomes
`REFUSED` (`tools/run-gates/run-gates.sh@4d21462399e0:6292`), and the runner exits 77. The EXIT
trap covers it, so it owes a run-log line, and no arm of the suite has ever read that line.

### The fix

Two rows join the table, in its TAB-separated form:

| Text | Count | Third field |
|---|---|---|
| `exit 77` | 1 | `exempt: check_suite_grant's refusal, called only in the hold pass's ( … ) subshell, from TOOL-aWarnedSuite-2, which runs no trap of the runner's` |
| `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77` | 1 | `AC2 optin` |

The arm join owes every non-exempt row an arm that ran and saw its line, so the second row brings
its arm. In `check_ac2_honest`, beside the other honest-verdict bars and with its fixture script
under the same `$hv` directory outside the scratch clone:

1. Write a script that exits 77, and a manifest `ac2-optin` of one leg running it.
2. Run one bar over it with `run_bar`, with no `GATE_SELFTESTS` and no `CLAUDECODE`.
3. Check four things: the bar exits 77, the journal grew by one line, the line's `verdict` reads
   `REFUSED`, and its `rc` reads 77.
4. Call `add_arm_seen "AC2 optin"` under the same guard form the neighbouring arms use.

The leg-exits-77 route is chosen over the hold pass because it needs no session id, no grant file
and no tracked carrier in the scratch clone. The leg is counted into the bar's leg lines before its
result is read (`tools/run-gates/run-gates.sh@4d21462399e0:4579`), so the bar is not the empty one
that exits 2.

The floor moves with the four checks, 230 to 234, and its comment gains one line naming this unit.

### The exit-table probe

The probe below reads the suite's own table and scan and runs no arm. Saved under the run's scratch
directory as `exits-probe.sh` and run from the repository root, it is the direct check of S1 and S2.

```bash
#!/usr/bin/env bash
WORK=$(cd "$(dirname "$0")" && pwd)
T=tools/run-gates/run-gates.runlog.test.sh
eval "$(sed -n '/^scan_exit_sites() {/,/^check_ac8_exits() {/p' "$T" | sed '$d')"
check_exit_table tools/run-gates/run-gates.sh
echo "sites=$EXIT_SITES unknown=${EXIT_UNKNOWN:-none} miscount=${EXIT_MISCOUNT:-none} stale=${EXIT_STALE:-none}"
```

### Alternatives rejected

- Moving the inline block above the trap line, where the scan does not read. The block would leave
  the scan's sight with no row, which is the grader routed around.
- Editing the block so its last line is not an `exit`. It is a byte-identical copy of
  `tools/lib/suite-grant.sh`, held by the resolver suite's parity table.
- Teaching the scan to drop exits inside a function that is only called in a subshell. The scan
  reads text, not call sites, and a rule that guesses them would hide the next real exit.

### Files touched (estimate)

- `tools/run-gates/run-gates.runlog.test.sh`

## 5. Acceptance criteria

- **AC1** — When `bash exits-probe.sh` of section 4 runs from the repository root, it prints
  `sites=21 unknown=none miscount=none stale=none`.
  Red when: either row is absent or miscounted, where the base prints both texts under `unknown`.
  - `figure:` PINNED. 21 was measured on 2026-12-03 and moves only if the runner is edited, which
    this unit does not do.
- **AC2** — When `grep -c 'add_arm_seen "AC2 optin"' tools/run-gates/run-gates.runlog.test.sh`
  runs, it prints `1`.
  Red when: the row names an arm that nothing registers, where the arm join reports `[AC2 optin]`.
- **AC3** — When the leg runs alone at the fix commit, its log holds no `FAIL AC2` line for the
  `ac2-optin` bar: the bar exits 77 and writes one line whose `verdict` is `REFUSED` and whose `rc`
  is 77.
  Red when: the fixture leg exits 0, where the bar exits 0 and the first of the four checks fails.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
- **AC4** — When `grep -c '^FLOOR_ASSERTIONS=234$' tools/run-gates/run-gates.runlog.test.sh` runs,
  it prints `1`, and the leg alone at the fix commit ends `PASS (237 assertions)` with exit 0.
  Red when: an arm stops asserting, where the count falls under the floor.
  - `permission:` the main loop reads the leg's last line.
  - `figure:` DERIVED. 237 is the base run's 233 plus the four checks of S3, and both last lines
    are read from the two runs' own logs.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix
commit, with 237 assertions against 233. Both readings land under `build/`.

`run-gates run-log line` · `profile-bar selftest` · `measure-legs selftest` · `run-gates turnstile` · `run-gates adopter e2e` · `pre-push run-log line` · `policy fixtures`

New arm: tools/run-gates/run-gates.runlog.test.sh · covers AC3 · the fixture leg's script changed to exit 0, where the bar exits 0 and the arm's first check fails, or the row of S1 removed, where the scan names its text unknown · the floor 230 to 234

## 7. Open questions

- **F1 — May the table gain an `exempt:` row for the block's `exit 77`?**
  The build's rule allows no new exemption without the owner's explicit approval, and the suite's
  own word for a row that names no arm is `exempt:`. The row of S2 is such a row. Its ground is the
  one the six rows beside it state: the exit is reached only inside a subshell, which runs no trap
  of the runner's, so no run-log line exists for an arm to read.
  - (a) Add the row of S2 and the armed row of S1 with its arm. The leg goes green and checks four
    things more than at the base.
  - (b) Add neither row and list the leg in the owner-decision record with section 4 as its
    evidence.
  - (c) Add the armed row and its arm alone. The leg stays red on the one text `exit 77`, and that
    text goes to the owner-decision record.

  Recommendation: (a). The row classifies an exit that can write no line; it excuses no check the
  leg makes today, and the scan still reports any second site of the same text as a miscount. This
  run holds no mandate, so the pick is the owner's.

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the suite's own exit table and its arm registry, `ARMS_SEEN` with `add_arm_seen`, in
`tools/run-gates/run-gates.runlog.test.sh`; the unit adds two rows and one arm in the forms already
there and builds no mechanism. `tools/codebase-map/reuse_lookup.py "the runner's exits below the trap
joined to a table of rows by text and count"` ranked only generic row helpers of other suites, so
no shared seam exists outside this file. Recall returned the build's own roster row and the
TOOL-aWarnedSuite-2 records for the opt-in cut.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
````

### task:reuse

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@ff27ae1363f5 class=claimed -->

```
each leg's own suite and the code it grades, argv from tools/gate-legs.json; the alone-run driver memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.py; no new mechanism is planned.
```

### card:route

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@ff27ae1363f5 class=claimed -->

```
- build: aMendedHold
- unit: TOOL-aMendedHold-24 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-24.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
```

### allowance

- memory/builds/aMendedHold/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-24-1-prompt-writer.md]
