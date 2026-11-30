**Serves:** log TOOL-aTetheredBrood-46
**Caused-by:** TOOL-aTetheredBrood-46

# gov-spec-writer handoff — TOOL-aTetheredBrood-46

<!-- gov:handoff role=gov-spec-writer build=aTetheredBrood unit=TOOL-aTetheredBrood-46 item=- path=memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-3-spec-writer.md role-sha=5ce6294ca2bd task-sha=74342a22f29b -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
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
  then GREEN at the close.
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
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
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
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- unit: TOOL-aTetheredBrood-8 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md
- unit: TOOL-aTetheredBrood-9 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md
- unit: TOOL-aTetheredBrood-10 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md
- unit: TOOL-aTetheredBrood-11 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md
- unit: TOOL-aTetheredBrood-12 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md
- unit: TOOL-aTetheredBrood-13 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md
- unit: TOOL-aTetheredBrood-18 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md
- unit: TOOL-aTetheredBrood-21 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md
- unit: TOOL-aTetheredBrood-22 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md
- unit: TOOL-aTetheredBrood-23 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md
- unit: TOOL-aTetheredBrood-24 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md
- unit: TOOL-aTetheredBrood-40 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md
- unit: TOOL-aTetheredBrood-41 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md
- unit: TOOL-aTetheredBrood-42 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md
- unit: TOOL-aTetheredBrood-43 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md
- brief: memory/builds/aTetheredBrood/README.md
[/.claude/orientation-card.md]
[memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aTetheredBrood`, unit `TOOL-aTetheredBrood-46`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Author the spec for unit TOOL-aTetheredBrood-46 in memory/builds/aTetheredBrood/spec/. It replaces each fixed wait in tools/process-monitor/leak_shapes.py with a poll to a deadline, covering the five points under brief:items, with the acceptance under brief:acceptance and the gates under brief:gates. It stays inside brief:non-goals and seams into the code listed under task:reuse. For item 4, find why the two timeout shapes overran under load by reading each shape's own process tree. If the evidence says CALL_BOUND_S is wrong, write that as an open question with its options and a recommendation. Do not change the bound. For item 1, state what a shape that must leak nothing reads instead of a poll.

Framed by: memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-2-prompt-writer.md task-sha=73604a49cb07

### brief:prompt

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D5 The full bar is green and the work lands on origin/main via the lander, with the sha read back.

The ask it closes is TOOL-aTetheredBrood-44 in `BACKLOG.md`, whose accept clause binds this unit: the leg is green on two quiet runs in a row once each shape's census polls to a deadline instead of a fixed sleep.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
`tools/process-monitor/leak_shapes.py --check` reds inside the full bar while each of its shapes is green alone. The leg stands in for fixed waits with sleeps, so a node loaded by the bar's own pool reads a shape before it has leaked, or before its verdict has settled. Replace each such wait with a poll to a deadline, so that the leg's verdict no longer depends on the node's load. Landing it flaky would red every later full bar on main, for every session.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
1. The settle after a row's end, `time.sleep(SETTLE_S)` then one `read_members` in `run_shape`: for a shape that leaks, poll until the leak shows or a deadline passes. Say what a shape that must leak nothing reads instead, since no poll proves an absence.
2. The fixed waits before a row's end in `run_row_end` (the `stop`, `kill-shell`, `kill-owner` and `kill-launcher` arms): wait until the shape's expected members exist, or a deadline passes, so a stop cannot land before the shape has started what it leaks.
3. `check_verdicts`, where the row's verdict is read once: re-read until the expected verdict or a deadline, as `agent-call-stopped` read LIVE before its owner's ancestry ended.
4. The two `timeout-*` shapes whose call did not exit within `CALL_BOUND_S`: find why under load, from the shape's own process tree. Raising the bound is not a fix this brief allows; if the evidence says the bound is wrong, the spec says so in an open question and the builder does not change it.
5. Every deadline a poll waits to is a named constant beside the others at the head of the file, and a poll that reaches its deadline reds the row with what it last read.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
- The leg is green on two quiet runs in a row on node a, each run alone (the accept clause of TOOL-aTetheredBrood-44).
- The leg is green on one run while the probe loads the node with its own fixtures, one CPU-bound process per core, which it starts and ends itself. That stands in for the bar's pool.
- Each poll's deadline-red case is seen: a copy with the awaited condition made unreachable reds the row with the poll's message.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
The spec-format check; the leak shapes leg and the process-monitor census selftest, run directly.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
- Any change to what a shape launches, or to the verdict it wants.
- `CALL_BOUND_S`, `TETHER_BOUND_S`, `RUN_WALL_S` and the leg's ceiling in `tools/gate-legs.json`.
- The runner, `tools/loop/position.py`, `tools/memory-tree/routed_commits.py`, `tools/hooks/scratch-guard.js`.
- TOOL-aTetheredBrood-45, a stopped background bar's tree.
```

### task:reuse

<!-- gov:fact key=record:card/7148885f-9071-4064-81cc-f6607c2b93c9@60ebc5059318 class=claimed -->

```
tools/process-monitor census.py, scope.py, reap.py and the procmon hook; scratch-guard.js checkPollWait and scanCommandHeads; the gate runner's teardown reap; the unattended process ledger.
```

### card:route

<!-- gov:fact key=record:card/7148885f-9071-4064-81cc-f6607c2b93c9@60ebc5059318 class=claimed -->

```
- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- unit: TOOL-aTetheredBrood-8 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md
- unit: TOOL-aTetheredBrood-9 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md
- unit: TOOL-aTetheredBrood-10 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md
- unit: TOOL-aTetheredBrood-11 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md
- unit: TOOL-aTetheredBrood-12 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md
- unit: TOOL-aTetheredBrood-13 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md
- unit: TOOL-aTetheredBrood-18 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md
- unit: TOOL-aTetheredBrood-21 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md
- unit: TOOL-aTetheredBrood-22 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md
- unit: TOOL-aTetheredBrood-23 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md
- unit: TOOL-aTetheredBrood-24 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md
- unit: TOOL-aTetheredBrood-40 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md
- unit: TOOL-aTetheredBrood-41 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md
- unit: TOOL-aTetheredBrood-42 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md
- unit: TOOL-aTetheredBrood-43 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md
- brief: memory/builds/aTetheredBrood/README.md
```

### framing:population

The one unit TOOL-aTetheredBrood-46.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

The brief record memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md has three sections that the handed blocks do not carry.

Its Evidence section covers the landing bar of run 20261130T115539Z-166224 at 7da315031 (PINNED, node a, 2026-11-30, one run). That bar reds 7 shapes, and its verdict file is .git/gate-verdict/259697d371bc6458ee957055c25c37321af68502.scoped. Four shapes read "the shape leaked nothing, so it tests nothing": pipe-reader-exits, stop-bash-native-grandchild, monitor-pipeline and stop-script-bg. Two read "the call did not exit within 60 s": timeout-msys-tree and timeout-native-grandchild. agent-call-stopped read "expected LEFTOVER, and read 38940 sleep.exe LIVE (3 a live ancestry to its owner)". TOOL-aTetheredBrood-44 records the earlier counts as 8 red under load, 3 on one quiet run and 0 on the next (PINNED).

Its Limitations section holds C1 to C9 of the build's prompt: no process is ended but the leg's own fixtures, and none is left over. Under C8, no leg runs while another session's bar or lander runs on node a. Any figure with a unit carries PINNED or DERIVED on its line.

Its Reuse section names two existing polls: check_launched's poll to READY_BOUND_S, and the survivor loop at the end of run_shape, which already polls read_members to the shape's bound.

### framing:no-stop

The spec for TOOL-aTetheredBrood-46 is complete only when four things hold. It holds every section the spec format requires. It answers each of the five items under brief:items, or holds a point as an open question. It gives every acceptance criterion an observation and its command. Its three gates pass with no finding: the naming lexicon, check-memory-hygiene.sh --only 12 --spec, and check-spec-tokens.py --spec. If the unit is not authored, the spec writer returns it as refused with the reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-3-spec-writer.md]
