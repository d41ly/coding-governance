**Serves:** log TOOL-aMendedHold-26
**Caused-by:** TOOL-aMendedHold-26

# gov-prompt-writer handoff — TOOL-aMendedHold-26

<!-- gov:handoff role=gov-prompt-writer build=aMendedHold unit=TOOL-aMendedHold-26 item=- path=memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-1-prompt-writer.md role-sha=05124eca6a8e task-sha=79fbdff2fff8 -->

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
- unit: TOOL-aMendedHold-26 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-26.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-26`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b5f5104c38e6 class=claimed -->

memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:efc95d0d4122 class=witnessed -->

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
- unit: TOOL-aMendedHold-26 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-26.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]

This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-26`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

```
> Revise the spec of TOOL-aMendedHold-26 at rev-2 so that its files-touched section names the
> generated files the builder's divergence lists and says the pass regenerates the codebase map,
> and change nothing else of its design.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

```
DIVERGENCE: spec section 4 "Files touched (estimate)" lists only `tools/branch-reconcile/selftest.py`, but the pre-commit hook refuses the commit without a regenerated codebase map. Adding the module-level `seed_skeleton_links` (S1) changes the symbol inventory, and the hook's freshness check answered `FAIL test_generated_artifacts_are_fresh` / `STALE symbols.json — regen: python tools/codebase-map/gen_map.py --write`. The section would have to name `memory/map/generated/symbols.json` (plus whatever else `gen_map.py --write` re-renders under `memory/map/generated/` for a new function in that file) and say the pass runs that regen. It should also name `memory/builds/aMendedHold/README.md`, whose roster row the hook re-renders from the status header (as every sibling pass commit carries). The only alternative is a nested function, which contradicts S1 and AC1. Nothing else in the spec failed: the cited lines 663, 705 and 1357, `check_holds_file`, the floor of 96 and the untouched product all hold on the tree. Nothing is committed and the tree is as the builder found it.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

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

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

```
The leg's argv from `tools/gate-legs.json`, with `{prefix}` = `tools`, run alone exits 1 at the
build's base `41554698f` and 0 at the fix commit. The count of assertions the suite prints at the
fix commit is not below the count at the base. A unit over several legs holds for each of them.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

```
Each in-scope leg, alone. The pass legs after each unit's commit. No merge bar is run in this build
unless the owner asks for one.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md@617aa6cbb106 class=claimed -->

```
No speed-up of a slow leg. Not the twelve legs that reach their ceiling alone, nor any leg over
1000 s (PINNED) (TOOL-aDietedBar-1). Not the seven standing owner decisions: `routed commits name a specced unit`, `portability
(shell lines only shrink)`, `shell hygiene (a quoting hazard)`, `slow suites carry the opt-in
block`, `roles catalogue`, `writing practice (records and units)`, `instruction envelopes`. Not
`govkit acceptance matrix`, `routed commits`, `spawn budget` or `leak shapes`, which two sibling
branches own. No charter change.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-26.md@789bb92362b2 class=claimed -->

````
# TOOL-aMendedHold-26 — the skeleton arm plants a junction where the node cannot make a symlink, so its outside-target check runs

**Status:** INPROGRESS · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 25

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `branch-reconcile selftest` passes every assertion it runs and still exits 1, because it
runs 95 and its floor is 96. The one that does not run needs a link to a directory outside the
worktree, and this node cannot create a symlink. The arm plants a directory junction there instead,
which the node can make and the product's contract names, so the assertion runs and the floor holds
unchanged.

## 2. Scope (IN)

- **S1** — `tools/branch-reconcile/selftest.py` gains a module-level function
  `seed_skeleton_links`, which plants the skeleton's links under a directory and answers whether a
  link to the outside target now stands: the two symlinks where the node makes them, else on win32
  one junction to the outside target. Observed by AC1.
- **S2** — `selftest.py#arm_remover` plants its links through that function, in both of the
  worktrees that hold a skeleton, and keeps its skip branch for a node that can make neither.
  Observed by AC1 and AC3.
- **S3** — `ASSERTION_FLOOR` stays 96, and `tools/branch-reconcile/branch_reconcile.py` does not
  move. Observed by AC2.

## 3. Non-goals (OUT)

- No change to the floor check or to what it counts. A skipped check stays uncounted.
- No edit to the product. `branch_reconcile.py#check_holds_file` already passes over a junction,
  and section 4 holds the probe.
- No removal of the skip branch. A POSIX node that refuses a symlink still records the check as
  skipped, as TOOL-dSweptBranches-17 specified.
- The line `the recovery manifest could not be written` in the leg's log is not a failure and is
  not touched. Section 4 says what prints it.
- No shared junction helper across kits, and no speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 and printed four lines. The last reads `95 passed, 0 failed (95
assertions, floor 96)`, and the one above it reads `1 skipped, not counted`, naming `a skeleton
link's outside target survives — this node cannot create a symlink`.

The roster's first reading, the recovery-manifest line, is the product's refusal printed by an arm
that asks for it. `selftest.py#arm_minor` writes a file where the manifest directory goes
(`tools/branch-reconcile/selftest.py@c5daa4bcf742:1159`) and owes exit 2 with nothing deleted. That
check passes.

The failure is the floor (`tools/branch-reconcile/selftest.py@c5daa4bcf742:1357`). `arm_remover`
plants two symlinks inside a skeleton, one of them to a scratch directory outside the worktree
(`tools/branch-reconcile/selftest.py@c5daa4bcf742:663`). Where `os.symlink` raises, the arm appends
to `SKIPPED` and runs no check (`tools/branch-reconcile/selftest.py@c5daa4bcf742:705`). The floor
compares executed checks alone, so a node that skips one sits at 95.

The skip arrived with commit ddf8981fe, TOOL-dSweptBranches-17, and the floor rose from 92 to 96
with commit b7be73e43, TOOL-dSweptBranches-23, both on 2026-10-13. The count of 96 holds only on a
node that makes the symlink. Node `a` is Windows with no symlink privilege, so the leg cannot pass
there.

### Product or suite

The defect is in the suite. The product's rule is written for both link kinds: `check_holds_file`
passes over any reparse point as well as any symlink
(`tools/branch-reconcile/branch_reconcile.py@68954291a5f7:1056`), and its docstring says it follows
no link and no junction. The arm's fixture offers one of the two kinds, and that one is the kind a
Windows node without the privilege cannot make. A junction needs no privilege, and it is the link a
package store makes on Windows.

A probe on 2026-12-03 built the skeleton's path with one junction to an outside directory holding
`index.js`, then called the product's own `check_holds_file` and `run_rm` on it. The node refused a
symlink and made the junction. `check_holds_file` answered `False`, `run_rm` returned 0, the
skeleton was gone, and `index.js` survived. PINNED, measured on node `a`. So the check the arm skips
passes on this node once its fixture exists.

### The fix

The link planting moves out of the nested `build_skeleton_remover` into one module-level function:

```python
def seed_skeleton_links(d, outside):
    """Plant the skeleton's links under <d>. -> True when a link to <outside> stands."""
```

It tries the two `os.symlink` calls the arm makes today. On `OSError`, and only where
`sys.platform == "win32"`, it calls `_winapi.CreateJunction(str(outside), str(d / "store"))` and
answers `True`; a second `OSError` there, or any other platform, answers `False`. The remover
appends that answer to `linked`, as it appends `True` or `False` today.

Nothing else of the arm moves. The check `a skeleton link's outside target survives the removal`
then runs on this node, the count reads 96, and `SKIPPED` is empty. The arm's two neighbouring
checks, `an empty skeleton of links is removed` and `a skeleton holding a regular file is kept`,
run over a real link on Windows for the first time; the probe above covers the first, and the
second keeps a directory whose regular file decides it.

The function is module-level so a probe can call it without running the arm:

```python
import importlib.util, os, pathlib, sys, tempfile
spec = importlib.util.spec_from_file_location("br_selftest", "tools/branch-reconcile/selftest.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
base = pathlib.Path(tempfile.mkdtemp(prefix="sl-", dir=sys.argv[1]))
outside = base / "store"; outside.mkdir(); (outside / "index.js").write_text("x\n")
d = base / "skeleton"; d.mkdir()
got = m.seed_skeleton_links(d, outside)
link = d / "store"
print(got, os.path.islink(link) or os.path.isjunction(link), os.listdir(link))
m.remove_tree(str(base))
```

Saved under the run's scratch directory as `links-probe.py`, it takes one argument, an existing
directory to work in.

No help page moves. `help/` names no arm of this suite.

### Alternatives rejected

- Counting a declared skip toward the floor. The leg would go green while checking what it checks
  today, by an edit to its own floor check.
- Lowering the floor to 95, or a per-platform floor. Both lower what a node must run.
- Listing the leg for the owner as unable to close. A fixture the node can build exists, so the leg
  can close inside the rules.
- `cmd /c mklink /J`, the form `tools/govkit/selftest.py` uses. It spawns a process where the
  standard library has the call.

### Files touched (estimate)

- `tools/branch-reconcile/selftest.py`

## 5. Acceptance criteria

- **AC1** — When `python links-probe.py` of section 4 runs on node `a` with a work directory, it
  prints `True True ['index.js']`.
  Red when: the function has no junction branch, where it prints `False` first; at the base the
  suite has no such function and the probe raises `AttributeError`.
  - `fixture:` a win32 node that refuses `os.symlink`, which node `a` is. On a node that makes the
    symlink the same line prints through the first branch.
- **AC2** — When `grep -c '^ASSERTION_FLOOR = 96$' tools/branch-reconcile/selftest.py` runs, it
  prints `1`, and `git diff --numstat 41554698f -- tools/branch-reconcile/branch_reconcile.py`
  prints nothing.
  Red when: the floor is lowered or the product is edited.
- **AC3** — When the leg runs alone at the fix commit, it exits 0, its last line reads `96 passed, 0
  failed (96 assertions, floor 96)`, and no line of its log holds `skipped, not counted`.
  Red when: the junction is not planted, where the base reads 95 assertions and one skip.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED. Both counts are read from the two runs' own last lines.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with 96 assertions
against 95. Both readings land under `build/`. The unit adds and moves no arm: the check that was
skipped is the arm, and the floor is red at the base.

`branch-reconcile selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/branch-reconcile/selftest.py#arm_remover` and its `linked` list, which already
decides between the check and the skip; the unit gives it a second way to plant the link.
`tools/codebase-map/reuse_lookup.py "a fixture link to a directory outside the worktree on a node
that cannot create a symlink"` ranked the generic fixture builders of other suites and no link
helper. A search of `tools/` for junction makers found the same one-line standard-library call in
`tools/runlog/selftest.py` and `tools/run-gates/measure_legs.py`; each kit is copy-installed and
carries its own, so no shared helper exists to extend. Recall returned TOOL-dRenderedAnchor-7, which
states the rule this unit applies: a runner makes a junction without a privilege, and a skip there
is a gate that cannot go red.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
````

### task:reuse

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@8b1ad4b7bf25 class=claimed -->

```
each leg's own suite and the code it grades, argv from tools/gate-legs.json; the alone-run driver memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.py; no new mechanism is planned.
```

### card:route

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@8b1ad4b7bf25 class=claimed -->

```
- build: aMendedHold
- unit: TOOL-aMendedHold-26 · spec memory/builds/aMendedHold/spec/2026-12-03-spec-TOOL-aMendedHold-26.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
```

### allowance

- memory/builds/aMendedHold/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/aMendedHold/prompts/2026-12-03-prompt-TOOL-aMendedHold-26-1-prompt-writer.md]
