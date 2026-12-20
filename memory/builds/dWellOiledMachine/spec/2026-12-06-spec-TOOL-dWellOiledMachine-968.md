# TOOL-dWellOiledMachine-968 — tier2-review's agent() prompts move into its rendered PROMPTS region, and the harness migration rule

**Status:** CLOSED · rev-4 · 2026-12-18 · node a · Tier-2 · base 2513c881 · streams tooling · order 81 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-12-06-build-TOOL-dWellOiledMachine-968-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-968-acceptance-ledger.md) | journal | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1264.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1264.md) | deviation | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1265.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1265.md) | deviation | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1266.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1266.md) | deviation | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1267.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1267.md) | deviation | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-widen-78.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-widen-78.md) | widen | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-968-widen-79.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-968-widen-79.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-968-deviation-1611.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-968-deviation-1611.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-968-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-968-2-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-1-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-3-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-3-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-4-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-4-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-5-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-5-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-6-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-6-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-8-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-8-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-clause-cut-brief.md) | journal | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.md) | journal | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-968-line-split-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Every prompt the review harness hands an agent is composed in code, outside the unit registry, its
grammar and its budgets (gap-rt-20). TOOL-dWellOiledMachine-21 builds the harness side of the
message templates and hands each script's prompts to its own unit (its §8 F10). This unit moves
tier2-review's five prompt texts into its rendered `PROMPTS` region, and states once the migration
rule TOOL-dWellOiledMachine-969 to TOOL-dWellOiledMachine-973 apply to the other five scripts.

## 2. Scope (IN)

- **S1** — The migration rule, §4 "The migration rule", R1 to R12: how a harness text becomes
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
- **hands-off** `TOOL-dWellOiledMachine-969` — §4 "The migration rule" and §8 F1 to F10, which that unit applies to unattended-build's prompts
- **hands-off** `TOOL-dWellOiledMachine-970` — §4 "The migration rule" and §8 F1 to F10, which that unit applies to drift-audit-code's prompts
- **hands-off** `TOOL-dWellOiledMachine-971` — §4 "The migration rule" and §8 F1 to F10, which that unit applies to drift-audit-state's prompts
- **hands-off** `TOOL-dWellOiledMachine-972` — §4 "The migration rule" and §8 F1 to F10, which that unit applies to unattended-unit's prompt
- **hands-off** `TOOL-dWellOiledMachine-973` — §4 "The migration rule" and §8 F1 to F10, which that unit applies to orient-counterfactual's prompt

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
  `; ` and `, `. Its R9 copies combine the `fixJudge` branch with the four lens-notes texts, so
  they are eight combinations. The supplied branch nests a `'no lens that ran'` fallback beside the
  read lenses, and either takes the unread clause or not. The fallback comes only with the unread
  clause, since a noted lens no run read is an unread one
  (`tools/workflows/tier2-review.template.js@444deae3:1494`), and the none-supplied branch is the
  fourth text. Traced over the suite's stubs with one-digit values it measured 708 bytes, and 790
  under `fixJudge: 'class'`. As unit text, each value a `{name}` kebab-cased from its last
  identifier, it measured 827 to 977 bytes across the eight combinations, and its `; ` cuts give
  parts of at most 595 bytes (PINNED 2026-12-18, at HEAD `dd67d425d`). Rev-3 counted three
  lens-notes texts and six combinations. The second pass handed back on this line (workflow run
  `wf_dbc57048-656`, 2026-12-18). Rev-2's figure of 551 bytes for the longest sentence had missed it.
- unattended-build's spec-commit stage holds a fixed line, its step 2
  (`tools/workflows/unattended-build.template.js@bc0175d4:1463`), of 1,968 bytes with `{repo}`.
  Its sentence opening `Its lines, in order:` measured 1,414 bytes, and its `; ` cuts give parts of
  272, 566 and 574 bytes (PINNED 2026-12-18, at HEAD `dd67d425d`).
- Every other fixed line of the six scripts specs 968 to 973 migrate cuts at sentence boundaries,
  and no sentence among them measured over 572 bytes (PINNED 2026-12-18, at HEAD `dd67d425d`). No
  line needs the `, ` cut, and none is left without a cut. The read is the rev-4 grading probe's,
  below, and rev-3's token read put it at 559 bytes. A lens brief
  is read as the slot value §3 leaves it. One lens brief holds a 666-byte sentence, and
  `#BUDGET_BYTES` never grades it.
- The rev-4 grading probe, a scratchpad pair `extract.js` and `grade.py`, gave the unit texts and
  types R1 to R12 give across the six scripts. It graded them as one population with the real
  `#check_statement`, `#check_one_fact` and `#check_unit_row`'s budget arm, imported from
  `tools/playbook/instruction_units.py` (PINNED 2026-12-18, at HEAD `dd67d425d`). It parses each
  script with the acorn parser node bundles. From each `agent(` call's first argument it follows
  string composition, declarations, assignments, pushes, parameters' call-site arguments and local
  functions' returns. It reads every other reference as a `{name}` kebab-cased from its last
  identifier, and expands each ternary and `||` in place, up to 400 combinations an expression. It
  gave 651 unit rows, 327 of them scoped to several sections. On first typing, 265 held no value and
  no definition shape, and 40 were a second definition of a held term. Another 11 hashed alike with
  a held text whose bytes differ. Each of these took F3's code span, six of them past a first word
  whose span hashed alike. The rows then type 604 `constraint` and 47 `definition`, and the three
  graders print no red, nor do they with the tree's 227 units added. Three rules were each seen red
  without them. R12 leaves 37 wordless runs to their callers; without it, 26 wordless units red
  `#check_statement` and one reds `#check_one_fact`. Without R4's two bytes of room, one spanned unit measures 602 bytes. With one
  line a unit in place of R4's fill, 159 units red `#check_statement` and two red
  `#check_one_fact`: a short line such as `  (none)` stands several times in one section, with
  fewer words than alike copies. The probe over-reads. It reads the literals of helpers that
  compose a value as prompt lines, and reads a ternary in place where R2
  makes it a section. It reads every member but `prompt` and `brief` as a value, and does not check
  a combination past its cap.
- `tools/playbook/instruction_units.py#check_one_fact` has two arms over active units. Its
  identical-text arm reds two units of one type whose texts hash alike under `#derive_unit_pin`, which
  folds each whitespace run to one space (`tools/memory-tree/design_lib.py#derive_pin_hash`), so two
  texts that differ only by a blank line hash alike. Its shared-term arm reds two `definition` units
  whose texts share the term before ` — `. The third pass handed back on the shared-term arm
  (workflow run `wf_a99ac218-622`, 2026-12-18). Rev-3's R4 typed four units `definition` that
  share terms: the finder's and the skeptic's `DURABILITY — BEFORE you return, …` lines, and
  `#renderIntent`'s two `SIBLING CONTEXT — …` branches.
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
decides, and §8 F1 to F10 record the choices they make.

- **R1 — Keys.** One section per prompt text, `harness.<script>.<stage>`, and one per fragment a text
  composes: a helper's output, a prose constant, a run-time variant or a per-item line, but for
  R12's wordless runs. Each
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
- **R4 — Units (F3, F5, F10).** Each unit holds whole lines of one fixed run, at level 6, with
  `budget` `line` where its text fits 200 bytes (PINNED 2026-12-06) and `block` otherwise. The cap
  is 598 bytes as `#BUDGET_BYTES` grades a text, two under its 600-byte `block` budget (PINNED
  2026-12-06), so the two backticks of F3's code span keep a unit within the budget. A run's lines
  fill its units in order: each unit takes the next whole line while its text stays within the cap.
  The fill adds no line to a unit holding a part a cut makes, nor to R10's closer unit, which holds
  the lines R10 names. A fixed line longer than the cap is cut, and its parts stand in
  consecutive units, one part each, in order. A cut puts a line break in place of one space outside a
  code span, and changes no word. The line is cut first at sentence boundaries, a sentence boundary
  being the space after a `.`, `?` or `!` that a capital letter follows. Each part runs to the last
  boundary that keeps it within the cap, which gives the fewest cuts. Where no sentence boundary
  keeps it within the cap, the part runs to the end of its sentence, and that sentence is cut the
  same way at its clause boundaries, each the space after a `;`. A part no clause boundary brings
  within the cap is cut the same way at the space after a `,`. These cuts are the one change the cap
  adds. A part no `, ` brings within the cap has no cut, and the pass hands back naming its line.
  §4 "Evidence" names the two lines that take clause cuts at HEAD `dd67d425d`, and no line there
  needs the `, ` cut. A unit text that two sections hold alike byte for byte, as R9's host-line
  copies and the parts R4 cuts from them do, is one unit whose `scope` names each section's
  `message.<key>`, since `#check_one_fact` reds two units of one text. Its row stands where each
  section's units, read in `#derive_unit_selection`'s order, give that section's lines in order.
  Where no row order serves every section, the pass hands back naming the sections. R4 types each
  unit in row order. A unit's `type` is `constraint` where its text holds a value by `#VALUE_RE`,
  with `enforced-by` the string
  `none — a prompt line the agent reads; the return schema holds what it returns`. Otherwise it is
  `definition` where its text opens in the definition shape. Where its text holds neither, or where
  an arm of `#check_statement` or `#check_one_fact` reds the type it chose against the units typed
  before it, the unit takes F3's code span. A second definition of a held term reds that way, and so
  does a text that hashes alike with a held text whose bytes differ. F3's code span is one code span
  around one word already in the text, adding no word, so the unit types `constraint`. A word is a
  run of letters outside a code span and a `{name}`, and the span goes around the first word whose
  span leaves every arm green; where none does, the pass hands back naming the unit. The pass names
  each spanned word in its acceptance ledger.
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
- **R12 — A wordless line (F9).** A fixed line holding no value by `#VALUE_RE` and no word, as R4
  defines a word, is wordless: `  - {p}`, `---` and a lone code fence are. A wordless line never
  stands as a unit alone. Where R4's fill would leave it alone, it joins the unit before it in its
  run, or the unit after it where it opens the run. Where that carries a unit past the 600-byte
  budget, the pass hands back naming the line. A run whose every line is wordless, such as a
  per-item line `  - {p}`, is no section. Its caller composes it as the value it fills, and R6
  counts no wordless literal as prompt text. §4 "Evidence" counts its cases at HEAD `dd67d425d`.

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
  value R10 copies once more, by one line per cut R4 makes at a sentence, clause or comma
  boundary, and by two backticks per code span F3 adds.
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
  closer would be, or two units hold one text, as two rows of one R9 host-line part would, or two
  definitions hold one term, as the finder's and the skeptic's `DURABILITY` lines would.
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
- **F3 — How is a unit typed whose text holds no value and no definition shape, or whose chosen
  type a grader reds?** Options: (a) one code span around one word already in it, adding no word,
  so it types `constraint`; (b) a modal prepended to make it a directive, adding a word; (c) the
  term or text reworded so no two units share it; (d) an exemption for harness units in
  `#check_one_fact`. Option (b) changes the sentence, and (c) rewords a prompt, which §3 excludes.
  Option (d) changes a grader no unit of this build owns. RESOLVED (agent, 2026-12-06, delegated):
  (a), by the same rule and brief as F1, for a text with neither. Three passes each found one more
  grader the rule had not modelled, so rev-4 gates the class. R4 types a unit in row order, and a
  unit whose chosen type an arm of `#check_statement` or `#check_one_fact` reds takes (a). Its span
  goes around the first word whose span leaves every arm green, and R4's cap keeps two bytes of room
  for it. RESOLVED (agent, 2026-12-18, delegated): (a), decided by the main loop by the build
  method's fork rule (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`)
  and the brief 2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief, on the
  hand-back of workflow run `wf_a99ac218-622`.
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
- **F9 — How is a fixed line typed that holds no value and no word?** Options: (a) it shares a unit
  with a neighbouring line of its run, and a run of such lines alone is its caller's value; (b) a
  code span around one of its values, so `  - {p}` renders as `` - `{p}` ``; (c) a code span around
  its punctuation. Option (b) changes how each value renders, and (c) breaks the list or fence the
  punctuation marks, so neither keeps the prompt's bytes as R7 asks. Option (a) keeps a wordless
  literal in the script, which R12 counts as no prompt text. RESOLVED (agent, 2026-12-18,
  delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief, whose step 2 probe found the
  class.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F10 — How do a run's lines group into units?** Options: (a) each unit filled with whole lines in
  order up to R4's cap; (b) one line a unit; (c) the grouping left to the builder. Option (b) leaves a
  short line that stands several times in one section, such as `  (none)`, more alike copies than
  words to span, and §4 "Evidence" counts its reds. Option (c) leaves the units, and so their types,
  underived. RESOLVED (agent, 2026-12-18, delegated): (a), by the same rule and brief as F9.
  options: (a) · pick: (a) · admitted-by: principle.p18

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
- rev-4 · 2026-12-18 · S1 · §3 · §4 · R4 · R12 · §5 · AC4 · §8 F3, F9, F10 · R4 types each unit in
  row order, and a unit whose chosen type an arm of `#check_statement` or `#check_one_fact` reds
  takes F3's code span on the first word that clears every arm. R4 fills units to a 598-byte cap,
  keeping room for the span, and R12 rules a wordless line. §4 "Evidence" names both arms of
  `#check_one_fact`, counts four lens-notes texts and eight combinations on the RUN INTEGRITY line,
  and pins the grading probe's counts over the six scripts. The status stays as the main loop sets
  it. A spec-audit correction on the hand-back of workflow run `wf_a99ac218-622`, by the brief
  2026-12-18-prompt-TOOL-dWellOiledMachine-968-grader-fallback-brief.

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
they stand, and the clause cut adds none. Rev-4's typing reads `#check_statement`,
`#check_one_fact` and `#derive_unit_pin` as they stand, and adds none.
`tools/workflows/render_lenses.py` is the precedent for
rendered prose in a harness template, and its lens briefs stay its own (§3).

Recall terms used: `python tools/memory-recall/query.py "how does a workflow harness agent prompt
move into a rendered prompts region" --terms "harness prompt PROMPTS region renderHarnessPrompt slot
section units workflows template agent tier2-review migration"`
