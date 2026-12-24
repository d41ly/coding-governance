**Serves:** log TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

# gov-spec-writer handoff — TOOL-aBusyIdler-4

<!-- gov:handoff role=gov-spec-writer build=aBusyIdler unit=TOOL-aBusyIdler-4 item=- path=memory/builds/aBusyIdler/prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=24a995ed71e9 -->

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
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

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
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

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
[memory/builds/aBusyIdler/prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aBusyIdler`, unit `TOOL-aBusyIdler-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the Tier-1 spec of TOOL-aBusyIdler-4, order 3, streams tooling, Status OPEN, base c98353bda3, no spec audit declared. Its one mechanism is part 1 of the research candidate "Cheaper whole-tree facts": read_first_commit_date in tools/unattended/lib-unattended.sh finds the oldest touch first and starts its --follow walk there, not at HEAD.

Framed by: memory/builds/aBusyIdler/prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md task-sha=0e5e7fa04be9

### brief:prompt

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
> Make unattended builds in this repository (`coding-governance`) spend their time on work instead of waiting. Units 52 and 57 of build `dFurnishedOrders` were timed from the first framing order to the last merged record on 2026-12-23; the figures are in the background. Start with `/session-kickoff`, then work this list in order. Each item is its own unit with a spec, and each must show a before and after figure.
>
> 1. Stale-spec triage. Before any spec is rewritten or any builder is launched, compare the remaining specs with the landed code once, and sort units into: nothing left to build, small edit, real build. Units with nothing left should not each cost a framing order, a spec rewrite, a dispatch, a builder, a worktree and a merge. Find out what the build method (`memory/guides/BUILD-METHOD.md` M2, M6) and the driver allow as a cheaper closing route for them, and propose the smallest rule change if none exists. Do not weaken the rule that every unit has an observed acceptance ledger.
>
> 2. Spawn guard timeouts. `tools/runtime/dispatch.js` gives the spawn-guard pack 30000 ms (`.claude/hook-packs.json`), and `tools/roles/spawn-guard.js` overran it repeatedly under load. Profile it with the item pointer and position read it reports as `rule 9 unarmed ... did not answer within 60s`, its transcript read, and its landed-revision reads (`readLandedRevision`, seen twice per call). Cut the process starts, for example by reading each fact once per call. Do not raise the budget, do not make a timeout pass, and do not drop a rule.
>
> 3. Keep-alive cost. `unattended.sh --wake` answers `FULL - claim` when the run's claim has aged, and the prompt then runs `--resume` and `--audit`. `--beat <slug>` renews the same claim with a median of 19 s. Establish whether the wake can renew by beat when only the claim is old and work is visibly in flight, leaving `--resume` and `--audit` for a real take-over or stall. Read `memory/guides/UNATTENDED-VERBS.md` on both verbs first.
>
> 4. Registration. `--dispatch` handles one unit per call and its median over 2989 recorded calls is 146 s, with 475 to 955 s on loaded days. Profile where the time goes in `verb_dispatch` (`tools/unattended/unattended.sh`), then see whether several units can be declared in one call that reads the whole-tree facts once. Every refusal it makes today must still be made for each unit.
>
> 5. Sibling merges. `tools/unattended/pass-tree.sh --merge` takes 8 to 12 minutes per unit under load. See whether sibling pass trees with disjoint write sets can be merged with one run of the hooks over the result.
>
> 6. Load on the machine. Several sessions run gates at once on 16 logical CPUs. `run-gates` already pauses on memory; see whether it should also queue heavy runs across sessions by processor load. Measure first.
>
> The timings come from `.git/runlog/driver.log` in the main checkout (`ev=end` rows, `dur_us`, `verb`, `slug`, `unit`), so use it for the before and after figures.
>
> Constraints: `dFurnishedOrders` is still running in another worktree and will change `tools/unattended/`, `tools/roles/`, `tools/workflows/` and `tools/hooks/` when it lands. Profile and write specs now, but build items that touch those files only after it has landed on main, on top of it. Do not edit that build's worktree or folder. Slow self-test suites (`*.test.sh`, `GATE_SELFTESTS=1`) run only if the owner types `slow suites:`; otherwise name them as owed. Do not stop or kill other sessions' processes. Do not merge or push to main without the owner's go.
>
> Done for the first stage: a short measured report on the six items, with a spec for each one worth building, ranked by minutes saved per unit, and the owner asked which to build.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
Cut the waiting in an unattended build's wall time. Stage 1 measures six causes, specs each one worth building, and asks the owner which to build.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
1. Triage remaining specs against landed code before any rewrite or builder, with a cheap close for a unit with nothing left [planned TOOL-aBusyIdler-1]
2. Cut the spawn guard's process starts so it answers inside its 30 s budget under load [planned TOOL-aBusyIdler-2]
3. Renew an aged claim by beat at a wake when work is visibly in flight [planned TOOL-aBusyIdler-3]
4. Declare several units in one `--dispatch` over one read of the whole-tree facts [planned TOOL-aBusyIdler-4]
5. Merge disjoint sibling pass trees under one run of the hooks [planned TOOL-aBusyIdler-5]
6. Decide by measurement whether heavy gate runs queue across sessions by processor load [planned TOOL-aBusyIdler-6]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
- Stage 1: a report under `build/` gives each item a measured before figure and an expected saving in minutes per unit, ranks them, and links a spec for each one worth building.
- Each later unit shows an after figure from the same instrument, and its own spec states its acceptance.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
The memory-hygiene check over the staged records for stage 1. Each unit's spec names its own legs. Slow self-test suites are owed until the owner types `slow suites:`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
- Product code in stage 1.
- Raising a hook budget, letting a timeout pass, dropping a rule or a refusal, or weakening the acceptance ledger.
- Any edit to the worktree or folder of `dFurnishedOrders`.
- Stopping another session's processes.
```

### task:reuse

<!-- gov:fact key=cmd:f0b823ef9118:9628b506cc8f class=witnessed -->

```
not searched — no reuse scout record of aBusyIdler names TOOL-aBusyIdler-4
```

### card:route

build aBusyIdler · unit TOOL-aBusyIdler-4 · spec -

### framing:open

- memory/builds/aBusyIdler/build/2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md
- tools/unattended/lib-unattended.sh#read_first_commit_date
- memory/TEMPLATE-SPEC.md
- memory/guides/BUILD-METHOD.md
- memory/builds/aBusyIdler/README.md
- tools/unattended/unattended.sh
- tools/unattended/check-unattended.sh
- tools/unattended/check-unattended.test.sh
- tools/drift-audit/drift_report.py#read_first_commit_date
- tools/drift-audit/selftest.py
- memory/builds/aBusyIdler/build/verb_times.py

### framing:population

For the spec: TOOL-aBusyIdler-4 alone. For its date acceptance: every tracked RUN.md and RUN.*.md, a renamed one included.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

- Non-goals: the batch verb, the per-spec cache, the packet render owned by TOOL-aCountedHours-18, and the untested one-read-per-spec change to tools/check-spec-tokens.py.
- The brief's item 4 asks for several units in one call; the research rejected that, and the driver's details narrow the unit to part 1.
- The research's equal date rests on three builds that share one date, which is weak. Acceptance must show the new reader gives the old reader's date for every member of the population, and its time before and after.
- Name the case where the cheaper walk could differ from the old one.
- Carry the before figure, the instrument that measured it, and the after figure acceptance must show.
- The unit builds only after dFurnishedOrders lands. Stage 1 writes specs only, no product code; the owner picks later which units are built.
- No budget raised, no timeout that passes, no refusal or rule dropped.
- Slow *.test.sh suites are owed until the owner types `slow suites:`, so an arm in one is observed by a direct check.
- Verify each cited path:line at HEAD before using it.
- Run no suite, and no gate beyond the four the work order gives the role.

### framing:no-stop

The job is complete when the one spec stands under memory/builds/aBusyIdler/spec/ with every section its format requires, and the return names TOOL-aBusyIdler-4 in authored, or in refused with its reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aBusyIdler/prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md]
