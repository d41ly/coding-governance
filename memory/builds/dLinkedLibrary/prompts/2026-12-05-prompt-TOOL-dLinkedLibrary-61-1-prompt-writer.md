**Serves:** log TOOL-dLinkedLibrary-61
**Caused-by:** TOOL-dLinkedLibrary-61

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-61

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-61 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md role-sha=05124eca6a8e task-sha=5a624c8bfbe1 -->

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
- unit: TOOL-dLinkedLibrary-61 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-61`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f029f7596eb6 class=claimed -->

Frame the gov-spec-writer's revision of TOOL-dLinkedLibrary-61 to rev-3 per its revision brief K1 to K3: S1 and S3 already built by TOOL-dDeclaredLoop-42's run_tree_kill_py, S2 re-grounded on gotchas.py#run_bounded as unit 49 built it, every bare citation re-cited.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:e750ad2bd9a9 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-61 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-61`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md` (rev-2, base
`5fede642`) so it can be built as written at HEAD. The kill it plans to extract was extracted by another
build, and the bound it repairs was built by TOOL-dLinkedLibrary-49 (CLOSED at `da6a6f4c2`). Fold each item
below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and
record it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
- **K1 — the kill block as TOOL-dDeclaredLoop-42 extracted it.** `tools/lib/run_tree_kill.py` is the
  canonical of a block marked `# >>> run_tree_kill_py` / `# <<< run_tree_kill_py`;
  `tools/run-gates/regen.py` and `tools/loop/loop_witness.py` already carry it inline, and
  `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS` already holds the `run_tree_kill_py` row, which finds
  every carrier by its marker. S1 (wrap `regen.py`'s kill) and S3 (add a row) are therefore built already:
  drop them or restate them as observations, rename the block `tree_kill_py` to `run_tree_kill_py`
  throughout, restate AC2 against the existing row grading `gotchas.py`'s new copy, and trim Files touched to
  what is still written. Re-read §4's alternatives and §8 F2 against the extracted canonical.
- **K2 — the bound as TOOL-dLinkedLibrary-49 built it.** Read `tools/memory-tree/gotchas.py#run_bounded`
  (a `subprocess.run` with `capture_output=True` and `timeout`, returning None past the bound, its
  docstring naming this unit), `#derive_observe_verdict` and `#cmd_observe`, and the selftest arms unit 49
  added for a usage leg and a hang leg. Restate S2 as the body of `run_bounded` replaced (file-routed
  `Popen`, `run_tree_kill` on `TimeoutExpired`, still returning None so `derive_observe_verdict` reads
  `past <n>s` unchanged), and AC1 against the verdict text unit 49 prints. Say whether unit 49's hang arm
  already stages AC1's child-only failing case, or whether the `observe-tree-hang` grandchild case is new.
- **K3 — citations and legs.** §1, S1, S3, §4's evidence and §10 cite bare `:NNN` and `file:NNN` spans
  (`regen.py`, `resolve-python.test.sh`, `kit.toml`): re-cite each as `path#symbol`, a marker, a quoted
  line or blob-pinned. Touch no `KIT_*_VERSION` constant and no `gov:kit` marker: the lander mints versions
  (`tools/push-main.sh` head comment). Re-derive §7's leg line from the guards `tools/gate-legs.json`
  declares for Files touched, and state the new selftest arm's wall-clock against the `gotchas selftest`
  leg's manifest `ceiling`. Re-read the edges to TOOL-dLinkedLibrary-49, -67 and -74.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
- The spec is at rev-3, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-61` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md@a1f67d092514 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-67 and -74 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md@71665f636d3b class=claimed -->

```
# TOOL-dLinkedLibrary-61 — `--observe` kills the process tree at its bound and routes each run's output to a file

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 7 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-61-deviation-611.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-61-deviation-611.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H5**. No other id shares the item. The skeptic judged the
finder's fix unsound and corrected it; this unit builds the correction.

`TOOL-dLinkedLibrary-49` S2 bounds each run of `gotchas.py --observe` by the leg's `ceiling`, and its §5
says "the bound kills the child it started and nothing else". It states no rule for the process tree or
for where output goes. Most manifest legs are `bash` argv that start grandchildren, and
`tools/run-gates/regen.py@07644e72:29-32` documents that an MSYS fork can escape Windows parentage. With a
`subprocess` timeout and captured pipes, the read after the kill waits for a grandchild that still holds
the pipe, so `--observe` blocks past its bound, the defect unit 49 exists to close, and its AC3 stub, one
sleeping process, stays green either way.

This unit runs each observed argv the way `regen.py` already runs a bounded command: output to a file,
never a pipe, and the whole process tree killed at the bound, carried inline under a parity row. It
repairs `TOOL-dLinkedLibrary-49` and builds one step after it (order 7).

## 2. Scope (IN)

- **S1** — The canonical block. `tools/run-gates/regen.py` wraps `run_tree_kill` (:249-267) between `#
  >>> tree_kill_py` and `# <<< tree_kill_py`, its body unchanged, so the kill it already uses becomes a
  block a second module can carry. Observed by AC2.
- **S2** — The observed run. `gotchas.py --observe` (`TOOL-dLinkedLibrary-24` S3, as unit 49 bounds it)
  carries the `tree_kill_py` block inline and starts each clean and planted run with `Popen`, its stdout
  and stderr to one temporary file under the scratch clone, stdin `DEVNULL`, and `start_new_session=True`
  on POSIX; it waits with the leg's ceiling, and on `TimeoutExpired` calls `run_tree_kill` and records
  `unobservable: past <n>s`, never reading a pipe. Observed by AC1.
- **S3** — The row. `PARITY_ROWS` (`tools/lib/resolve-python.test.sh@dce9c0c6:168-187`) gains
  `tree_kill_py|$ROOT/$RUNGATES_DIR/regen.py|$RUNGATES_DIR/regen`, the kit-file canonical shape the
  `mempause_sh` row (:179) already uses. Observed by AC2.

## 3. Non-goals (OUT)

- The verdict table, the bound's value and the status reading: `TOOL-dLinkedLibrary-49` S1 to S3,
  unchanged.
- How the leading `bash` or `python3` of an argv resolves: id 18 of the same audit, a minor, batched in
  `TOOL-dLinkedLibrary-64`.
- `regen.py`'s own `run_command`: unchanged; only its kill function becomes a block.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-49` — S2's bound on each `--observe` run, which this unit's S2 enforces over the process tree (id 24)
- **hands-off** `TOOL-dLinkedLibrary-67` — S2's observed `Popen` and AC1's `observe-tree-hang` plant, which unit 67 feeds resolved argv and rebuilds (id 2 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — `tree_kill_py`, the observer's output file and AC2, which unit 74 completes (ids 11, 26, 43, 31, 32 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/run-gates/regen.py@07644e72:249-267`: `run_tree_kill` runs `taskkill /F /T /PID <pid>` on Windows and
  `os.killpg` on POSIX, then kills and reaps the child, each step best-effort.
- `tools/run-gates/regen.py@07644e72:286-293`: "OUTPUT THROUGH A FILE, NEVER A PIPE", measured 6.5 s for `sleep 6
  & wait` under a 1 s bound when a pipe was read; the child starts with `start_new_session` on POSIX.
- `tools/lib/resolve-python.test.sh@dce9c0c6:179`: `mempause_sh`'s canonical is a kit file, the bar's runner, the
  precedent for a canonical outside `tools/lib`.

### Why a grandchild in the plant

A stub of one sleeping process is killed by a child-only kill, so it cannot tell the two rules apart.
`bash -c 'python -c "…sleep…"; true'` keeps bash as the parent, because a compound command is not exec'd
in place, and puts python one level down holding the output; only a tree kill with file-routed output
returns at the bound.

### Files touched (estimate)

- `tools/run-gates/regen.py`: S1
- `tools/memory-tree/gotchas.py`: S2, and the `observe-tree-hang` selftest case (`--selftest`, :833)
- `tools/lib/resolve-python.test.sh`: S3

### Alternatives rejected

- **`subprocess.run(timeout=…, capture_output=True)`.** Its post-kill read waits on a pipe a grandchild
  holds, the measured case at `tools/run-gates/regen.py@07644e72:286-288`.
- **Importing `regen.py` from `gotchas.py`.** The memory-tree kit installs without the run-gates kit
  (`tools/memory-tree/kit.toml@adff4ed2:7`, `requires = []`), so the import has no file to find in such an
  adopter.

## 5. Production-readiness checklist

- security — the observed argv runs in a scratch clone, as `TOOL-dLinkedLibrary-24` S3; the bound kills
  the process tree it started and nothing else.
- perf / scale — one temporary file per run in place of two pipes.
- error / empty / loading states — a run that cannot start records `unobservable: clean exit 127`, as
  unit 49's table reads a non-zero clean run.
- observability — the output file's tail is printed under a run past its bound.
- risks — `taskkill /T` reaches only processes still parented to the child; an orphan that escaped is
  left, and the verb still returns at the bound because no pipe is read.
- testing — the `observe-tree-hang` case of the module's `--selftest`, AC1.
- migration — none.
- user docs — none under `help/`: `memory/HYGIENE.md`'s `--observe` sentence (unit 49 S4) already names
  the bound.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --selftest` runs its `observe-tree-hang` case,
  `--observe` against a stub leg of `ceiling` 2 whose planted argv is `bash -c 'python -c "import os, time;
  open(\"<pidfile>\", \"w\").write(str(os.getpid())); time.sleep(10)"; true'`, it returns within 5 seconds (PINNED, rev-2 AC1),
  records `unobservable: past 2s`, and one second later the pid in `<pidfile>` names no live process; the
  selftest prints the case `ok`.
  Red when: the verb waits on the grandchild, or kills only the bash parent.
- **AC2** — When `grep -n "^tree_kill_py|" tools/lib/resolve-python.test.sh` runs, it prints the row, and
  the `tree_kill_py` blocks sliced from `tools/run-gates/regen.py` and `tools/memory-tree/gotchas.py` with
  `awk '/^# >>> tree_kill_py/,/^# <<< tree_kill_py/'` compare equal under `diff`.
  Red when: the copy drifts, or no row grades it.

## 7. Gates

`gotchas selftest` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `kit version markers` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/gotchas.py · covers AC1 · the `observe-tree-hang` selftest case, the failing case staged by a child-only kill with captured pipes · none
New arm: tools/lib/resolve-python.test.sh · covers AC2 · the `tree_kill_py` parity row, the failing case staged by one byte changed in the copy in gotchas.py · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 24 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does the kill live?** Options: (a) `regen.py`'s `run_tree_kill` as a parity-gated block
  carried inline; (b) a new canonical under `tools/lib`; (c) a second hand-written kill in `gotchas.py`.
  (c) is a copy with no gate (the charter's reuse rule); (b) moves a working function out of its kit for
  no reader beyond these two. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the most
  feature-rich survivor, tie-broken by reuse of the seam M5 found. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 24 (HIGH, item
  H5), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-67, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.

## 10. Reuse audit

The seam extended is `run_tree_kill` and the file-routed `Popen` of `run_command` in
`tools/run-gates/regen.py@07644e72:249-303`, with the `PARITY_ROWS` table that grades an inline copy. `python
tools/codebase-map/reuse_lookup.py "kill a timed out child process tree with output routed to a file"`
ranked `tree`, `read_git_output`, `load_map_tree` and `corpus_files`, each a name-stem match and none a
bounded runner, so the probe missed the seam and it was found by reading `regen.py`; the stale hit is
recorded here as the M5 rule asks.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@59134f4065ed class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@59134f4065ed class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-61 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md]
