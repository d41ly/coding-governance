**Serves:** log TOOL-dClosedLoop-1
**Caused-by:** TOOL-dClosedLoop-1

# gov-spec-writer handoff — TOOL-dClosedLoop-1

<!-- gov:handoff role=gov-spec-writer build=dClosedLoop unit=TOOL-dClosedLoop-1 item=- path=memory/builds/dClosedLoop/prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-2-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=e472c2d35125 -->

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
[memory/builds/dClosedLoop/prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dClosedLoop`, unit `TOOL-dClosedLoop-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Fill the Tier-1 micro-spec of TOOL-dClosedLoop-1 at memory/builds/dClosedLoop/spec/2026-12-21-spec-TOOL-dClosedLoop-1.md. The file is already minted with fill slots. Fill it from item 4 of brief:items and the third bullet of brief:acceptance only. Items 1 to 3 belong to PLAY-dClosedLoop-41. Its spec, memory/builds/dClosedLoop/spec/2026-12-21-spec-PLAY-dClosedLoop-41.md, is committed at 23232c52, and its carries.py change sits in this worktree.

Framed by: memory/builds/dClosedLoop/prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-1-prompt-writer.md task-sha=3c1bf2e751db

### brief:prompt

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
> Make the dClosedLoop coverage instrument `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` fast, with its output unchanged byte for byte.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
`carries.py` reads spec revisions only in the modes that use them, and reads them in batches where it does,
so a `--report` takes seconds and the join minutes instead of about an hour each, with the same bytes.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
1. `--report <slug>` reads no revision: `real_specs` returns every spec with an empty revision list there,
   the shape the chain-packet door's `run_report` already builds in-process.
2. Where revisions are read (the join, with or without `--build` and `--exit`), every `<sha>:<path>` read goes
   through ONE `tree_lib.read_blobs_at` call, a lone CR folded to LF and a deleted revision read as the empty
   text, as the old `git show` read returned them.
3. The per-spec `git log --format=%H -- <path>` keeps its argv, so each revision list keeps `git log`'s commits
   in its order, newest first, merge commits included; the logs run in `deviation_join`'s bounded pool.
4. The chain-packet door's `INSTRUMENT_BLOBS["carries"]` takes the new blob, its reliance points read again
   against the new bytes, and every chain packet's carries pin moves to it by the owner's console re-pin,
   `python tools/chain-packet.py --repin memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
- At one commit, `--report` for dTrueNorth, dLinkedLibrary and dWitnessedBar, `--build dTrueNorth` and
  `--fixture` print the same bytes before and after: `cmp` exits 0 on each pair.
- Wall time and process count of each run, before and after.
- After the re-pin, 22 of 22 packets carry the new carries blob and none the old, and the door runs
  `--check` with no `chain-packet: shortcuts off` line.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
The bar, `bash tools/run-gates/run-gates.sh`, through `bash tools/push-main.sh`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dClosedLoop/prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md@68dea1e0b4d5 class=claimed -->

```
- No change to a printed byte, a finding, its order or the report's grammar.
- No change to `tools/memory-tree/`, and no second revision reader.
- No change to what the drop arm reads: `design_lib.read_spec_revisions` (full history, no merges) is not
  swapped in, because its commit set differs from `git log -- <path>`'s on 100 of 2142 chain spec paths.
- No change to the packet instrument or the deviations instrument.
```

### task:reuse

<!-- gov:fact key=cmd:dc4a7d813f27:f4c0f7386fc0 class=witnessed -->

```
not searched — no reuse scout record of dClosedLoop names TOOL-dClosedLoop-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/2be2344b-e0c1-4d4f-b92a-662facb448a7.md; it is neither copied nor pinned here.
```

### card:route

build dClosedLoop · unit TOOL-dClosedLoop-1 · spec -

### framing:population

TOOL-dClosedLoop-1 alone.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

The unit edits only tools/chain-packet.py. INSTRUMENT_BLOBS['carries'] takes the blob that PLAY-dClosedLoop-41 commits for memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py. That blob is read at build time as git rev-parse HEAD:<that path>; today git hash-object of the worktree file gives b632bcc24bc7. The entry's comment states the reliance points, read against the new bytes. real_specs now takes a history switch, and main passes history off on --report. design, join, report, the sorted *.md glob read as UTF-8, and main's --report branch keep their shape. run_report keeps building the no-history shape in-process. The module docstring has a 'What it does not check' sentence saying the instrument's child raises on a non-UTF-8 chain spec revision while the door reads no history. That sentence goes stale because carries.py --report now reads no revision either, so the unit rewrites it to what holds. Order: the builder commits the INSTRUMENT_BLOBS edit first, so the door's --repin runs its fast path. Then the owner runs python tools/chain-packet.py --repin memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py at a console. The re-pin is owner-only while the chain runs dLinkedLibrary and dTotalRecall are live; no agent runs it or routes around its owner check. Then the main loop commits the 22 re-pinned packets as a records commit, as 96ffdd86fa did for the deviations instrument. Acceptance after the re-pin has three checks. First, every chain packet (memory/builds/<chain build>/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md) names the new carries blob and none names the old 0b5fab9cc06d. Second, python tools/chain-packet.py --check <slug> for a chain build prints no 'chain-packet: shortcuts off' line and exits 0. Third, --parity for one chain build reads identical. The CP8 and CP11 arms in tools/chain-packet.test.sh red with 'a role moved' between PLAY-dClosedLoop-41's commit and this unit's. That suite is slow and runs only on the owner's typed opt-in, so it is a New arm gate owed at the landing, not a criterion command. The precedent is TOOL-dTrackedAtlas-18 (01b59ba6b0), which moved the schedule entry and the packets together. The two units land in one push through bash tools/push-main.sh.

### framing:no-stop

Complete when every fill slot of the TOOL-dClosedLoop-1 spec is filled. Every section its format requires must be present. Each of the four gates must run with every finding fixed. The return must name TOOL-dClosedLoop-1 under authored, or under refused with its reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dClosedLoop/prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-2-spec-writer.md]
