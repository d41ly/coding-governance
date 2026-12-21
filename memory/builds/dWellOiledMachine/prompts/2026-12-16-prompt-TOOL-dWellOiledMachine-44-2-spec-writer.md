**Serves:** log TOOL-dWellOiledMachine-44
**Caused-by:** TOOL-dWellOiledMachine-44

# gov-spec-writer handoff — TOOL-dWellOiledMachine-44

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-44 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-2-spec-writer.md role-sha=f481a5bda682 task-sha=d2a85ec22dd5 -->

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
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-44 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-44`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise the spec at the `card:route` path for unit TOOL-dWellOiledMachine-44 to rev-8. Its builder handed rev-7 back unbuilt, and the revision follows `brief:goal` and `brief:items`. It covers three things: the seven `gov_feed_sh` carriers, the relay skipping `kind=record` events, and AC3's lookup passing `--session`. Write only within `allowance`, keep inside `brief:non-goals`, and run the gates `brief:gates` names over this spec.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-1-prompt-writer.md task-sha=689c02b42d36

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
TOOL-dWellOiledMachine-44's builder handed rev-7 back unbuilt at HEAD `3554bad18`, with no write and no commit.
Three statements of the spec no longer hold. The main loop resolved each by
doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, and the spec writer rewrites the
spec so that the next builder can build it as written.

1. **The `gov_feed_sh` carriers.** S5 adds one guarded line to `add_feed_event`'s success exit in the
   `gov_feed_sh` block and each of its inline copies, and the block's byte parity is gated by the carrier arm of
   `tools/lib/resolve-python.test.sh` (`read_feed_carriers`, a `git grep` for the block's opening marker). At HEAD
   the block lives in seven files: `tools/lib/gov-feed.sh`, `tools/unattended/lib-unattended.sh`,
   `tools/memory-tree/gov-claim.sh`, `tools/push-main.sh`, `tools/runtime/bindings.sh`,
   `tools/run-gates/post-merge.sh` and `skills/session-kickoff/manifest-check.sh`. Unit 83 moved the driver's copy
   out of `tools/unattended/unattended.sh` into `lib-unattended.sh`. §4 Files touched names all seven carriers for
   S5, and drops `unattended.sh` as a carrier. `unattended.sh` stays in Files touched only for the reads S6 makes
   there, if it still makes any at HEAD; read it to decide.
2. **Record events in the feed.** §3's third non-goal says record writes do not join the feed yet. Since then
   TOOL-dTotalRecall-24 landed `add_record_events` in the same block, and `tools/push-main.sh` calls it at every
   landing. It appends one `kind=record` line per record blob, under `refs/heads/<default>`, many per commit, and
   it writes through `write_feed_lines`, not `add_feed_event`'s success exit. The decision: **the relay skips every
   `kind=record` event.** S4's relay, S5's real-time line and S7's rebuild read only the events the feed carried
   before TOOL-dTotalRecall-24, so a record still reaches the mirror only through a `refs/gov/*` write, as §3
   already states. The alternative, carrying record events, needs a per-blob store key and a put that is not a
   commit tree; that is a separate mechanism (M2), and the spec says so under §4's Alternatives rejected. §3's
   bullet is rewritten to state the skip and cite `add_record_events`. One acceptance criterion observes the skip:
   a fixture feed holding a `kind=record` line beside a `refs/gov/*` event relays the latter and puts nothing for
   the former.
3. **AC3's card lookup.** At HEAD the lookup verb is `manifest-check.sh --card --lookup --build <slug> --session
   <sid>`; `--session` is required. AC3 and S6's fourth reader name the fixture session the lookup re-keys into.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
1. Rewrite S5 and §4 Files touched to name the seven carriers above. Read `read_feed_carriers` and the block's
   marker at HEAD, and cite them as `path#symbol`. Drop `unattended.sh` as a carrier.
2. Rewrite §3's third non-goal, and S4, S5 and S7 where they read the feed, so that the relay skips `kind=record`
   events, citing `add_record_events` by `path#symbol`. Add the rejected alternative to §4. Add one acceptance
   criterion that observes the skip with a fixture of the mirror's own code.
3. Rewrite AC3 and S6's fourth reader to pass `--session` with a named fixture session.
4. Fold the stale citations the builder listed: `memory.mirror` is now at `tools/policy/catalogue.toml` line 1620,
   to be cited by its key, not a line; record show's unknown-key exit is `record_find.read_section`'s `FindError`,
   printed by `gov_record.py#run_read_verb`. Read each cited file at HEAD, and move every line cite to `path#symbol`
   or a blob-pinned line.
5. Bump to rev-8, dated 2026-12-16. Keep the status as it is, and record the revision in §9 with a citation of
   this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
The following checks pass over spec 44:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "lib-unattended.sh\|gov-claim.sh\|bindings.sh" <that path>` prints S5's carriers and their Files touched rows.
- `grep -n "kind=record\|add_record_events" <that path>` prints §3's rewritten bullet, the relay's skip and the new criterion.
- `grep -n "\-\-lookup" <that path>` prints only lines that also carry `--session`.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
The spec-token checker and hygiene check 12, over spec 44. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md@73887f3cb3b9 class=claimed -->

```
- No code, and no change to the feed block, `add_record_events` or the carrier parity gate.
- No edit to any other spec.
- S1 to S3, S6's other readers and S8 stand as written, apart from the folded citations.
- §8 gains no open question; the fork above is resolved, and its resolution is recorded in §9.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md@c0ef1510a85e class=claimed -->

````
# TOOL-dWellOiledMachine-44 — the memory-mirror point: a stand-in adapter fed from the change feed, four reads that consult it, and every verdict computed locally

**Status:** INPROGRESS · rev-7 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 57 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0322@a00b6c23 whole
**Carries:** node:point.memory-mirrors
**Carries:** node:policy-key.memory.mirror

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-44-deviation-441.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-44-deviation-441.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-44-deviation-442.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-44-deviation-442.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |

<!-- /gen:spec-records -->

## 1. Goal

Multi-node concurrent builds have no real-time shared memory: a node sees another's records only
after a fetch at its read points, and nothing gives a real-time store a place to plug in
(gap-mem-46, gap-register:229). The owner's NT-14 asks for that place now, git staying the store of
record and every verdict computed locally (v2:1372). This unit declares the memory-mirror point, its
adapter protocol and `memory.mirror`'s registered names; ships a stand-in adapter that receives the
change feed as it is written; extends four reads, `record show`, `record find`, the mail notice and
the card's pointers, to consult it where the local git lacks what it holds and to fall back to git
and the local index when it is absent; and holds every verdict, `next` answer, gate and transition
output byte-equal with the mirror on and off.

## 2. Scope (IN)

- **S1** — The point (I4): the `[[point]]` row `name = "point.memory-mirrors"` in
  `tools/runtime/points.toml`, `purpose` "a backend that receives the change feed in real time and
  answers other nodes' reads, git staying the store of record" (layer-runtime `[extend]` :871),
  `contract` the adapter protocol: an `[[adapter]]` row's `run` argv reads one JSON request per line
  on stdin and writes one JSON answer per line, for five verbs: `put` (one change-feed event, its six
  fields, TOOL-dPlacedRequest-13 S1, and `files`, the path and base64 bytes of each file of the
  event's commit tree), `get` (a ref prefix: the newest event held per ref under it), `scan` (a path
  prefix: the newest event per ref holding a file under it), `dump` (every held event in `seq` order)
  and `reset`. Observed by AC1.
- **S2** — `memory.mirror` (`policy-key.memory.mirror`, catalogue `tools/policy/catalogue.toml:1438-1442`,
  default `none`): the row keeps its values, default and owner, and its `registry` text becomes the
  point tag `point.memory-mirrors`, so `check_value`'s registry arm (TOOL-dWellOiledMachine-55 S7)
  admits a name an `[[adapter]]` row at this point names and refuses any other. `mirror.py` reads it
  by running `<sys.executable> <policy kit>/policy.py get memory.mirror` as a bounded subprocess, the
  policy kit found through the inline `resolve_kit_dir` (PLAY-dOrderedCharter-7:202-205, :379-380); a
  refusal, exit 2, reads as `none` and the reader prints ` · mirror absent (<the refusal>)`. Under
  `none` no read consults a mirror and nothing is relayed. Observed by AC1.
- **S3** — The stand-in adapter, `tools/runtime/mirror_standin.py`, registered as `name = "stand-in"`
  with `run = ["python", "mirror_standin.py"]`, `tenancy = "shared"`, `retention = "forever"`,
  `region = "local"` and `grant = { service = "local", scopes = [], secret = "anonymous" }`. It keeps
  its store in the directory `GOV_MIRROR_DIR` names, else `<git-common-dir>/gov/mirror-standin/`,
  one file per ref holding the newest event and an `events.jsonl` in `seq` order, so two clones
  pointed at one directory share it as two nodes share a hosted database. `--lose-every <n>` loses
  every n-th `put`, the lossy adapter AC2 plants. Observed by AC2, AC3.
- **S4** — The relay, `run_mirror_relay(repo)` in `tools/runtime/mirror.py`, run as `python mirror.py
  relay`. It reads `memory.mirror`; under `none` it clears the relay file `<git-common-dir>/gov/mirror.relay` and
  exits 0. Under a registered name it writes that file, holding this command's argv, and sends every
  feed event after the last one relayed, read through `unattended.sh --feed print --from <n>`
  (TOOL-dPlacedRequest-13 S8), `n` kept in `<git-common-dir>/gov/mirror.seq`. Each event's files pass
  `secret_scan.py payload mirror <file>` (TOOL-dWellOiledMachine-57 S3) before the `put`; an event
  the scan refuses is withheld, printing `mirror — withheld · <ref> · token-shape`, and never sent.
  `n` moves past an event only once it is sent or withheld. Observed by AC2, AC6.
- **S5** — Real time. `add_feed_event`'s one success exit (TOOL-dPlacedRequest-13 S2), in the
  `gov_feed_sh` block and each of its inline copies, gains one guarded line: when
  `<git-common-dir>/gov/mirror.relay` exists it starts the argv the file holds detached, so a ref
  written on one node reaches the mirror without waiting for a beat; no relay file, no start, so a
  node under `none` pays one file test per append. The node tick runs `python mirror.py relay` once
  per tick as the catch-up after a crash. Observed by AC3.
- **S6** — The reads, through `mirror.py`'s CLI `python mirror.py get <ref-prefix>` and `python
  mirror.py scan <path-prefix>`, which each reader outside the runtime kit runs as a bounded
  subprocess, the runtime kit found through its own inline `resolve_kit_dir`, since a kit imports no
  sibling kit (PLAY-dOrderedCharter-7:202-205); `read_mirrored(kind, key, repo)` is the CLI's function
  and is called only inside `mirror.py`. Each answer is used only where the local git lacks the
  answer's commit (`git cat-file -e`), so a mirror never overrides what the node holds. Under `none`,
  or when the adapter cannot start, exits non-zero or outlasts
  `MIRROR_BOUND_SECONDS`, it answers nothing and the reader prints ` · mirror absent (<why>)`. The four
  readers:
  - `record show <id>` (TOOL-dTotalRecall-9 S5) on its unknown-key exit asks `scan memory/` for a file
    whose stem is the id, printing the record with a last line `· via mirror <ref>@<commit8>`;
  - `record find --build <slug>` (its S3) counts each mirror record under `memory/builds/<slug>/` the
    local index lacks as one row inside its 40-row cap, sorted with the local rows by build then key,
    its five fields TOOL-dTotalRecall-9's and a last field `via mirror`, so the total line stays the
    one line past the rows and counts them (TOOL-dTotalRecall-9 S3; `tools/memory-tree/record_find.py#run_find`);
  - the mail notice, `unattended.sh --mail notice <slug>` (KICK-dKeptSession-21 S1), adds the mail
    events `get refs/gov/mail/<slug>/` holds that the local git lacks, each id marked `via mirror`;
  - the card's pointers, `manifest-check.sh --card --lookup --build <slug>` (TOOL-dPlacedRequest-2
    S6), reads the card event `get refs/gov/builds/<slug>/card` holds when the local copy lacks it.
  Observed by AC3, AC4.
- **S7** — Rebuild and check. `python mirror.py rebuild` sends `reset` and then every feed event from
  `seq` 1; `python mirror.py check` compares the adapter's `dump`, reduced to the newest event per ref,
  with the same reduction of the feed, printing `missing <ref>` or `extra <ref>` per difference and
  exiting 1 on any. Observed by AC2.
- **S8** — No verdict reads the mirror. `check_mirror_readers(root)` in `mirror.py`, run as `python
  mirror.py --check-readers`, finds in tracked code every call of `read_mirrored` outside `mirror.py`
  and every run of `mirror.py get` or `scan` outside `MIRROR_READERS`, the four readers' files, and
  reds each, naming its path and line; it prints `<n> mirror read(s) in <m> file(s)`, and zero reads
  print `unarmed`. Beside it, the
  fixture's verdict probe runs each command of `MIRROR_VERDICTS`, the position, plan, status and lease
  reads, under `none` and under a registered mirror holding what the local git lacks, and compares the
  outputs byte for byte. Observed by AC5.
- **S9** — The page `help/runtime.md` gains a section on the mirror: `memory.mirror`, the adapter
  protocol, the stand-in, the four reads and what never reads it. Observed by AC7.

## 3. Non-goals (OUT)

- The cloud relational database adapter. v2 plans it as an integration that "counts in no build's
  planned units", run against this unit's stand-in fixture (v2:1892-1896); this unit ships the point,
  the protocol and the stand-in it conforms to.
- The change feed, its appender, its replay and its census: TOOL-dPlacedRequest-13. S5 adds one line to
  its success exit and nothing else.
- Record writes joining the feed: dTotalRecall's `record` command joins through `add_feed_event` when it
  lands (TOOL-dPlacedRequest-13 §3); until then a record reaches the mirror only on a `refs/gov/*`
  write, and the two record reads find nothing there.
- The secret scan of a mirror payload: TOOL-dWellOiledMachine-57, whose `mirror` population S4 calls.
- The adapter's credential for a hosted store: `runtime.secret-home` and the grant, units 17 and 37.
- A mirror answer in any verdict: S8 refuses it by construction.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-20` — `points.toml`, where `point.memory-mirrors` and its stand-in adapter register
- **consumes-from** `TOOL-dWellOiledMachine-57` — `scan_payload`, which the relay runs under `mirror` before it sends an event
- **consumes-from** `TOOL-dWellOiledMachine-55` — `check_value`'s registry arm, which admits `memory.mirror`'s registered names once S2 names the point
- **consumes-from** external — TOOL-dPlacedRequest-13's `add_feed_event` and `--feed print`, TOOL-dTotalRecall-9's `record show` and `record find`, KICK-dKeptSession-21's `--mail notice` and TOOL-dPlacedRequest-2's `--card --lookup`, each specced and unbuilt at base `0689e7fa`
- **hands-off** `TOOL-dWellOiledMachine-79` — its catalogue edit (finding 56), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- layer-runtime's `[extend]` table declares the point and its contract (:871); its `[current]` row
  says integrations fill the memory-mirror adapters and nothing uses the point yet (:940-941).
- `memory.mirror` is a one-member enum whose `registry` text names "a registered memory-mirror adapter"
  (`tools/policy/catalogue.toml:1440`), and `check_value` refuses every name outside `of` until a
  registry arm admits it (`tools/policy/policy.py:143-159`).
- The feed is node-local and append-only, keyed by ref, blob and commit, with a replay from any `seq`
  (TOOL-dPlacedRequest-13 S1, S8): the one event source a mirror needs, and a rebuild source.

### The flow

```
node A: write_gov_ref ─▶ add_feed_event ─▶ (mirror.relay exists) ─▶ mirror.py relay ─▶ scan ─▶ adapter put
node B: --mail notice / --card --lookup / record show / record find
          local git ──hit──▶ answer
             └─miss or older──▶ mirror.py get|scan ─▶ adapter ─▶ commit local lacks ─▶ answer · via mirror
                                       └─ none, failed, slow ─▶ local answer · mirror absent (<why>)
next / --plan / --status / gates / transitions ─▶ local git only (S8)
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `point.memory-mirrors` | `[[point]]` row | none |
| `put`, `get`, `scan`, `dump`, `reset` | adapter protocol verbs | none |
| `mirror.py` with `relay`, `get`, `scan`, `rebuild`, `check`, `--check-readers`, `--fixture` | runtime kit file | none |
| `mirror_standin.py` | stand-in adapter | none |
| `run_mirror_relay`, `read_mirrored`, `check_mirror_readers` | Python functions | `py.function`, OK |
| `MIRROR_READERS`, `MIRROR_VERDICTS`, `MIRROR_BOUND_SECONDS` | constants, `mirror.py` | none |
| `<git-common-dir>/gov/mirror.relay`, `mirror.seq` | node-local files | none |

`MIRROR_BOUND_SECONDS` is PINNED at 5, the bound a read waits before it answers from git alone, so a
slow store never slows a read past a fetch.

### Files touched (estimate)

- `tools/runtime/mirror.py`
- `tools/runtime/mirror_standin.py`
- `tools/runtime/points.toml`: the point row and the stand-in's adapter row
- `tools/policy/catalogue.toml`: `memory.mirror`'s `registry` text
- `tools/lib/gov-feed.sh`, and its inline copies in `tools/unattended/unattended.sh`,
  `tools/run-gates/post-merge.sh` and `skills/session-kickoff/manifest-check.sh`: S5's line
- `tools/unattended/unattended.sh`: the mail notice's mirror read; the node tick's relay call in
  `tools/unattended/resume-tick.sh`
- `skills/session-kickoff/manifest-check.sh`: the card lookup's mirror read
- `tools/memory-tree/record_find.py`: the two record reads
- `help/runtime.md`

### Alternatives rejected

- **A relay on the supervisor's beat alone.** It bounds the delay at a minute on a node running a
  supervisor and ten on any other, which is not the clause's real time; the beat survives as S5's
  catch-up.
- **The mirror answering first, git second.** A store that lost an event would hide a record the node
  holds; S6 uses an answer only where the local git lacks its commit.
- **One verdict check per command.** S8 grades the class, every call site of the mirror read, so a new
  verdict command cannot start reading it unseen.

## 5. Production-readiness checklist

- security — every relayed payload passes the `mirror` scan first and a refused one is withheld; the
  stand-in's grant is anonymous and local; a hosted adapter's credential is read by reference only
  (unit 17); `mirror.relay` holds an argv gov wrote under the git common dir, never a secret.
- perf / scale — one file test per feed append under `none`; one detached relay per append under a
  name; a read waits at most `MIRROR_BOUND_SECONDS` on the adapter.
- error / empty / loading states — an absent, failing or slow adapter degrades every read to git and
  the local index, named on the read's line; an empty store answers misses.
- observability — `mirror.py check` names every ref the store lacks or holds extra; each withheld event
  prints one line.
- risks — relays from two appends can overlap; the adapter keeps the newest event per ref by `seq`, so
  a late duplicate `put` changes nothing, and `check` names any gap.
- testing — the fixture plants under §6 and the arm in §7.
- migration — none: `none` is the default, under which nothing changes.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

The fixture is `python mirror.py --fixture --plant <case>`: a bare remote and two clones, A and B,
under `%TEMP%` with short names, both pointed at one stand-in directory, `memory.mirror` set to
`stand-in` unless the case says `none`, and the feed, mailbox and card verbs of their parents.

- **AC1** — When `python policy.py get memory.mirror` reads `stand-in` with the stand-in's row
  registered it prints `stand-in`, and with the row removed it refuses naming `point.memory-mirrors`;
  `python points.py check` over the registry is clean.
  Red when: an unregistered name is admitted.
- **AC2** — When `--plant lossy` relays ten mail events through the stand-in with `--lose-every 2`,
  `python mirror.py check` exits 1 naming the five dropped refs `missing`; after `python mirror.py
  rebuild` it exits 0 and the store's `dump` equals the feed's newest event per ref.
  Red when: the rebuild leaves a ref missing, or `check` passes a store that dropped events.
- **AC3** — When `--plant cross-node` posts a mail message on A, B's `unattended.sh --mail notice fx
  --local`, run before any fetch on B, names the message's id marked `via mirror`; a card published on
  A is printed by B's `--card --lookup --build fx` before B fetches.
  Red when: B names nothing until it fetches, or the relay waits for a tick.
- **AC4** — When `--plant absent` sets `memory.mirror` to `none`, and when `--plant broken` makes the
  adapter exit 1, B's notice and lookup print what B's git holds with ` · mirror absent (<why>)` and
  exit as they do with no mirror; with B fetched, every read prints the local answer and no `via
  mirror` mark.
  Red when: a read fails, hangs past `MIRROR_BOUND_SECONDS`, or prefers the mirror over a commit B
  holds.
- **AC5** — When `--plant verdicts` plants in the stand-in a record and a mail event B's git lacks and
  runs each of `MIRROR_VERDICTS`, `next.py fx`, `unattended.sh --plan fx`, `unattended.sh --status fx`
  and `unattended.sh --claims`, on B under `none` and under `stand-in`, the two outputs of each are
  byte-equal; `python mirror.py --check-readers` reds a planted `read_mirrored` call in a copy of
  `next.py` and passes the tree.
  Red when: any output differs with the mirror on and off, or the census misses the planted call.
- **AC6** — When `--plant token` relays a mail event whose body carries a planted token, the relay
  prints `withheld` with the ref, the stand-in's `dump` lacks the event, and the next relay does not
  send it.
  Red when: the planted token reaches the store.
- **AC7** — When `grep -n "memory.mirror\|point.memory-mirrors" runtime.md` runs over the help page,
  both are named.
  Red when: the page omits the key or the point.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates` · `policy fixtures` · `manifest-check self-test` · `scratch-guard self-test` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `runtime selftest` · `runtime points registry`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/mirror.py · covers AC2 AC3 AC4 AC5 AC6 · each plant run by `--fixture`, staged against a `read_mirrored` that prefers the mirror over local git and a `check_mirror_readers` that admits every file · none

## 8. Open questions

- **F1 — How does a feed event reach the mirror in real time?** (a) A guarded line at
  `add_feed_event`'s success exit starting the relay recorded in `mirror.relay`, with the node tick as
  catch-up; (b) a relay on the supervisor's beat and the tick only; (c) the readers pulling from the
  writer's node. (b) delays an event by up to a beat or a tick, short of "in real time"; (c) needs a
  node-to-node channel no clause builds. (a) touches a parity-held block by one guarded line and runs
  nothing under `none`. Rung 3, the most capable option. RESOLVED (agent, 2026-10-26, delegated): (a).
  widens: none · relaxes: none
- **F2 — When does a read take the mirror's answer?** (a) Only where the local git lacks the answer's
  commit; (b) whenever the mirror's event is newer by `seq`. `seq` is node-local
  (TOOL-dPlacedRequest-13 S1), so (b) compares two nodes' counters. Rung 1, git the store of record
  (v2:1372). RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Is "a cloud relational database first" this unit's adapter?** (a) No: the point, its protocol
  and a stand-in it conforms to, the hosted adapter being the integration v2:1892 plans in no build's
  units; (b) this unit ships a hosted adapter. (b) is a new external dependency and a credentialed
  outbound surface, veto 2 and veto 3. Rung 1, v2:1892-1896. RESOLVED (agent, 2026-10-26,
  delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-28 · S2 · S6 · S8 · re-grounded on the cross-check record
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 109, 110 and 111: `record find`'s
  mirror rows count inside its 40-row cap; `record_find.py` and the other readers run `mirror.py
  get|scan` by subprocess; `memory.mirror` is read by a `policy.py get` subprocess.
- rev-4 · 2026-12-03 · S6, §7 · S6 cites TOOL-dTotalRecall-9 S3 by section and `tools/memory-tree/record_find.py#run_find` by symbol, in place of its moved lines; §7 gains the driver populations and `tier2-review self-test` legs, whose guards `tools/unattended/unattended.sh` trips, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief and the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 52.
- rev-5 · 2026-12-03 · §9 · the rev-4 line's `run_find` citation spelled with its tracked path, `tools/memory-tree/record_find.py#run_find`, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-24-gate-reds-brief.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/mirror.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are TOOL-dPlacedRequest-13's change feed, whose replay is the relay's source and
the rebuild's, and whose one append exit is where a write starts the relay; the point registry
`points.toml` and unit 55's registry arm, which together arm `memory.mirror`'s names; unit 57's
`mirror` scan population; and the four parent reads named in S6, each extended at its miss and never
copied. `python tools/codebase-map/reuse_lookup.py "mirror the change feed to a store other nodes
read"` ranked `read`, `read_text`, `changed`, `read_journal` and `read_host_name` by name stem; none
is a mirror or a feed relay, and no existing seam fits the adapter protocol, which the point's own
contract declares. Scout B's row names `record_find.py` as unbuilt at this base, which holds: it is
TOOL-dTotalRecall-9's file.

Recall terms used: `python tools/memory-recall/query.py "how does the memory mirror answer reads while every verdict stays local" --terms "memory mirror memory.mirror change feed record show record find stand-in adapter git store of record verdict"`
````

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@2a0d332645b4 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@2a0d332645b4 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-44 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

The one unit TOOL-dWellOiledMachine-44, at the spec path `card:route` names.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

The job is complete when the spec stands at rev-8 with every item in `brief:items` done, every check in `brief:acceptance` passes over it, and the unit is returned in `authored` or `refused` in the shape `return` names.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-2-spec-writer.md]
