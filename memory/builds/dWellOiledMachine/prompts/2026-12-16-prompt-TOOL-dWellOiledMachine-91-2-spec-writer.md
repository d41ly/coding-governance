**Serves:** log TOOL-dWellOiledMachine-91
**Caused-by:** TOOL-dWellOiledMachine-91

# gov-spec-writer handoff — TOOL-dWellOiledMachine-91

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-91 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-2-spec-writer.md role-sha=f481a5bda682 task-sha=399eab76f92e -->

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
- unit: TOOL-dWellOiledMachine-59 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-59.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-91`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise spec 91 to rev-5, as brief:goal and brief:items state. Align it to unit 81 as built at b6713dd31, spell its keys in the journal's grammar, leave the CLOSED spec 81 unedited, and bring the fixture plant's timestamp into scope. Only spec 91 is written, inside the allowance. brief:non-goals bounds the revision.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-1-prompt-writer.md task-sha=d189b0367e85

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
TOOL-dWellOiledMachine-81 is built and CLOSED at `b6713dd31`, from its rev-6. Spec 91 was written against 81's
rev-1, and four of its statements no longer hold at HEAD. The main loop found them before dispatching 91 and
resolved each by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, so that 91's builder
does not hand the unit back.

1. **Key grammar.** S3, the §4 Inventory and AC6 mint the stall line key `limit-record`, and S3 names 81's key
   `payload-keys`. The runtime journal admits only keys matching `tools/runtime/journal.py#_KEY_RE`, which has no
   hyphen, and `write_journal_line` refuses any other key, so the recorder would lose every stall line. Unit 81
   built its key as `payload_keys`. The key is spelled `limit_record`, and 81's is cited as `payload_keys`.
2. **A frozen spec.** S4 bumps spec 81's rev and rewrites its AC1 and AC2, §4 Files touched lists spec 81, and
   AC7 greps spec 81. Spec 81 is CLOSED, and a CLOSED spec is frozen (principle.p19), so 91 may not edit it. Under
   91's freshness test, 81's AC1 and AC2 as written call `extractResetUtc` on the real clock and read the fixture
   as stale. 91 therefore owns the standing observation of those two criteria: the `stall-recorder.test.sh` cases
   observing 81 AC1 and AC2 pass S4's clock as the second argument. 91 states in its own §4 that 81's AC1 and AC2
   text is superseded by those cases. S4's rev bump and AC7 are dropped, and spec 81 leaves Files touched.
3. **The fixture plant.** `tools/runtime/supervise.py#run_stall_recorder` writes the planted API-error record
   that 81 S5 added. That record carries `sessionId` and no `timestamp`. S1's age test parses the record's
   `timestamp`, so the plant would read `stale`, and 81 AC5 (`python tools/runtime/supervise.py --fixture --plant
   limit`) and 65's hold would stop firing. The planted record gains a `timestamp` in the transcript's own form,
   the hook clock's present, so S1 accepts it. `tools/runtime/supervise.py` joins Files touched, for
   `run_stall_recorder` alone, and an acceptance criterion runs that fixture and sees it pass.
4. **Stale citations.** S2 cites `tools/unattended/run-lease.js:206` by line, and S4's Readers line says the
   fixture and `extractResetUtc` are unbuilt at HEAD. Line cites move to `path#symbol` or blob-pinned lines, and the
   Readers line names the built files.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
1. S3, the §4 Inventory row and AC6 spell the new key `limit_record`, and S3 cites 81's built `payload_keys`. Say
   that both keys obey the journal's key grammar, citing `tools/runtime/journal.py#_KEY_RE`.
2. Drop S4's rev bump of spec 81 and AC7, and drop spec 81 from §4 Files touched. S4 keeps the fixture's dated
   API-error line and the test cases' clock. §4's Evidence says that 81's AC1 and AC2 text, frozen at CLOSED, is
   superseded for the standing observation by those test cases.
3. Add an item for `tools/runtime/supervise.py#run_stall_recorder`: its planted record gains a `timestamp` at the
   moment it is written, in the form the fixture's line carries. Add Files touched `tools/runtime/supervise.py:
   run_stall_recorder alone`, and an acceptance criterion: `python tools/runtime/supervise.py --fixture --plant
   limit` ends `supervise: PASS — 0 failed`, its stall line's `reset=` being the planted instant and its
   `limit_record=` reading `last`.
4. Move line cites to `path#symbol` or blob-pinned lines. Bring the Readers lines up to date with 81 as built at
   `b6713dd31`. Read each cited file at HEAD.
5. Bump to rev-5, dated 2026-12-16. Keep the status as it is, and record the revision in §9 with a citation of this
   brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
The following checks pass over spec 91:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-91.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "limit-record\|payload-keys" <that path>` prints only §9's revision line, if anything.
- `grep -n "spec-TOOL-dWellOiledMachine-81" <that path>` prints no Files touched row and no acceptance criterion.
- `grep -n "supervise.py" <that path>` prints the new item, its Files touched row and its criterion.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
The spec-token checker and hygiene check 12, over spec 91. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-built-81-brief.md@97dc473f52b1 class=claimed -->

```
- No code, and no change to the journal's key grammar.
- No edit to any other spec: spec 81 and spec 65 are CLOSED and frozen.
- S1's freshness test and S2's outputs stand as written, apart from the renamed key.
- §8 stays with no open questions; the forks above are resolved, and their resolution is recorded in §9.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-91.md@3eabeab77a4f class=claimed -->

```
# TOOL-dWellOiledMachine-91 — the stall reset taken only from a limit record that is this session's, recent and still in force

**Status:** DEFERRED · rev-4 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 56 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-91-deviation-911.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-91-deviation-911.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-27-review-TOOL-dWellOiledMachine-91-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-91-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-2 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md`),
finding 17, item H1, at HIGH. TOOL-dWellOiledMachine-81 S1 has `extractResetUtc` take the LAST
rejected `quotaLimits` record in the transcript's final 256 KiB, and checks neither that its
`resetsAt` is still ahead nor that the record belongs to the stall being recorded. One transcript can
carry an earlier limit's record, so when the current record is not yet on disk, or the stall is not a
quota refusal, the recorder returns a past reset. TOOL-dWellOiledMachine-65's hold then relaunches at
once into the limit, the wake loop TOOL-dWellOiledMachine-47 exists to stop. This unit accepts a record
only when it is this session's, written within a bound of the hook firing, and its reset is still
ahead; anything else gives `none`. It also records, on the stall line, where the accepted record sat,
so the first real stall measures the flush ordering this spec cannot.

## 2. Scope (IN)

- **S1** — The freshness test. `readLimitRecord(data, nowMs)` in `tools/unattended/stall-recorder.js`
  reads the window 81 S1 reads and takes the LAST JSON line carrying `isApiErrorMessage: true` and a
  `quotaLimits` object whose `status` is `rejected`, as 81 S1 does. It accepts that record only when
  all three hold: its `sessionId` equals `data.session_id`; `resetsAt * 1000` is greater than `nowMs`;
  and `Date.parse(<its timestamp>)` lies within `RESET_RECORD_MAX_AGE_SECONDS` (300) of `nowMs`, either
  side. A record failing any test is refused, and no earlier record is tried, since an earlier one is
  older still. `nowMs` defaults to `Date.now()`, the hook's own clock. Observed by AC1, AC2, AC3, AC4.
- **S2** — One reader, two outputs. `readLimitRecord` returns `{reset, limitRecord}`: `reset` is the
  accepted `resetsAt` rendered by `lease.renderUtc(new Date(resetsAt * 1000))`
  (`tools/unattended/run-lease.js:206`), or `none`; `limitRecord` is `last` when the accepted record is
  the last JSON line of the window, `earlier` when accepted with later lines after it, `stale` when a
  rejected record was found and refused by S1, and `none` when there is no window or no such record.
  `extractResetUtc(data, nowMs)` returns `readLimitRecord(data, nowMs).reset`, so 65's and 81's caller
  is unchanged. Observed by AC1, AC5.
- **S3** — The measurement on the line. The stall journal line gains
  `limit-record=<last|earlier|stale|none>` beside 81 S2's `payload-keys`, so the first real stall shows
  whether the API-error record was already the transcript's last line when `StopFailure` fired.
  Observed by AC6.
- **S4** — The fixture dated. The API-error line of `tools/runtime/fixtures/stall/limit-transcript.jsonl`
  (81 S3) carries `sessionId` `fixture-session` and `timestamp` `2026-09-10T00:25:00.000Z`, 100 seconds
  before its `resetsAt` of `1789000000`. Spec 81 takes a rev bump at this unit's pass whose AC1 and AC2
  pass the clock `Date.parse('2026-09-10T00:25:20Z')` as the second argument, its §9 line naming this
  unit and finding 17, and the `stall-recorder.test.sh` cases observing 81 AC1 and AC2 pass the same
  clock. Observed by AC1, AC7.
  **Readers:** by name: READER NOT IN TREE — the fixture and `extractResetUtc` are TOOL-dWellOiledMachine-81's and -65's, unbuilt at HEAD. by value: `stall-recorder.test.sh`'s cases for 81 AC1 and AC2, which read the fixture's reset under the clock this item passes.

## 3. Non-goals (OUT)

- No change to which record is a limit record, the window size or the `none` rendering: 81 S1 stands.
- No change to the hold, its ceiling or the hand-over: 65 S2, TOOL-dWellOiledMachine-6 S9 and
  TOOL-dWellOiledMachine-47 stand.
- Re-pointing 65's and 47's plants to a transcript, and the narrowing of 81 AC4, are finding 18 (M13),
  carried by the minors batch TOOL-dWellOiledMachine-94, which plants a transcript dated by this unit's
  rule.
- No clock override in the hook's environment: the fixture cases pass `nowMs` through `require`.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-81` — `extractResetUtc`, the transcript window it reads, the stall fixture and the stall line's `payload-keys`, which this unit bounds by session, age and reset
- **hands-off** `TOOL-dWellOiledMachine-94` — the freshness rule, which the batch's re-pointed plants for 65 and 47 must satisfy by writing a transcript dated now with a reset an hour ahead (finding 18)
- **hands-off** `TOOL-dWellOiledMachine-97` — S4's rev bump of spec 81, AC7, the hands-off line to unit 94 and Files touched, amended before this unit builds (round-3 promotions audit, findings 6, 12, 19, 24 and 27)

## 4. Design

### Evidence

- An API-error transcript record carries `sessionId` and `timestamp` beside `quotaLimits`, MEASURED
  2026-10-27 on node a, read only, over one file of `~/.claude/projects/C--projects-coding-governance/`:
  its keys were `apiErrorStatus`, `cwd`, `entrypoint`, `error`, `gitBranch`, `isApiErrorMessage`,
  `isSidechain`, `message`, `parentUuid`, `perTurnEffort`, `quotaLimits`, `requestId`, `sessionId`,
  `timestamp`, `type`, `userType`, `uuid` and `version`, the timestamp in the form
  `2026-09-20T14:38:04.740Z`. PINNED; re-derive by reading the first `quotaLimits` line of any
  transcript under `~/.claude/projects` with `python -c "import json,sys; print(sorted(json.loads(sys.stdin.readline())))"`.
- 81 §4 measured 145 transcript files carrying the record and one node carrying hundreds of rejected
  records (`spec-81.md:67-71`), so a transcript holding an earlier limit's record is the ordinary case.
- runlog reads the same record and its `timestamp` (`tools/runlog/extract.py:648-653`, `:883`).
- `renderUtc` renders a `Date` at second precision with a trailing `Z`
  (`tools/unattended/run-lease.js:205-208`), and `stall-recorder.js` already calls it (`:74`).
- Whether `StopFailure` fires before or after the harness appends the turn's API-error record to the
  transcript is UNVERIFIED. S1's three tests make either ordering safe: a record not yet flushed leaves
  only older ones, which fail the age or reset test and give `none`. S3's `limit-record` value at the
  first real stall is the measurement.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `readLimitRecord` | function, `stall-recorder.js` | `read`, OK |
| `RESET_RECORD_MAX_AGE_SECONDS` | constant, `stall-recorder.js` | none |
| `limit-record` | stall journal line key | none |

### Files touched (estimate)

- `tools/unattended/stall-recorder.js`: S1 to S3
- `tools/runtime/fixtures/stall/limit-transcript.jsonl`: S4
- `tools/unattended/stall-recorder.test.sh`: the arm in §7 and S4's clock
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md` (S4's rev bump)
- `memory/map/generated/symbols.json` (re-rendered by `python tools/codebase-map/gen_map.py --write`,
  since `readLimitRecord` joins the symbol tier)

### Alternatives rejected

- **A future reset alone.** It still takes another session's record from a shared or copied
  transcript, and an old seven-day record whose reset is still ahead would hold a run for days on a
  limit that is not the one that refused this turn.
- **Falling back to the last record that passes.** Any record before the last rejected one is older
  than it, so a fallback can only return a record further from this stall.

## 5. Production-readiness checklist

- security — the line gains one closed-vocabulary value; no payload or transcript text is published.
- perf / scale — the same single 256 KiB read 81 S1 makes; three comparisons on one record.
- error / empty / loading states — every refused or missing record gives `reset=none`, the state 65's
  hold already handles, and `limit-record` says which refusal it was.
- observability — `limit-record` on every stall line.
- risks — a harness that writes the API-error record more than 300 seconds before `StopFailure` fires
  reads `stale` every time; the first real stall's `limit-record` shows it, and the constant is the
  calibration knob.
- testing — AC1 to AC7 and the arm in §7.
- migration — none: the line gains a key, and readers of `key=value` fields ignore one they do not read.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

Each `node -e` call runs from `tools/unattended/` and passes the fixture path as
`{session_id: 'fixture-session', transcript_path: '<root>/tools/runtime/fixtures/stall/limit-transcript.jsonl'}`
unless it says otherwise.

- **AC1** — When `node -e` requires the recorder module beside it and prints `readLimitRecord` over the
  payload at `2026-09-10T00:25:20Z` as JSON, it prints `{"reset":"2026-09-10T00:26:40Z","limitRecord":"last"}`.
  Red when: a fresh record of this session is refused and `none` prints.
- **AC2** — When the same call passes the clock `Date.parse('2026-09-10T00:26:41Z')`, one second after
  the reset and 101 seconds after the record, it prints `{"reset":"none","limitRecord":"stale"}`.
  Red when: a reset already past is returned.
- **AC3** — When the call reads a scratch copy of the fixture whose `1789000000` is replaced by
  `1789003600`, under the clock `Date.parse('2026-09-10T00:30:01Z')`, 301 seconds after the record, it
  prints `{"reset":"none","limitRecord":"stale"}`.
  Red when: a record older than `RESET_RECORD_MAX_AGE_SECONDS` is accepted because its reset is ahead.
- **AC4** — When the call passes `session_id: 'other-session'` under the AC1 clock, it prints
  `{"reset":"none","limitRecord":"stale"}`.
  Red when: another session's record is accepted.
- **AC5** — When the call reads a scratch copy of the fixture with one user line appended after the
  API-error line, under the AC1 clock, it prints `{"reset":"2026-09-10T00:26:40Z","limitRecord":"earlier"}`;
  and `extractResetUtc(<payload>, Date.parse('2026-09-10T00:25:20Z'))` prints `2026-09-10T00:26:40Z`.
  Red when: the position is misread, or `extractResetUtc` and `readLimitRecord` disagree.
- **AC6** — When the recorder runs as a hook on a bound fixture session's payload carrying `cwd`,
  `hook_event_name`, `session_id` `fixture-session` and the fixture's `transcript_path`, with
  `CLAUDE_PROJECT_DIR` unset, `journal.py read --class stall --last 1` prints a line carrying
  `reset=none` and `limit-record=stale`, the fixture's reset being past on the real clock.
  Red when: the line carries no `limit-record` key, or a past reset.
- **AC7** — When `grep -c "2026-09-10T00:25:20Z" 2026-10-27-spec-TOOL-dWellOiledMachine-81.md` runs
  over spec 81 after this unit, it prints 2 or more, AC1's and AC2's clocks.
  Red when: 81's AC1 still calls `extractResetUtc` on the real clock, which reads the fixture as stale.

## 7. Gates

`unattended kit gate` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `runtime selftest` · `runtime points registry`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/unattended/stall-recorder.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 · the fixture cases staged against 81 S1's reader taking the last rejected record with no session, age or reset test · none

## 8. Open questions

- **F1 — Which tests make a limit record current?** (a) `sessionId` equal to the payload's, `resetsAt`
  ahead of the hook's clock, and a `timestamp` within 300 seconds of it; (b) `resetsAt` ahead alone, the
  finding's minimum; (c) `sessionId` alone. (b) accepts a still-running seven-day record from an
  earlier turn and another session's record in a shared transcript; (c) accepts this session's past
  limit, the exact defect. (a) is the most capable option and needs no new surface: the three keys are
  measured (§4). The 300-second bound is a ceiling far above a turn's close and far below a five-hour
  window, named as a constant so the first real stall's `limit-record` can move it. RESOLVED (agent,
  2026-10-27, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-2 promotions, finding
  17 (H1).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-3
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-97.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/fixtures/stall/limit-transcript.jsonl` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams reused are 81 S1's window and record test, extended in place rather than beside it, and
`renderUtc` (`tools/unattended/run-lease.js:206`), which renders the reset as the recorder's journal
time already is. The probe `python tools/codebase-map/reuse_lookup.py "refuse a stale record read from
the tail of an append-only log"` ranked `read`, `read_text`, `records` and `read_conf` by name stem,
none a freshness test; the recall query below ranked TOOL-aWokenSentinel-4, the recorder's own spec,
and TOOL-dWellOiledMachine-81 first, the unit this one bounds. No existing freshness test over a
transcript record exists to reuse.

Recall terms used: `python tools/memory-recall/query.py "how fresh must the transcript limit record be
for the stall reset" --terms "quotaLimits resetsAt stale record freshness transcript StopFailure stall
recorder session timestamp"`
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@040e17e7673a class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@040e17e7673a class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-59 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-59.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

TOOL-dWellOiledMachine-91, at memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-91.md.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

The job is complete when the five brief:items are reflected in spec 91 at rev-5 and every check in brief:acceptance passes over spec 91. Each check-spec-tokens or hygiene check 12 finding is fixed before the return, or a checker refusal is named in it.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-91-2-spec-writer.md]
