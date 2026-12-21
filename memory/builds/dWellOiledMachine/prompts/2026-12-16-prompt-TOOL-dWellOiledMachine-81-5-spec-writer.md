**Serves:** log TOOL-dWellOiledMachine-81
**Caused-by:** TOOL-dWellOiledMachine-81

# gov-spec-writer handoff — TOOL-dWellOiledMachine-81

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-81 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-5-spec-writer.md role-sha=f481a5bda682 task-sha=42cd968daef5 -->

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
- unit: TOOL-dWellOiledMachine-81 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-5-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-81`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise spec 81 (memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md, now INPROGRESS at rev-5) to rev-6, applying the three edits under brief:items. Ground them in brief:goal, keep within brief:non-goals, and edit that spec alone, under the allowance.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-3-prompt-writer.md task-sha=a00f2c940e09

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
Unit 81's builder handed the unit back unbuilt a second time on 2026-12-16, at `8cdecdcc5`, with two blocking
defects in spec 81 rev-5.

First, the stall line's new key `payload-keys` (S2, the §4 Inventory row, AC3) is outside the runtime journal's key
grammar. `tools/runtime/journal.py` admits keys matching `_KEY_RE`, `[a-z][a-z0-9_]*` with an optional dotted suffix
and no hyphen, and `write_journal_line` refuses any other key. The builder probed it on a scratch repository:
`journal.py write stall ... payload-keys=error,session_id` was refused with exit 2 and wrote nothing, and the same
call with `payload_keys` wrote the line. Built as written, the recorder would lose every stall line, AC3 and AC5 could
never pass, and unit 65's hold would never fire.

Second, §4 Files touched omits `tools/runtime/kit.toml`. Its project-owned `[[files]]` list names each fixture under
`tools/runtime/fixtures/`, and the runtime self-test asserts that list equals the files there, so S3's new
`tools/runtime/fixtures/stall/limit-transcript.jsonl` needs a row in it, or the `runtime selftest` leg §7 names goes
red.

The main loop resolved both by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority. The key
grammar is the runtime kit's line contract, which every journal reader shares, so the key changes and the grammar
does not: the key is spelled `payload_keys`. The fixture gets its row in the kit descriptor, as every other fixture
under `tools/runtime/fixtures/` has.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
1. S2, the §4 Inventory row and AC3 spell the key `payload_keys`, and AC3 expects
   `payload_keys=error,session_id,transcript_path`. Say in S2 that the key obeys `tools/runtime/journal.py`'s key
   grammar, citing it by `path#symbol`.
2. §4 Files touched gains `tools/runtime/kit.toml`, for S3's fixture row in the project-owned `[[files]]` list, and S3
   says the fixture is named there.
3. Bump the rev to rev-6 and the date to 2026-12-16, keep the status INPROGRESS, and record the revision in §9 with a
   citation of this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
The following checks pass over spec 81:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "payload-keys" <that path>` prints only §9's revision line, if anything.
- `grep -n "kit.toml" <that path>` prints the Files touched row and S3.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
The spec-token checker and hygiene check 12, over spec 81. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md@a55969486fff class=claimed -->

```
- No code, and no change to the journal's key grammar.
- No edit to any other spec: spec 65 and spec 47 are CLOSED and frozen.
- Rev-5's S5, AC4 and AC5 stand; they are not re-opened.
- §8 stays with no open questions; the forks above are resolved, and their resolution is recorded in §9.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md@ef6427c1eb62 class=claimed -->

```
# TOOL-dWellOiledMachine-81 — the stall line's reset read from the transcript's measured limit record, never from an unmeasured payload field

**Status:** INPROGRESS · rev-5 · 2026-12-16 · node a · Tier-2 · base 0689e7fa · streams tooling · order 55 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-81-deviation-811.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-81-deviation-811.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-90 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-1 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md`),
finding 16, item H2, at HIGH. TOOL-dWellOiledMachine-65 S1 has `extractResetUtc(data)` read "the payload
field TOOL-dWellOiledMachine-6 S9's sidecar parser reads for the reset", but 6 S9 names no field, the
`StopFailure` payload was never measured (`tools/unattended/stall-recorder.js@344024e0:30-33`, even
`error` is UNVERIFIED), and 65's §3 forbids measuring it. A builder must invent the field, 65 AC1's
hand-made payload is green by construction, and a real limit yields `reset=none`, so the hold never
fires. This unit rests the reset on a source this tree has measured: the session transcript's
API-error record, whose `quotaLimits.resetsAt` runlog already reads
(`tools/runlog/extract.py#_scan_assistant`). It also puts
back the measurement 65 dropped, by recording which top-level keys the payload carried.

## 2. Scope (IN)

- **S1** — The reset from the transcript. `extractResetUtc(data)` in
  `tools/unattended/stall-recorder.js` reads the file `data.transcript_path` names, at most its last
  262144 bytes, and takes the LAST JSON line carrying `isApiErrorMessage: true` and a `quotaLimits`
  object whose `status` is `rejected`. Its `resetsAt`, an integer of epoch seconds, is rendered in
  extended ISO 8601 form with seconds and a trailing `Z` (as `2026-10-27T09:00:00Z`), the form `renderUtc` and the journal write. No
  `transcript_path`, an unreadable transcript, no such record, or a `resetsAt` that is not a positive
  integer gives `none`. The reading is runlog's (`tools/runlog/extract.py#_scan_assistant`): the
  same record, the same three keys. Observed by AC1, AC2.
- **S2** — The payload's shape recorded. The stall line gains
  `payload-keys=<the payload's top-level keys, sorted, comma-joined>`, each key kept only when it
  matches `[A-Za-z0-9_]+`, so the first real stall measures what `StopFailure` hands over without
  publishing any value. Observed by AC3.
- **S3** — The measured record pinned as a fixture. `tools/runtime/fixtures/stall/limit-transcript.jsonl`
  holds three lines: a user line, an assistant line, and one API-error line whose `quotaLimits` carries
  exactly the key set measured on node a (§4), its values replaced by fixture values and its
  `resetsAt` set to `1789000000`. Observed by AC1.
  **Readers:** by name: READER NOT IN TREE — the stall fixture file is created by this item. by value: NO VALUE READERS — its values are fixture values no product code reads.
- **S4** — The reader stays one. `supervise.py`'s hold (65 S2) reads `reset` from the line unchanged;
  no Python reader of the transcript is added, and `extractResetUtc` stays the one reader of the
  reset. S5's fixture helper writes a transcript and reads none. Observed by AC4.
- **S5** — The fixture plant moves to a transcript. `tools/runtime/supervise.py#run_stall_recorder`
  keeps its signature `(repo, session, resets_at, limit="five_hour")`, and both callers stay as they
  are: `tools/runtime/supervise.py#run_plant_limit` (a reset an hour ahead) and the stub `claude` in
  `tools/runtime/limits_fixture.py` (a weekly reset a week ahead). It writes one JSON line to
  `limit-transcript.jsonl` in the repo's common git dir, resolved by
  `tools/runtime/supervise.py#resolve_common_dir`, so the file is never tracked and no fixture commit
  carries it. That line is the API-error record in the shape S3's API-error line carries:
  `isApiErrorMessage: true` and a `quotaLimits` object holding S3's key set, its `rateLimitType` at
  `limit` and its `resetsAt` at `int(resets_at)`. The payload names that file as `transcript_path`
  and no longer carries `quotaLimits`, so the recorder reads the planted reset through S1 alone.
  The docstring of `tools/runtime/limits_fixture.py` names the transcript in place of the payload
  field. Observed by AC4, AC5.
  **Readers:** by name: `tools/unattended/stall-recorder.js`, whose `extractResetUtc` is the one
  reader of the payload's `quotaLimits` and which S1 moves to the transcript. by value: NO VALUE READERS — the dropped
  object carried fixture values, and the reset they planted is read from the transcript by S1.

## 3. Non-goals (OUT)

- No change to the hold, its ceiling or the hand-over: 65 S2, TOOL-dWellOiledMachine-6 S9 and
  TOOL-dWellOiledMachine-47 stand.
- No measurement of `StopFailure` values: S2 records key names only.
- The text corrections of spec 65 itself, the "basic form" label and its §3 and §5 lines, are findings
  12, 33 and 53, carried by the minors batch TOOL-dWellOiledMachine-90.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-65` — `extractResetUtc`, the stall line's `reset` field and the hold that reads it, which this unit grounds on the transcript's measured record
- **hands-off** `TOOL-dWellOiledMachine-91` — `extractResetUtc` and the stall fixture, which that unit bounds by session, record age and reset (finding 17)
- **hands-off** `TOOL-dWellOiledMachine-94` — S1's sentence, §10's seam, AC3's payload and the symbol render (findings 15, 24, 30, 31)

## 4. Design

### Evidence

- `quotaLimits` on an API-error transcript record, MEASURED 2026-10-27 on node a, read only, over
  `~/.claude/projects/**/*.jsonl`: 145 files carry it, and of the first 384 occurrences 361 read
  `{"status":"rejected","resetsAt":<10 digits>,"unifiedRateLimitFallbackAvailable":false,"rateLimitType":"five_hour","overageStatus":"rejected","overageDisabledReason":"org_level_disabled","isUsingOverage":false}`
  and 23 the same with `seven_day`. PINNED; re-derive with
  `grep -rhoE '"quotaLimits":\{[^}]*\}' --include=*.jsonl ~/.claude/projects`.
- The research record of this chain measured the same field: 650 occurrences in 208 files, every one
  `rejected` (`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-platform.md:34`).
- runlog reads `quotaLimits.status`, `rateLimitType` and `resetsAt` from that record
  (`tools/runlog/extract.py#_scan_assistant`).
- `transcript_path` is read from a `Stop` payload by `tools/hooks/format-guard.js#checkStop`; on
  `StopFailure` it is UNVERIFIED, which S2's key list measures at the first real stall, and its
  absence gives `none` (S1), never a guessed instant.
- `stall-recorder.js` exports `extractResetUtc` and runs `main` only as the main module
  (`tools/unattended/stall-recorder.js@344024e0:122-123`), so `extractResetUtc` is testable by
  `require`.
- Two fixture paths plant a limit through the payload today. `tools/runtime/supervise.py#run_stall_recorder`
  builds a `StopFailure` payload carrying `quotaLimits.resetsAt` and no `transcript_path`, and both
  `tools/runtime/supervise.py#run_plant_limit` and the stub `claude` in
  `tools/runtime/limits_fixture.py` call it. Once S1 lands, both would read `reset=none` and the limit
  hold would never fire, which S5 answers.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `payload-keys` | stall journal line key | none |
| `tools/runtime/fixtures/stall/limit-transcript.jsonl` | fixture | none |

### Files touched (estimate)

- `tools/unattended/stall-recorder.js`: S1, S2
- `tools/runtime/fixtures/stall/limit-transcript.jsonl`: S3
- `tools/unattended/stall-recorder.test.sh`: the arm in §7
- `tools/runtime/supervise.py`: S5, `run_stall_recorder` alone
- `tools/runtime/limits_fixture.py`: S5, its module docstring alone

### Alternatives rejected

- **A capability row naming the payload's reset field, refusing while unmeasured.** A session limit
  cannot be staged on demand, so the row would stay unmeasured and the hold would never fire; the
  transcript record is already measured.
- **The hold reading the transcript in Python through runlog's extractor.** The runtime kit would
  import the runlog kit across a copy-install boundary, and the hold would need the act session's
  transcript path, which the recorder is handed directly.
- **One fixed fixture transcript for both plants.** The two plants set different resets relative to
  the clock, an hour and a week ahead, so one committed file cannot serve them; S5 writes each
  plant's transcript at run time.

## 5. Production-readiness checklist

- security — the line carries an instant and key names, never payload or transcript text.
- perf / scale — one bounded read of 256 KiB per stall, on an event that fires once per refused turn.
- error / empty / loading states — every missing input gives `reset=none`, which 65's hold already
  handles.
- observability — `payload-keys` shows what the harness handed over.
- risks — a harness that renames `quotaLimits` reads `none` everywhere at once; runlog's limit reading
  breaks at the same moment, so the drift is visible in two places.
- testing — AC1 to AC5 and the arm in §7.
- migration — none: the line gains a key, and readers of `key=value` fields ignore one they do not
  read.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

- **AC1** — When `node -e "console.log(require('./stall-recorder.js').extractResetUtc({transcript_path: '<root>/tools/runtime/fixtures/stall/limit-transcript.jsonl'}))"`
  runs, it prints `2026-09-10T00:26:40Z`, the extended form of `1789000000`.
  Red when: the reset is read from a payload field the fixture does not carry, and `none` prints.
- **AC2** — When the same call names a transcript holding no API-error line, or no `transcript_path`,
  it prints `none`.
  Red when: an instant is invented for a payload with no limit record.
- **AC3** — When the recorder runs on a bound fixture session's payload carrying keys `session_id`,
  `transcript_path`, `error` and `bad-key`, `journal.py read --class stall --last 1` prints
  `payload-keys=error,session_id,transcript_path`.
  Red when: the key list is missing, or carries a key outside `[A-Za-z0-9_]+`.
- **AC4** — When `git grep -n "resetsAt" -- tools/runtime tools/unattended` runs, it names three
  files only: `tools/unattended/stall-recorder.js` as the one reader,
  `tools/runtime/supervise.py` inside `run_stall_recorder` as the one writer, and S3's fixture
  transcript.
  Red when: a second reader of the reset appears, or `tools/runtime/limits_fixture.py` still spells
  the payload field.
- **AC5** — When `python tools/runtime/supervise.py --fixture --plant limit` runs, it prints
  `supervise: ok · limit · AC4 limit: the recorder journals one stall line carrying the reset`, the
  `stall` line's `reset=` being the instant `run_plant_limit` planted an hour ahead, and ends
  `supervise: PASS — 0 failed`.
  Red when: the plant still hands the reset in the payload's `quotaLimits`, and the stall line reads
  `reset=none`.

## 7. Gates

`unattended kit gate` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `runtime selftest` · `runtime points registry`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/unattended/stall-recorder.test.sh · covers AC1 AC2 AC3 · the fixture transcript read by a recorder taking the reset from a payload field, and a payload key outside the key grammar · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-1 promotions, finding
  16 (H2).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-91, TOOL-dWellOiledMachine-94.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/fixtures/stall/limit-transcript.jsonl` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-5 · 2026-12-16 · §2 S4, S5 · §4 · §6 AC4, AC5 · the builder handed the unit back unbuilt at
  `7e5060d3b`: S1 would leave both fixture limit plants reading `reset=none`, and AC4 was red at
  HEAD. Fork resolved by the main loop under the build method's M3, at the lowest rung that keeps the
  callers as they are: `run_stall_recorder` writes the transcript and names it as `transcript_path`,
  so the recorder keeps one reader of the reset and the fixture helper is its one writer. Stale
  citations moved to `path#symbol` or blob-pinned lines. By the brief
  2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.

## 10. Reuse audit

The seam reused is runlog's reading of the transcript's limit record
(`tools/runlog/extract.py#_scan_assistant`): the same record and keys, read in the recorder's language because
the recorder is the one place handed the transcript path. The probe
`python tools/codebase-map/reuse_lookup.py "read the session limit reset time from the transcript"`
ranked `read`, `read_text`, `read_conf` and `read_journal` by name stem, none a limit reader; the
recall query below ranked TOOL-dWellOiledMachine-65 first, the unit this one grounds.

Recall terms used: `python tools/memory-recall/query.py "where is the session limit reset time
measured" --terms "quotaLimits resetsAt rateLimitType rejected transcript StopFailure stall recorder
limit hold reset"`
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@af01908681d9 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@af01908681d9 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-81 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

TOOL-dWellOiledMachine-81 only. Its spec is the one file edited.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Before you write S2's `path#symbol` citation, read the key grammar in tools/runtime/journal.py, the symbol brief:goal names. Before you write S3's sentence and the Files touched row, read the project-owned `[[files]]` list in tools/runtime/kit.toml.

### framing:no-stop

Stop when all three brief:items edits are in the spec and every check under brief:acceptance passes over it: the spec-token checker and hygiene check 12 both exit 0, `payload-keys` appears only in §9's revision line or nowhere, and `kit.toml` appears in the Files touched row and in S3. Then return TOOL-dWellOiledMachine-81 under authored.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-5-spec-writer.md]
