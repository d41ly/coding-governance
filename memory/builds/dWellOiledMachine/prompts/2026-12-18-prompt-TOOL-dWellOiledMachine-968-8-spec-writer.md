**Serves:** log TOOL-dWellOiledMachine-968
**Caused-by:** TOOL-dWellOiledMachine-968

# gov-spec-writer handoff — TOOL-dWellOiledMachine-968

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-968 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-8-spec-writer.md role-sha=f481a5bda682 task-sha=3aeb757b29a1 -->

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
- unit: TOOL-dWellOiledMachine-126 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-126.md
- unit: TOOL-dWellOiledMachine-968 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-968.md
- unit: TOOL-dWellOiledMachine-969 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-969.md
- unit: TOOL-dWellOiledMachine-970 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-970.md
- unit: TOOL-dWellOiledMachine-971 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-971.md
- unit: TOOL-dWellOiledMachine-972 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-972.md
- unit: TOOL-dWellOiledMachine-973 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-973.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-8-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-968`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Write the fourth revision of spec TOOL-dWellOiledMachine-968 to the decision in `brief:goal`. Work through `brief:items` 1 to 4 in order: revise R4 and §8 F3, grade every unit text with the real graders before you return, correct the lens-notes count, and align the sibling specs.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-6-prompt-writer.md task-sha=8e1f8eae0e38

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
Unit 968's third pass (workflow run `wf_a99ac218-622`, 2026-12-18) handed back without a commit, against spec 968
rev-3. `tools/playbook/instruction_units.py#check_one_fact` reds two active `definition` units that share one term,
the text before ` — `, as well as two units whose texts hash alike. R4 types four tier2-review units `definition`
that share terms: the finder's and the skeptic's `DURABILITY — BEFORE you return, …` lines, and `#renderIntent`'s
two `SIBLING CONTEXT — …` branches. AC4 cannot hold. The builder probed the four texts against `#VALUE_RE`,
`#DEFINITION_RE` and `#check_one_fact` and saw both reds.

Three passes have each found one more instance of a grader the rule did not model, so this revision gates the class.
The main loop decided by BUILD-METHOD M3 on 2026-12-18. R4 types a unit in its order. Where any arm of
`#check_statement` or `#check_one_fact` reds the type it chose, the unit takes F3's code span: one code span around
one word already in its text, so it types `constraint`, and the pass lists the word in its acceptance ledger. R7 and
AC5 already admit R4's code spans, so no prompt word changes.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
1. Revise R4 and §8 F3 to the decision above. The §4 Evidence bullet on `#check_one_fact` names both of its arms,
   the identical-text arm and the shared-term arm.
2. Grade before you return. Write a probe that applies R1 to R11 to each harness script specs 968 to 973 migrate,
   producing every unit text and type the rules give, and pass them all, as one population, to the real functions
   `#check_statement`, `#check_one_fact` and the `#BUDGET_BYTES` check, imported from
   `tools/playbook/instruction_units.py`. The builder's import probe and the scratchpad's `trace.js`,
   `staticlines.js` and `r4cut.js` are starting points. Report each red and the rule that clears it. Pin the counts
   with their date. A red no rule clears is named in §4 with its own rule.
3. Fold the smaller finding. The RUN INTEGRITY line's lens-notes branch nests a `'no lens that ran'` fallback, so
   R9 gives four lens-notes texts and eight combinations. Correct the count where §4 states it.
4. Align specs 969 to 973 where they restate R4's typing or F3. Each aligned spec gets one rev bump and one §9 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
- The step 2 probe, run over every unit text the rules give across the six scripts, reports no red from
  `#check_statement`, `#check_one_fact` or the budget check.
- Spec 968 holds no rule that contradicts another rule or a criterion.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`
  each exit 0 on every spec written.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
The spec-token checker and hygiene check 12 over every spec written. The step 2 probe imports the graders as
functions. It runs no gate CLI and no suite. No code is written.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md@487ce2d32231 class=claimed -->

```
- No change to spec 21's renderer, to `#BUDGET_BYTES`, to `#check_statement`, to `#check_one_fact`, or to any CLOSED
  spec (P19).
- No edit to `tools/`.
- No prompt reworded.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-968.md@384be656caef class=claimed -->

```
# TOOL-dWellOiledMachine-968 — tier2-review's agent() prompts move into its rendered PROMPTS region, and the harness migration rule

**Status:** INPROGRESS · rev-3 · 2026-12-18 · node a · Tier-2 · base 2513c881 · streams tooling · order 81 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-968-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-968-2-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-3-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-3-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-4-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-4-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-5-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-5-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief.md) | journal | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Every prompt the review harness hands an agent is composed in code, outside the unit registry, its
grammar and its budgets (gap-rt-20). TOOL-dWellOiledMachine-21 builds the harness side of the
message templates and hands each script's prompts to its own unit (its §8 F10). This unit moves
tier2-review's five prompt texts into its rendered `PROMPTS` region, and states once the migration
rule TOOL-dWellOiledMachine-969 to TOOL-dWellOiledMachine-973 apply to the other five scripts.

## 2. Scope (IN)

- **S1** — The migration rule, §4 "The migration rule", R1 to R11: how a harness text becomes
  sections, slots and units on spec 21's interface without changing what the prompt says. This unit
  applies it to tier2-review, and the five sibling units apply it to their scripts. Observed by AC1,
  AC2, AC5.
- **S2** — tier2-review's sections and units. One `## harness.tier2-review.<key>` section per text
  and per fragment of §4 "This script's texts", in the harness-prompt template spec 21 S1 creates,
  and the fixed text of each as rows of `tools/workflows/instructions.toml` by R4. Observed by AC2,
  AC4.
- **S3** — The call sites. The checklist, resume-probe and synthesis texts reach
  `tools/workflows/tier2-review.template.js#runWithRetries` as `renderHarnessPrompt(...)` results
  their callers render (spec 21 S6, F7). `tools/workflows/tier2-review.template.js#buildLensCall`
  sets `prompt` from one, and the verify fan's `agent(` call
  (`tools/workflows/tier2-review.template.js@41a7425d:2181`) takes one. Each composing helper of §4
  holds no prompt prose: it chooses sections and fills slots. Observed by AC1, AC2.
- **S4** — The region. `render_playbook.py --render-scope messages` writes the script's
  `gov:harness-prompts` region into `tools/workflows/tier2-review.template.js` (spec 21 S4), and the
  workflows kit's render carries it into `tools/workflows/tier2-review.js`. Observed by AC3, AC7.
- **S5** — The two rule arrays leave the code. `#PROBE_RULES` and `#WALK_RULES` are deleted, each
  rule a unit of its section. `tools/workflows/tier2-review.template.js#inputPrint` hashes those
  sections' rendered text, read from `PROMPTS`, so a reworded rule still moves the review key, as the
  arrays do at this base. The kit's README and the lens catalogue's comment name the sections in
  their place. Observed by AC6.
  **Readers:** by name: `tools/workflows/README.md`, `tools/workflows/lenses.toml`,
  `tools/workflows/tier2-review.test.sh`. by value: `tools/workflows/tier2-review.template.js#inputPrint`,
  `tools/workflows/tier2-review.template.js#probeBlock`, `tools/workflows/tier2-review.template.js#renderWalkBrief`.
- **S6** — The suite re-pointed. Each arm of `tools/workflows/tier2-review.test.sh` that reads a
  moved literal from the source reads it from the region instead, the probe-rule arm first (§7).
  Observed by AC6.
- **S7** — The meaning kept. tier2-review may drive this build's own reviews, so the pass changes no
  prompt's meaning: each recorded prompt equals today's but for the lines and marks R3 and R4 force.
  Observed by AC5.

## 3. Non-goals (OUT)

- Spec 21's interface: the templates, the slot-line grammar, the `messages` scope, the region's
  `PROMPTS`, `fillSlots` and `renderHarnessPrompt`, and its §8 F10 to F13. This unit cites them and
  changes none.
- The lens briefs. Each is a row of `tools/workflows/lenses.toml`, rendered into the marked lens
  literals by `tools/workflows/render_lenses.py`; a brief stays there and enters its find prompt as
  a slot value.
- Text that is not a prompt: `log` lines, thrown errors, agent labels, schemas, and the return's
  fields and notes, such as `tools/workflows/tier2-review.template.js#renderRerunTail`.
- Rewording a prompt, or merging two prompts into one.
- The other five scripts' prompts, which TOOL-dWellOiledMachine-969 to TOOL-dWellOiledMachine-973
  move.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-21` — the harness-prompt template, the `message` namespace, the unit form, the `messages` render scope that writes the region, and `renderHarnessPrompt` with its one-pass fill; unbuilt and ordered first, and nothing here renders without it
- **hands-off** `TOOL-dWellOiledMachine-969` — §4 "The migration rule" and §8 F1 to F8, which that unit applies to unattended-build's prompts
- **hands-off** `TOOL-dWellOiledMachine-970` — §4 "The migration rule" and §8 F1 to F8, which that unit applies to drift-audit-code's prompts
- **hands-off** `TOOL-dWellOiledMachine-971` — §4 "The migration rule" and §8 F1 to F8, which that unit applies to drift-audit-state's prompts
- **hands-off** `TOOL-dWellOiledMachine-972` — §4 "The migration rule" and §8 F1 to F8, which that unit applies to unattended-unit's prompt
- **hands-off** `TOOL-dWellOiledMachine-973` — §4 "The migration rule" and §8 F1 to F8, which that unit applies to orient-counterfactual's prompt

## 4. Design

### Evidence

Read at base `2513c881`.

- Spec 21 §4 "The population at this base" counts tier2-review at 4 `agent(` sites and 5 texts,
  PINNED 2026-12-06. Re-checked: the sites are `#runWithRetries`'s call, the two finder fans' calls
  over `#buildLensCall`, and the verify fan's call. `#runWithRetries` serves three callers, the
  checklist agent, the resume probe and the synthesis, so the texts are checklist, probe, find,
  verify and synthesis.
- The find and verify texts open with `tools/workflows/tier2-review.template.js#renderBrief`, which
  composes `#renderIntent` and branches on the review kind, the role, the round and the prior
  findings. The find text adds `#probeBlock` over `#PROBE_RULES`, `#renderWalkBrief` over
  `#WALK_RULES`, `#checklistBlock` and `#SEVERITY_RUBRIC`, and `#keyDirHow` sits in its durability
  line. The synthesis text carries `#SEVERITY_RUBRIC` and one line per finding.
- `#inputPrint` hashes `PROBE_RULES` on the spec kind and `WALK_RULES` on a whole-design run, so a
  reworded rule moves the review key. The suite's arm replacing the rule
  `'Time a stated wall-clock goal once, when one run of it is bounded.'` asserts that
  (`tools/workflows/tier2-review.test.sh@411f3c3a:926`).
- `tools/workflows/tier2-review.test.sh` evaluates the whole script as an `AsyncFunction` with stub
  agents that record each label and prompt, and asserts on the recorded prompts, for example that the
  `PROBE POLICY` slice is byte-identical across finders and skeptics. Outside the script, only that
  suite spells these prompts' phrases (`git grep -F` over `tools/`, 2026-12-06).
- A slot name is `[a-z-]+` (`tools/roles/roles_lib.py#WORK_ORDER_SLOT_RE`). The checklist text
  carries the brace span `{checklist}`, which a slot named `checklist` would fill (spec 21 F13).
- A unit's `type` is graded by `tools/playbook/instruction_units.py#check_statement`: a constraint
  needs a value by `#VALUE_RE`, a digit or a code span, and an `enforced-by`; a definition opens as
  `#DEFINITION_RE` reads it; a directive opens with a modal; a pointer opens with a trigger word.
  `#BUDGET_BYTES` caps a `block` unit at 600 bytes (PINNED 2026-12-06) and a `line` unit at 200 bytes (PINNED 2026-12-06), and
  `tools/playbook/tag_index.py#TAG_MAX_BYTES` caps a tag at 64 bytes (PINNED 2026-12-06).
- `tools/workflows/check-workflow-syntax.js` parses each script and, in a second pass, reds a code
  line carrying `git commit` and no ` -- `. The region's lines are code lines to it.
- `#BUDGET_BYTES` grades a unit's text as UTF-8 bytes (`tools/playbook/instruction_units.py#check_unit_row`).
  The builder's first pass traced the base's prompts over the suite's stubs (workflow run
  `wf_37555c0d-fff`, 2026-12-18). Fixed lines over 600 bytes include the severity rubric, the
  skeptic's fix question and the synthesis's report, items and record-opening lines. Each of these
  splits at sentence boundaries into parts within the cap.
- The synthesis's RUN INTEGRITY counts line, the line after its `RUN INTEGRITY - state these` line
  (`tools/workflows/tier2-review.template.js@444deae3:2798`), is one sentence of clauses joined by
  `; ` and `, `. Its R9 copies combine the `fixJudge` branch with the three lens-notes texts.
  Traced over the suite's stubs with one-digit values it measured 708 bytes, and 790 under
  `fixJudge: 'class'`. As unit text, each value a `{name}` kebab-cased from its expression, it
  measured 914 to 1,066 bytes across the six combinations. Its `; ` cuts give parts of 414 bytes and
  at most 596 (PINNED 2026-12-18, at HEAD `86c76213f`). The second pass handed back on
  it (workflow run `wf_dbc57048-656`, 2026-12-18), and rev-2's figure of 551 bytes for the longest
  sentence had missed it.
- unattended-build's spec-commit stage holds a fixed line, its step 2
  (`tools/workflows/unattended-build.template.js@bc0175d4:1463`), of 1,968 bytes with `{repo}`.
  Its sentence opening `Its lines, in order:` measured 1,414 bytes, and its `; ` cuts give parts of
  272, 566 and 574 bytes (PINNED 2026-12-18, at HEAD `86c76213f`).
- Every other fixed line of the six scripts specs 968 to 973 migrate cuts at sentence boundaries,
  and no sentence among them measured over 559 bytes (PINNED 2026-12-18, at HEAD `86c76213f`). No
  line needs the `, ` cut, and none is left without a cut. tier2-review was read by the builder's
  trace over the diff-kind, spec-kind and `fixJudge: 'class'` arguments. All six scripts were read
  statically: each `+` and ternary chain of literals joined, each value read as an 18-byte `{name}`,
  and both branches of a ternary kept, which over-reads. A candidate over the cap was then read by
  hand. The static read does not check a line composed across two functions, and it reads a lens
  brief as the slot value §3 leaves it. One lens brief holds a 666-byte sentence, and
  `#BUDGET_BYTES` never grades it. Five candidates are no prompt text under §3: the meta
  description, a disposal fault string, the DEGRADED note and two `nextAction` strings.
- `tools/playbook/instruction_units.py#check_one_fact` reds two active units whose texts hash alike.
  A unit whose `scope` holds several `message.<key>` selectors is one row, and each section renders
  the units it selects in `tools/playbook/instruction_units.py#derive_unit_selection`'s order: level,
  then manifest path, then row order (`tools/playbook/render_playbook.py#render_message_section`).
- `render_playbook.py --render-scope messages` writes each `harness.` section into its script's
  region and each `hooks.` section into its kit's `messages.json`
  (`tools/playbook/render_playbook.py#run_messages_scope`), so no harness key lands in
  `tools/workflows/messages.json`.
- A section renders its lines in their order, a slot line as `{<name>}` on a line of its own and its
  units line as its units' lines (`tools/playbook/render_playbook.py#render_message_section`).
  `tools/playbook/render_playbook.py#read_message_sections` takes units and slot lines in any order.
  A second units line selecting the section's key would render its units again, so a section holds
  one. The fill replaces every `{name}` its section declares (`tools/hooks/render-message.js#renderSlots`),
  so a declared value in a unit's text and its slot line each render it.
- `#renderBrief` returns whole lines and a blank line
  (`tools/workflows/tier2-review.template.js@41a7425d:1851`), and the find and verify texts open with
  it.
- Some branches hold a value inside a line: the finder identity
  (`tools/workflows/tier2-review.template.js@41a7425d:1892`), the probe's diff key path
  (`tools/workflows/tier2-review.template.js@41a7425d:1673`), `#keyDirHow`
  (`tools/workflows/tier2-review.template.js@41a7425d:1749`), and the per-finding line's grades clause and
  ` run=` value (`tools/workflows/tier2-review.template.js@41a7425d:2651`).
- The synthesis wraps four copied values in marker lines, each closer followed by a branch or its
  branch's end (`tools/workflows/tier2-review.template.js@41a7425d:2936` to `:2956`). The suite asserts
  `<<<ROUND`, the round line and `ROUND>>>` as consecutive lines
  (`tools/workflows/tier2-review.test.sh@411f3c3a:2400`). A unit holding only a marker line carries no
  digit, code span, em dash, modal or trigger word, so no statement type grades it (`#check_statement`).

### The migration rule

These rules apply spec 21 S1, S4, S6 and F13 to a harness text. They decide nothing spec 21
decides, and §8 F1 to F8 record the choices they make.

- **R1 — Keys.** One section per prompt text, `harness.<script>.<stage>`, and one per fragment a text
  composes: a helper's output, a prose constant, a run-time variant or a per-item line. Each
  fragment's key is `harness.<script>.<name>`, `<name>` one segment naming the helper or constant
  it replaces. A unit's tag is `unit.harness.<script>.<stage-or-name>.<part>`, within the 64-byte cap.
- **R2 — Variants (F2).** Prose a caller chooses at run time, a ternary's branch or a `||` fallback,
  is one section per branch. The caller renders the branch it takes and passes the text as a slot
  of the section around it. A branch that is the empty string has no section. Spec 21 S4 renders
  every slot line as a line, so branches that stand side by side at one place, and the fragment
  after them, reach it as one slot value. The caller joins the texts it renders on a line break, so a
  branch not taken adds no line. A line break is no prompt text under R6.
- **R3 — Values (F1).** A value today's prompt carries inside a line is `{name}` at its place in the
  unit text. A value or rendered fragment that today's prompt carries as whole lines is its slot
  line alone, at its place, but for R10's copied values. A section holds one units line, so its fixed text is one run. A whole-line
  slot line stands before that run (R11) or after it, and fixed text on both sides of one is two
  sections, the later passed in as a later slot. The slot line declaring an in-line value
  stands last in its section, and renders that value once more on its own line (spec 21 S4): the
  grammar's one forced addition, one line per in-line value. A section whose fixed text opens a
  code fence closes it in the same units, so its value lines land after the fence and never inside a
  block an agent runs.
- **R4 — Units (F3, F5).** Each unit holds whole lines of one fixed run, at most 600 bytes (PINNED 2026-12-06) as
  `#BUDGET_BYTES` grades it, at level 6, with `budget` `line` where its text fits 200 bytes (PINNED 2026-12-06)
  and `block` otherwise. A fixed line longer than the cap is cut, and its parts stand in
  consecutive units, one part each, in order. A cut puts a line break in place of one space outside a
  code span, and changes no word. The line is cut first at sentence boundaries, a sentence boundary
  being the space after a `.`, `?` or `!` that a capital letter follows. Each part runs to the last
  boundary that keeps it within the cap, which gives the fewest cuts. Where no sentence boundary
  keeps it within the cap, the part runs to the end of its sentence, and that sentence is cut the
  same way at its clause boundaries, each the space after a `;`. A part no clause boundary brings
  within the cap is cut the same way at the space after a `,`. These cuts are the one change the cap
  adds. A part no `, ` brings within the cap has no cut, and the pass hands back naming its line.
  §4 "Evidence" names the two lines that take clause cuts at HEAD `86c76213f`, and no line there
  needs the `, ` cut. A unit text that two sections hold alike, as R9's host-line copies and the
  parts R4 cuts from them do, is one unit whose `scope` names each section's `message.<key>`, since
  `#check_one_fact` reds two units of one text. Its row stands where each section's units, read in
  `#derive_unit_selection`'s order, give that section's lines in order. Where no row order serves
  every section, the pass hands back naming the sections. A unit's `type` is
  `constraint` where its text holds a value by `#VALUE_RE`, with `enforced-by` the string
  `none — a prompt line the agent reads; the return schema holds what it returns`. Otherwise it is
  `definition` where its text opens in the definition shape. A unit with neither takes one code span
  around one word already in its text, adding no word, and the pass names each such word in its
  acceptance ledger.
- **R5 — Slot names.** A slot name is `[a-z-]+` and never a single-word brace span its section's
  fixed text carries, so `{checklist}` stays prose. A value from an agent's return keeps the
  sanitizer the caller applies today, such as `#renderPromptLine`, and is never read again by the
  fill (spec 21 F13).
- **R6 — No prose in code.** Every `agent(` call, and every shared helper's call, takes a
  `renderHarnessPrompt('<key>', {...})` result whose key is a single-quoted literal at the call site
  that picks the text. Outside the region, the script holds no string literal of prompt text.
- **R7 — Meaning kept.** For fixed arguments, each prompt the script hands an agent equals the one it
  handed at the base, but for R3's value lines, R4's cuts at sentence, clause and comma boundaries,
  and R4's code spans. The probe of AC5 observes it.
- **R8 — Generated copies.** A script whose `.template.js` renders to its `.js` carries the region in
  the template, and the workflows kit's render copies it. Placeholders such as `{{TOOL_ROOT}}` pass
  the fill verbatim (spec 21 F13), so that render still fills them.
- **R9 — A branch holding a value (F6).** A branch R2 makes a section, whose text sits inside a line
  and holds a value, renders its whole host line. Each branch's section holds that line's fixed text
  around the branch, so the value lines R3 adds follow the line and never split it. A host line
  holding several such branches takes one section per combination of them, bounded by that line's
  branches. §4 "Evidence" names this base's cases.
- **R10 — Copy markers (F7).** A copy-marker closer whose next line in its section would be a slot
  line or the section's end keeps its bytes and never stands as a unit alone. At this base these are
  `ROUND>>>`, `TWIN>>>`, `WALK TABLE>>>` and `APPENDIX>>>`. Such a closer shares one unit with its
  opener and the fixed line before the opener, or that line's last part where R4 cuts it, and that
  line types the unit under R4. The value
  copied between the markers stands in that unit's text as `{name}` on a line of its own, placed as
  R3 places an in-line value: its slot line stands last in the section and renders the value once
  more, after the closer. A closer that fixed text follows, `SHAPE>>>` at this base, shares a unit
  with that text under R4 alone.
- **R11 — A leading fragment (F8).** A fragment the base carries as whole lines ahead of a text's
  fixed run, as `#renderBrief`'s output opens the find and verify texts, is a slot line standing
  before its section's units line. Spec 21's grammar reads and renders a section's lines in their
  order (§4 "Evidence"), so R3's "last" binds the slot lines of in-line values alone.

### This script's texts

| Text | Site | Composed from | Variants (R2) |
|---|---|---|---|
| checklist | `#runWithRetries`, stage `resume:checklist` | the step list, `{{TOOL_ROOT}}` kept | none |
| probe | `#runWithRetries`, stage `resume:probe` | the step list, the subject list | spec against diff kind, step 2 and the key line |
| find | `#buildLensCall`, both finder fans | `#renderBrief`, `#renderIntent`, the identity line, the lens brief, `#probeBlock`, `#renderWalkBrief`, the lens note, `#checklistBlock`, `#SEVERITY_RUBRIC`, the durability line, the return line | kind, role, durability, walk, lens note, checklist share |
| verify | the verify fan's `agent(` | `#renderBrief`, the skeptic's rules, `#SEVERITY_RUBRIC`, the batch's findings | kind, role, durability, walk |
| synthesis | `#runWithRetries`, stage `synth` | the report brief, the walk gaps, one line per finding by verdict, `#SEVERITY_RUBRIC` | walk, twinned runs, refuted and same-address blocks |

The builder derives the full section list from these helpers under R1 and R2. AC2 holds the list
and the calls equal both ways, so no count is pinned here.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `harness.tier2-review.<stage>`, `harness.tier2-review.<name>` | section keys, `message.` members | the harness-prompt template |
| `unit.harness.tier2-review.<stage-or-name>.<part>` | unit tags | `tools/workflows/instructions.toml` |

No code identifier is minted: `PROMPTS`, `fillSlots` and `renderHarnessPrompt` are spec 21's,
rendered into the region. `#PROBE_RULES` and `#WALK_RULES` are deleted, so the naming cells grade
nothing new.

### Migration

A review's resume files are keyed by `#inputPrint`. Hashing the rules' rendered text in place of the
two arrays moves every key once, so a review resumed across the upgrade dispatches its finders again.
An adopter receives the region with the workflows kit.

### Files touched (estimate)

- `tools/workflows/tier2-review.template.js` — S3, S4, S5
- `tools/workflows/tier2-review.js` — the workflows kit's render of the template
- `tools/workflows/instructions.toml` — S2's units
- `tools/playbook/templates/harness-prompt.template.md` — S2's sections
- `tools/workflows/tier2-review.test.sh` — S6, and each arm whose prompt needle spans a value line
  R3 adds or a boundary R4 cuts
- `tools/workflows/README.md` and `tools/workflows/lenses.toml` — S5, the two lines naming `WALK_RULES`
- `memory/map/generated/symbols.json` — the region's functions and the deleted constants
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md` — the
  index renders the close moves

### Alternatives rejected

- **One section per combination of variants.** `#renderBrief` alone branches five ways, so the find
  text would need dozens of near-identical sections (§8 F2).

## 5. Production-readiness checklist

- security — a slot value from an agent's return, such as a finding's claim, is filled once and never
  read again (spec 21 F13), so a returned `{repo}` is not expanded; the caller's sanitizer stays (R5).
- perf / scale — one fill per prompt. Each prompt grows by one line per in-line value (R3), by each
  value R10 copies once more, and by one line per cut R4 makes at a sentence, clause or comma
  boundary.
- error / empty / loading states — a missing declared slot throws naming the key and the slot (spec 21
  S6), before any agent spawns for that prompt.
- observability — `--check-render --scope messages` names a drifted region by path.
- risks — this script runs every Tier-2 review, this build's included, so a broken render stops
  reviews; AC5's probe and AC7's parse run before the pass commits. R10's second copy of a copied
  table follows its closer, and the copy instruction names the text between the markers alone.
- testing — AC1 to AC7, and §7's arm.
- migration — §4 "Migration": review keys move once.
- user docs — N/A — no page under `help/` quotes these prompts; `help/runtime.md` documents how a
  harness adds a message (spec 21 S9).

## 6. Acceptance criteria

- **AC1** — When `sed '/\/\* gov:harness-prompts \*\//,/\/\* \/gov:harness-prompts \*\//d' tools/workflows/tier2-review.template.js | grep -cF -e 'You are the CHECKLIST AGENT' -e 'You are the RESUME PROBE' -e 'Emit CONCRETE findings only' -e 'SEVERITY RUBRIC - grade' -e 'PROBE POLICY —' -e 'WALK RULES:' -e 'You are an adversarial skeptic' -e 'SIBLING CONTEXT —' -e 'INTENT — what this change' -e 'CONFIRMED findings (survived' -e 'Time a stated wall-clock goal' -e 'Write the Tier-2 review report for'`
  runs, it prints `0`.
  Red when: a prompt text is still composed in code outside the region.
  figure: PINNED, the same command prints `15` at base `2513c881`, measured 2026-12-06.
- **AC2** — When the sorted, de-duplicated key literals of the `renderHarnessPrompt('harness.tier2-review.`
  calls outside the region of `tools/workflows/tier2-review.template.js` are compared by `comm -3`
  with the template's `## harness.tier2-review.` headings, it prints nothing, and
  `grep -cP "agent\(\s*[\x22\x27\x60]" tools/workflows/tier2-review.template.js` prints `0`.
  Red when: a section no call renders, a call naming no section, or an `agent(` call handed a literal.
- **AC3** — When `python tools/playbook/render_playbook.py --check-render --scope messages` runs after
  the pass, it exits 0; after one `unit.harness.tier2-review.` row's text changes, it exits 1 naming
  `tools/workflows/tier2-review.template.js`.
  Red when: a stale region passes.
- **AC4** — When `python tools/playbook/instruction_units.py schema one-fact` and
  `python tools/playbook/instruction_units.py grammar` run, neither prints a red naming a
  `unit.harness.tier2-review.` tag.
  Red when: a unit is over its budget, untyped, or typed against its text, as a lone copy-marker
  closer would be, or two units hold one text, as two rows of one R9 host-line part would.
- **AC5** — When a scratchpad probe, `node prompt-trace.js`, evaluates the
  base's render, read by `git show` at `2513c881`, and the pass's `tools/workflows/tier2-review.js`
  the way the review harness's suite evaluates the script, with that suite's recording stubs and its
  diff-kind, spec-kind and whole-design arguments, and `diff` compares the two printed
  prompt traces, every changed line is one of three. It is a value line R3 adds, R10's copies
  included; a line of a run R4 cut from one base line, the run joined by one space equal to that
  line and each cut at a boundary R4 gives it, a sentence boundary or, inside a sentence over the
  cap, a clause or comma boundary; or a line differing only by R4's code spans.
  Red when: a prompt loses, reorders or rewords a line, a cut falls where R4 gives none, a branch
  not taken adds a line, or a fill expands `{checklist}`.
  cost: one node run per argument set, seconds; the builder writes the probe from the suite's stubs.
- **AC6** — When the AC5 probe runs over a copy of the pass's script whose region rewords the rule
  `Time a stated wall-clock goal once, when one run of it is bounded.`, the spec-kind run returns a
  `key` other than the unreworded run's.
  Red when: `#inputPrint` still hashes a removed `PROBE_RULES` array, so the key stands still.
- **AC7** — When `node tools/workflows/check-workflow-syntax.js tools/workflows/tier2-review.js`
  runs, it exits 0.
  Red when: the region does not parse, or a region line carries `git commit` with no ` -- `.

## 7. Gates

`tier2-review self-test` · `verifier fan-out self-test` · `review-join self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `recall floor` · `recall floor arms` · `review-protocol parity (kit vs dogfood)` · `workflow script syntax` · `instruction units (schema, one fact)` · `instruction grammar (statement types, provenance lock)` · `instruction render (one renderer of record)` · `memory hygiene` · `lexicon naming predicates`

The legs the Files touched guards trip are derived by
`python tools/check-spec-tokens.py --legs-for <path>...` over §4's paths; the parity, syntax and
instruction legs carry no guard and are named for the region and the units they read.

New arm: tools/workflows/tier2-review.test.sh · covers AC6 · the probe-rule arm re-pointed to the region's text, staged against an input print that still hashes the removed `PROBE_RULES` literal · none
New arm: tools/workflows/tier2-review.test.sh · covers AC5 · each arm whose prompt needle spans a value line R3 adds or a boundary R4 cuts, re-pointed to the rendered prompt, staged against a prompt that loses the needle's line or rejoins a cut line · none

## 8. Open questions

- **F1 — Where does a value a prompt carries inside a line go?** Options: (a) `{name}` at its place in
  the unit text, its declaring slot line last in the section, so every sentence keeps its text and
  the prompt gains one value line per in-line value, which spec 21 S4's slot line forces; (b) each
  such sentence reworded to name the value, the value on its slot line alone; (c) a slot declared
  without a rendered line, a change to spec 21's interface that the brief's non-goals exclude. Option
  (b) rewords sentences the brief asks this pass to keep, and (c) fails the first veto. RESOLVED
  (agent, 2026-12-06, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-964-migration-specs-brief.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How does a prompt with run-time variants map to sections?** Options: (a) each variant and
  each composed fragment its own section, the caller passing its render as a slot of the section
  around it; (b) one section per combination of variants, shared text in units scoped to several
  sections; (c) one section per combination, shared text copied. Option (b) multiplies sections by
  every independent choice, and (c) types one fact in many rows. RESOLVED (agent, 2026-12-06,
  delegated): (a), by the same rule and brief as F1.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — How is a unit typed whose text holds no value and no definition shape?** Options: (a) one
  code span around one word already in it, adding no word; (b) a modal prepended to make it a
  directive, adding a word. Option (b) changes the sentence. RESOLVED (agent, 2026-12-06, delegated):
  (a), by the same rule and brief as F1.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Where does the migration rule live?** Options: (a) here, in §4, which the five sibling units
  consume by their edges; (b) restated in each of the six specs. Option (b) is one fact in six places.
  RESOLVED (agent, 2026-12-06, delegated): (a), by the same rule and brief as F1.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — How does a fixed line longer than R4's cap become units?** Options: (a) the line cut at
  sentence boundaries into consecutive units, a line break in each cut space's place; (b) the unit
  cap raised for harness units; (c) a unit holding part of a line, which the renderer joins. Option
  (b) changes `#BUDGET_BYTES`, a governance constant its owner holds, which an unattended run may not
  change. Option (c) changes spec 21's renderer, which §3 excludes. RESOLVED (agent, 2026-12-18,
  delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief, on the hand-back of workflow run
  `wf_37555c0d-fff`. Rev-3 extends (a) for a sentence over the cap: it is cut at its last `; `
  outside a code span that keeps each part within the cap, and else at its last `, `. Rewording the
  sentence is excluded by §3, and raising `#BUDGET_BYTES` needs the owner. RESOLVED (main loop,
  2026-12-18, delegated): by the same fork rule and the brief
  2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief, on the hand-back of workflow run
  `wf_dbc57048-656`.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F6 — Where does a branch go whose text holds a value inside a line?** Options: (a) its section
  holds the whole host line, so its value lines follow the line; (b) its section holds the branch
  alone, filled into the host line, so the value lines its slot lines render split that line. Option
  (b) breaks a sentence across lines, which R7 refuses. Option (a) types the host line's fixed text
  in each branch's section, bounded by that line's branches. RESOLVED (agent, 2026-12-18, delegated):
  (a), by the same rule and brief as F5.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F7 — How is a unit typed that holds a copy-marker closer?** Options: (a) the closer shares a unit
  with its opener and the line before it, the copied value in that unit as `{name}`, which renders
  it once more after the closer; (b) the closer a unit alone, typed by a code span around its marker
  word; (c) a statement type, or a grading exemption, for a marker line. Option (b) changes the bytes
  the synthesis copies between and the suite asserts. Option (c) changes `#check_statement`'s grammar,
  which no unit of this build owns. Option (a) grows the prompt by the copied value. RESOLVED (agent,
  2026-12-18, delegated): (a), by the same rule and brief as F5.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F8 — Where does a fragment go that opens a text?** Options: (a) its slot line before the
  section's units line, which spec 21's grammar reads in order; (b) the fragment its own section,
  carrying the text's fixed run as a later slot. Option (b) puts the find text's start under each
  brief variant's key, so `harness.tier2-review.find` would not hold it. RESOLVED (agent, 2026-12-18,
  delegated): (a), by the same rule and brief as F5.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-06 · initial draft, by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-964-migration-specs-brief.
- rev-2 · 2026-12-18 · S1 · §3 · §4 · §5 · AC4 · AC5 · §7 · §8 F5 to F8 · R4's cap cuts an over-cap
  line at sentence boundaries, and R7 and AC5 admit the cut. R2 joins side-by-side branches, R3 lets
  a whole-line slot open a section, and R9 to R11 rule the three gaps of the hand-back of workflow
  run `wf_37555c0d-fff`. AC4 to AC7 re-checked and the AC5 arm's staging revised, by the brief
  2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief.
- rev-3 · 2026-12-18 · §4 · R4 · R7 · §5 · AC4 · AC5 · §7 · §8 F5 · R4 cuts a sentence over the cap
  at its clause boundaries, `; ` and then `, `, and R7, AC5 and §5 admit and count that cut. §4
  "Evidence" corrects rev-2's longest-sentence figure and names the RUN INTEGRITY counts line and
  unattended-build's step 2 line, measured over the six scripts. R4 states that a unit text two
  sections hold alike is one unit placed in file order, and AC4 runs `one-fact`.
  `tools/workflows/messages.json` leaves Files touched, since no harness key lands there. The status
  stays as the main loop sets it. A spec-audit correction on the hand-back of workflow run
  `wf_dbc57048-656`, by the brief 2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief.

## 10. Reuse audit

The seams extended are spec 21's: the harness-prompt template, the `message` namespace, the unit
manifest of the owning kit, the `messages` render scope and `renderHarnessPrompt` (S1, S3, S4, S6).
The workflows kit's template render carries the region to the `.js`, and the suite's `AsyncFunction`
evaluation is the model for AC5's probe. The probe
`python tools/codebase-map/reuse_lookup.py "move a workflow harness agent prompt into a rendered prompt table with slots"`,
run 2026-12-06, ranked `load_workflows`, `derive_repository_slot` and `extract_prompt_marker`
(`tools/roles/roles_lib.py`), and `derive_slot_units` (`tools/playbook/overlay.py`). Each reads
roles, work orders or overlay units, and none renders a harness prompt, so no existing code seam fits
beyond spec 21's. Rev-2's cut and typing rules read `#BUDGET_BYTES` and `#check_statement` as they
stand and add no seam. Rev-3's shared units read `#check_one_fact` and `#derive_unit_selection` as
they stand, and the clause cut adds none. `tools/workflows/render_lenses.py` is the precedent for
rendered prose in a harness template, and its lens briefs stay its own (§3).

Recall terms used: `python tools/memory-recall/query.py "how does a workflow harness agent prompt
move into a rendered prompts region" --terms "harness prompt PROMPTS region renderHarnessPrompt slot
section units workflows template agent tier2-review migration"`
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@a78e6e934f49 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@a78e6e934f49 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-126 · spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-126.md
- unit: TOOL-dWellOiledMachine-968 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-968.md
- unit: TOOL-dWellOiledMachine-969 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-969.md
- unit: TOOL-dWellOiledMachine-970 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-970.md
- unit: TOOL-dWellOiledMachine-971 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-971.md
- unit: TOOL-dWellOiledMachine-972 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-972.md
- unit: TOOL-dWellOiledMachine-973 · spec memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-973.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

TOOL-dWellOiledMachine-968 is revised. TOOL-dWellOiledMachine-969, TOOL-dWellOiledMachine-970, TOOL-dWellOiledMachine-971, TOOL-dWellOiledMachine-972 and TOOL-dWellOiledMachine-973 are aligned, each only where it restates R4's typing or F3.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

The job is complete when every line of `brief:acceptance` holds on every spec written and each unit in the population appears in `authored`, `alreadyPresent` or `refused`. Any red the step 2 probe finds must already be cleared by a rule or named in §4 with its own rule.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-8-spec-writer.md]
