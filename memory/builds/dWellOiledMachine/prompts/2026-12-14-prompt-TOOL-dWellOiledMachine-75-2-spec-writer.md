**Serves:** log TOOL-dWellOiledMachine-75
**Caused-by:** TOOL-dWellOiledMachine-75

# gov-spec-writer handoff — TOOL-dWellOiledMachine-75

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-75 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-2-spec-writer.md role-sha=f481a5bda682 task-sha=6b3640e02481 -->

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
- unit: TOOL-dWellOiledMachine-75 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-75`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise spec 75, memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md, as `brief:items` 1 to 4 lay out. Spec 75 then carries the corrected sketch line itself and supersedes spec 4's §4 sketch line. Rewrite S2 and AC4, change §4 Files touched, bump the rev and date in the status header, and add the §9 revision line. Then run the spec-token checker and hygiene check 12 over spec 75, as `brief:acceptance` states, and fix every finding.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-1-prompt-writer.md task-sha=35422d0b751d

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
Spec 75's S2 asks spec 4 to take a rev bump at unit 75's pass, so that spec 4's §4 sketch line reads
`any error -> exit 1, a failed pack`. AC4 observes that line by a grep over spec 4. Spec 4 went CLOSED at
`7347fd686`, and a CLOSED spec is frozen (P19: built work is never rewritten in place), so neither can be built as
written. The main loop resolved this fork by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority: spec 75 carries the corrected sketch line itself and
supersedes spec 4's §4 sketch line, and spec 4 is not edited. Unit 75's pass `5aaf0ad8e` built S1 and S3. This
revision rewrites S2 and AC4 so that the unit's builder can observe AC4 and close the unit.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
1. Rewrite S2 so that it states the corrected sketch line, `any error -> exit 1, a failed pack`, as carried by
   this spec. S2 also states that this line supersedes spec 4's §4 sketch line (`any error -> exit 2, the
   dispatcher refuses the prompt`), that spec 4 is CLOSED and not edited, and it cites P19 and this M3 decision.
   Keep the finding 60 citation.
2. Rewrite AC4 so that it observes the line by `grep -n "exit 1, a failed pack"` over spec 75, together with unit
   75's acceptance ledger naming spec 4 §4 and finding 60. AC4's `Red when:` names the case where spec 75 no longer
   carries the corrected line.
3. Drop spec 4's path from §4 Files touched, since this unit no longer writes it. Add `help/runtime.md`, which the
   pass `5aaf0ad8e` declared and wrote for the intake section's failed-pack text.
4. Bump the rev to rev-5 and the date to 2026-12-14, keep the status INPROGRESS, and record the revision in §9,
   citing this brief.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
`python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md`
and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` each exit 0, and
`grep -n "exit 1, a failed pack"` over spec 75 prints S2's line.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
The spec-token checker and hygiene check 12 over spec 75. No code is written, and no suite runs.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-sketch-brief.md@971d853a5bed class=claimed -->

```
- No code.
- No edit to spec 4 or to any other spec.
- No change to S1 or S3, which the pass `5aaf0ad8e` built as written.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md@29e502a54982 class=claimed -->

```
# TOOL-dWellOiledMachine-75 — an intake that cannot be written fails its pack, so the dispatcher refuses the prompt

**Status:** INPROGRESS · rev-4 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 41 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-75-deviation-751.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-75-deviation-751.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-75-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-75-acceptance-ledger.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 60, item H12, at HIGH. TOOL-dWellOiledMachine-4 S5 declares the intake pack class `record`
and has it refuse by exiting 2 on any write error; TOOL-dWellOiledMachine-10 S2 reads exit 2 as a
verdict, never lets a `record` pack block, and S6 counts a pack failed only on an exit other than 0
or 2. So when `requests/` is unwritable the prompt passes with no receipt and the owner's mandate is
lost silently, the outcome the unit exists to prevent. This unit makes a write error a failed pack,
which `runtime.hook-failure` `closed` refuses, and pins at the dispatcher that a `record` pack's exit
2 never blocks. The same mismatch in TOOL-dWellOiledMachine-8's returns pack is finding 13, carried
by the minors batch TOOL-dWellOiledMachine-79.

## 2. Scope (IN)

- **S1** — The failure exit. `intake.py hook` (`tools/runtime/intake.py`) exits 1 with one stderr line
  `intake — not written · <why>` on any error of `write_intake` or of its receipt append, and never
  exits 2. Under `runtime.hook-failure` `closed` the dispatcher then refuses the prompt with
  `BLOCKED by dispatch: pack intake failed (<why>) · hook-failure closed` (10 S6); under `open` it
  admits the prompt and journals `hook-failure`, the owner's chosen trade. Observed by AC1, AC2.
- **S2** — The sketch corrected. Spec 4's §4 "The hook" reads `any error -> exit 2, the dispatcher
  refuses the prompt`; spec 4 takes a rev bump at this unit's pass reading `any error -> exit 1, a
  failed pack`, its §9 line naming this unit and finding 60. Observed by AC4.
- **S3** — The dispatcher pins the rule. The dispatcher fixture of TOOL-dWellOiledMachine-10 gains a
  case in which a `record` pack exits 2 on `UserPromptSubmit`: the prompt is admitted and no
  `hook-failure` line is written, so a record pack can never be relied on to block by exit 2.
  Observed by AC3.

## 3. Non-goals (OUT)

- No change of the pack's class to `refuse`: §8 F1.
- No change to the payload-field handling: an absent field or unparsable stdin is finding 61, in the
  minors batch TOOL-dWellOiledMachine-79.
- No change to the returns pack: finding 13, in the same batch.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-4` — `intake.py hook` and its pack, whose error exit this unit changes
- **consumes-from** `TOOL-dWellOiledMachine-10` — the dispatcher's failed-pack rule (S6) and its fixture, which this unit's case extends
- **hands-off** `TOOL-dWellOiledMachine-90` — the fail-closed intake plant, staged by a file in place of `requests/` (finding 22)

## 4. Design

### Evidence

- 4 S5 declares `class record`, `failure closed` (`spec-4.md:57-66`), and its sketch maps any error to
  exit 2 (`spec-4.md:118`).
- 10 S2 says `warn` and `record` packs never block (`spec-10.md:44-52`); 10 S6 counts a pack failed
  on an exit other than 0 or 2 (`spec-10.md:71-76`).
- 4 AC5 expects `BLOCKED by dispatch: pack intake failed` and is deferred to unit 10
  (`spec-4.md:183-187`).

### Files touched (estimate)

- `tools/runtime/intake.py`: S1
- `tools/runtime/dispatch.test.sh`: S3's case
- `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-4.md` (S2's rev bump)

### Alternatives rejected

- **Class `refuse` with a refusal row.** §8 F1.

## 5. Production-readiness checklist

- security — an owner prompt with no receipt is refused under the default `closed`, never passed.
- perf / scale — none.
- error / empty / loading states — the failed-pack line names the cause.
- observability — under `open`, one `hook-failure` journal line per lost intake.
- risks — under `open`, a lost intake still passes; that is the owner's setting, journaled.
- testing — AC1 to AC4 and the arms in §7.
- migration — none.
- user docs — `help/runtime.md`'s intake section (4 S7) names the refused prompt.

## 6. Acceptance criteria

- **AC1** — When `python intake.py fixture --case unwritable` makes `requests/` read-only and pipes an
  owner prompt to `intake.py hook`, it exits 1 printing `intake — not written`.
  Red when: the hook exits 2 or 0 on a write error.
- **AC2** — When the same case runs the pack through `node dispatch.js UserPromptSubmit` under
  `runtime.hook-failure = "closed"`, the prompt is refused with `BLOCKED by dispatch: pack intake
  failed`.
  Red when: the prompt passes with no receipt.
- **AC3** — When the dispatcher fixture runs a planted `record` pack that exits 2 on
  `UserPromptSubmit`, the prompt is admitted and no `hook-failure` journal line is written.
  Red when: a `record` pack's exit 2 blocks.
- **AC4** — When `grep -n "exit 1, a failed pack" 2026-10-26-spec-TOOL-dWellOiledMachine-4.md` runs over
  spec 4, it prints the corrected sketch line, and §9 names this unit.
  Red when: the sketch still promises a refusal by exit 2.

## 7. Gates

`check-wiring self-test` · `policy fixtures` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/selftest.py · covers AC1 · the unwritable case staged against a hook that exits 2 · none
New arm: tools/runtime/dispatch.test.sh · covers AC2 AC3 · the intake pack's failure and a planted record pack's exit 2, staged against a dispatcher that blocks on a record pack's exit 2 · none

## 8. Open questions

- **F1 — How does an unwritable intake refuse the prompt?** (a) The hook exits 1, a failed pack,
  refused under `runtime.hook-failure` `closed`; (b) the pack becomes class `refuse` and refuses by
  exit 2 with a refusal row. (b) makes intake refuse by its own verdict whatever `runtime.hook-failure`
  says, overriding the owner's `open` choice for one pack, and adds a refusal row whose remedy an
  owner cannot act on mid-prompt; (a) routes the failure through the one rule every pack's failure
  takes. Rung 3, the option that reuses the dispatcher's seam. RESOLVED (agent, 2026-10-27,
  delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 60 (H12).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/intake.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seam reused is TOOL-dWellOiledMachine-10 S6's failed-pack rule, the one path by which any pack's
failure is refused or journaled. The probe
`python tools/codebase-map/reuse_lookup.py "refuse a prompt when its intake record cannot be written"`
ranked `records`, `CensusRefused`, `ScopeRefused` and `write_record` by name stem, none a hook's
failure path, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "what happens to an owner prompt when intake
write fails" --terms "intake pack UserPromptSubmit record class exit code failed pack hook-failure
closed refuse"`
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@386be7dbe710 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@386be7dbe710 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-75 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

One unit, TOOL-dWellOiledMachine-75. Its spec is the only file written.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Spec 4 is CLOSED and frozen, so it is not edited. The pass `5aaf0ad8e` already built S1 and S3, so neither changes (see `brief:non-goals`). No code is written and no suite runs (see `brief:gates`).

### framing:no-stop

The job is complete when spec 75 is at rev-5 dated 2026-12-14, still INPROGRESS, and S2, AC4, §4 Files touched and §9 read as `brief:items` asks. Both checks in `brief:acceptance` must exit 0, and the grep must print S2's line. Then return TOOL-dWellOiledMachine-75 under `authored`.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-75-2-spec-writer.md]
