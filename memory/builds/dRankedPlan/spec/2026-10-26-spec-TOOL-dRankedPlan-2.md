# TOOL-dRankedPlan-2 — the planner and triager role, the Plan workflow, and the plan's order as `plan.authority` says

**Status:** DEFERRED · rev-6 · 2026-10-28 · node a · Tier-2 · base 0689e7fa · streams tooling · order 5 · advances TOOL-dRankedPlan-17

**Carries:** cl-dClosedLoop-0370@23b0ac8f whole
**Carries:** node:policy-key.plan.authority
**Carries:** node:item.plan.input
**Carries:** node:item.plan.dedupe
**Carries:** node:item.plan.research
**Carries:** node:item.plan.place
**Carries:** node:item.plan.lease

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dRankedPlan-1-fix-return.md](../build/2026-10-26-build-TOOL-dRankedPlan-1-fix-return.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-13 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-26-build-TOOL-dRankedPlan-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dRankedPlan-1-reuse-scout-b.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-15 |
| [2026-10-26-build-TOOL-dRankedPlan-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dRankedPlan-1-spec-stage-returns.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md) | log | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-20 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-34 TOOL-dRankedPlan-35 TOOL-dRankedPlan-36 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-39 TOOL-dRankedPlan-40 TOOL-dRankedPlan-41 TOOL-dRankedPlan-42 TOOL-dRankedPlan-43 TOOL-dRankedPlan-44 TOOL-dRankedPlan-45 TOOL-dRankedPlan-46 TOOL-dRankedPlan-47 TOOL-dRankedPlan-48 TOOL-dRankedPlan-49 TOOL-dRankedPlan-50 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-53 TOOL-dRankedPlan-54 TOOL-dRankedPlan-55 TOOL-dRankedPlan-56 TOOL-dRankedPlan-57 TOOL-dRankedPlan-58 TOOL-dRankedPlan-59 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-63 TOOL-dRankedPlan-64 TOOL-dRankedPlan-65 TOOL-dRankedPlan-66 TOOL-dRankedPlan-67 TOOL-dRankedPlan-68 TOOL-dRankedPlan-69 TOOL-dRankedPlan-70 TOOL-dRankedPlan-71 TOOL-dRankedPlan-72 TOOL-dRankedPlan-73 TOOL-dRankedPlan-74 TOOL-dRankedPlan-75 TOOL-dRankedPlan-76 TOOL-dRankedPlan-77 TOOL-dRankedPlan-78 TOOL-dRankedPlan-79 TOOL-dRankedPlan-80 TOOL-dRankedPlan-81 TOOL-dRankedPlan-82 TOOL-dRankedPlan-83 |
| [2026-10-28-build-TOOL-dRankedPlan-2-deviation-21.md](../build/2026-10-28-build-TOOL-dRankedPlan-2-deviation-21.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dRankedPlan-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dRankedPlan-1-fix-brief.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-13 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-26-prompt-TOOL-dRankedPlan-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dRankedPlan-1-spec-brief.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-42 TOOL-dRankedPlan-45 TOOL-dRankedPlan-48 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-57 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-64 TOOL-dRankedPlan-67 TOOL-dRankedPlan-74 TOOL-dRankedPlan-77 TOOL-dRankedPlan-81 |
| [2026-10-28-prompt-TOOL-dRankedPlan-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dRankedPlan-1-parents-reground.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-9 TOOL-dRankedPlan-13 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-24 TOOL-dRankedPlan-29 TOOL-dRankedPlan-31 TOOL-dRankedPlan-37 TOOL-dRankedPlan-45 |
| [2026-11-05-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-3 TOOL-dRankedPlan-6 TOOL-dRankedPlan-10 TOOL-dRankedPlan-16 TOOL-dRankedPlan-33 |
| [2026-12-04-prompt-TOOL-dRankedPlan-2-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dRankedPlan-2-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dRankedPlan-2-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dRankedPlan-2-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dRankedPlan-2-askfold-brief.md](../prompts/2026-12-04-prompt-TOOL-dRankedPlan-2-askfold-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md) | spec-audit | TOOL-dRankedPlan-16 TOOL-dRankedPlan-1 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-14 TOOL-dRankedPlan-13 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-15 TOOL-dRankedPlan-6 TOOL-dRankedPlan-8 TOOL-dRankedPlan-7 |

<!-- /gen:spec-records -->

## 1. Goal

Plan has items and a planner slot on paper and nothing that runs them or bounds the planner: no
workflow row places the planner in the loop, the Plan command items are stand-ins, and nothing
decides who may reorder the plan (`gap-plan-01`, `gap-plan-02`). The owner's R2.4 answer makes the
order's authority a per-repo policy, `plan.authority`: `planner-drafts-owner-ratifies` (the default),
`planner-within-themes` and `owner-orders`, "flexible and configurable"
(`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-design-rounds.md:110-121`;
v2:1283). This unit gives the planner, which is also the triager, its job and its limits, places the
Plan workflow in the loop definition, arms the Plan command items this build owns, and refuses an
agent's commit that changes the plan's order beyond what `plan.authority` grants, each value seen on
its planted case.

## 2. Scope (IN)

- **S1** — The planner's job and its limits. `tools/roles/agents/gov-planner.agent.md`, which
  TOOL-dBoundRoles-1 S2 landed with its `never` and `return` fields, gains one body paragraph. Its
  ceiling is the role's own `budget` front-matter key, 6379 at `7c685cecc` (PINNED, 2026-12-03),
  which R5 reads through `tools/roles/roles_lib.py#read_role_budget` and grades over the whole
  rendered static block, the body and the `never` entries together; whether the grown block fits it
  is §8 F11. The paragraph states the job: the triager's, judging what no declared rule
  decides at `plan.triage-judge` in the same slot (flow-steps.md:183-184), and the order's drafter,
  who proposes to the owner each reorder its `plan.authority` value does not grant. Its `never` field
  gains three `<limit> — <enforcer>` entries (TOOL-dBoundRoles-2 S2), one per value of
  `plan.authority`, each the commit §4 "### The authority" refuses under that value, its enforcer
  `gen_build_index.py --ratified-order`, S4's block, in the script form TOOL-dBoundRoles-2 §4 "The
  never list" grades. The body holds no limit: each new body keeps every limit in `never`
  (TOOL-dBoundRoles-1 §4 "The roster"), and R5 reds a body line carrying a prohibition word
  (TOOL-dBoundRoles-2 S3). The render `.claude/agents/gov-planner.md` is its copy, by
  `render_agents.py --write`, the entries under its `## Never` (TOOL-dBoundRoles-2 S6). Observed by
  AC1.
- **S2** — The Plan workflow in the loop: the row `[[workflow]] name = "plan" order = 0 step =
  "step.plan"` in `tools/loop/loop.toml`. TOOL-dBoundRoles-1 S4 landed it beside its `plan` entry
  (its §8 F9), so this unit reads the row and writes none: the write "only where the definition at
  the build run's base lacks it" is a no-op at `7c685cecc`. `read_workflow_order`
  (TOOL-dDeclaredLoop-1 S3) and the roles check's join of every roles workflow to a loop row, R6,
  both hold for it. Observed by AC2.
- **S3** — The order check, shared interface I11: `check_ratified_order(head, staged, authority,
  ratified)` in `tools/memory-tree/gen_build_index.py`, run as `gen_build_index.py --ratified-order
  --staged`, compares `derive_plan_order` (TOOL-dRankedPlan-1 S2), the order `PLAN.md` renders, over
  the build READMEs at HEAD with the same order over the staged READMEs, each parsed by
  `parse_front_matter`, under the value of `plan.authority` read once by the memory-tree kit's one
  policy read, `tools/memory-tree/tree_lib.py#read_policy_value`, called as
  `read_policy_value("plan.authority", root)`, a `policy.py get` subprocess (I14) the generator
  already imports. Its `LookupError`, with no policy kit found, and its `ValueError`, where the
  reader refuses, are the refused read. A row is ratified when
  TOOL-dRankedPlan-9's `read_plan_ratification` answers a witness for its build. The rule per value is
  §4 "### The authority"; a refusal names both builds, the value and the remedy. Exit 0 admitted, 1
  refused, 2 when git cannot say what is staged or the policy read refuses. Observed by AC3, AC4, AC5.
- **S4** — The commit point: `.githooks/pre-commit` gains a block beside the policy guard's, run when
  a staged `memory/builds/*/README.md` is among the changes: the owner's terminal proof, `[ -t 2 ]`,
  admits with one line, as the policy guard block admits; otherwise it runs S3 and refuses on exit 1
  or 2. A commit staging no build README spawns no Python. Observed by AC6.
- **S5** — The Plan command items armed: `read_plan_item_witness(repo, slug, item)` in
  `tools/loop/plan_items.py`, run as `python tools/loop/plan_items.py witness <item> --build <slug>`,
  answers `item.plan.input`, `item.plan.research`, `item.plan.place` and `item.plan.lease` by §4
  "### The witnesses". This unit deletes no `[[stand-in]]` row of `tools/loop/loop.toml`: none names
  any of the four. A stand-in row stands only for an item a transition row names
  (TOOL-dDeclaredLoop-13 §4 "The stand-ins"), and `tools/loop/loop_table.py#check_transition_tables`
  reds a row naming any other item. The one stand-in naming one of the four is the `step.plan` row of
  `tools/loop/placement.py#STAND_INS`, dPlacedRequest's, which names `item.plan.input` and owner
  dRankedPlan; whether this pass deletes it is §8 F10. The engine reaches the reader through the
  witness-reader contract TOOL-dIndexedDesign-1 S7 builds, its `WITNESS_READERS` table, which
  `tools/loop/position.py#derive_position_into` reads through `read_item_witness` (§8 F9): the pass
  adds one entry per tag of the four, each a thin adapter over `read_plan_item_witness(repo, slug,
  <tag>)` answering the contract's `(held, inputs)`, `held` true on `witnessed` and `inputs` the
  commit its evidence names, empty where it names none. This unit edits no `position.py` line.
  **Readers:** by name: `read_stand_ins` in `tools/loop/loop_table.py`, read by
  `check_transition_tables`, by the `move` verb and by `write_transition` in
  `tools/loop/loop_transition.py`, none of which holds a row for the four · by value: `tools/loop/placement.py#STAND_INS`, read where a passed placement
  enters Plan, and the `witnesses` cell of `tools/loop/position.py#derive_position`, which reads
  each of the four through its `WITNESS_READERS` entry.
  Observed by AC7, AC9, AC11.
- **S6** — The dedupe check for `item.plan.dedupe`: `check_plan_dupes(repo, slug)` in
  `tools/loop/plan_items.py`, run as `python tools/loop/plan_items.py dedupe --build <slug>`, compares
  the content key the build's claim carries (TOOL-dPlacedRequest-21 S2) with every other claim's and
  with `derive_request_content_key` (TOOL-dPlacedRequest-19 S1) of every open ask's text, printing
  `dupes — none` or one `dupes — duplicate <build|ask> <id> · <key>` line per match. Overlap, which
  needs dIndexedDesign's design index, prints `overlap — unmeasured` (flow-steps.md:194-195). The
  dupes record and the item's stand-in row are TOOL-dRankedPlan-3's, which owns `record-kind.dupes`.
  Observed by AC8.
- **S7** — `help/plan.md` (TOOL-dRankedPlan-16 S9) gains a section, "The planner and the plan's
  order": the planner and triager, the Plan workflow, `plan.authority`'s three values with
  what each refuses, and the owner's terminal commit. Observed by AC10.
- **S8** — The plants of §6: `gen_build_index.py --ratified-order --plant <case>` and `python
  tools/loop/plan_items.py --fixture --plant <case>`, each building a scratch repository under a
  short `%TEMP%` path. Observed by AC3 to AC9.

## 3. Non-goals (OUT)

- The planner's file, its slot, the `plan` entry in `tools/roles/workflows.toml` and that entry's
  `[[workflow]]` row in `tools/loop/loop.toml`: TOOL-dBoundRoles-1 S2 and S4's, landed. This unit writes the body's paragraph and the `never` entries only.
- The Plan item rows themselves: TOOL-dDeclaredLoop-12 S2 declares all eleven, nine with owner
  dRankedPlan and two, `item.plan.recommend` and `item.plan.reason`, with owner dDeclaredLoop.
  This unit arms five and adds no row.
- `plan.record`, `plan.triage-rule`, `plan.triage-judge` and `plan.exit`: TOOL-dRankedPlan-16, -3 and
  -10's nodes. The planner's body names the triager's job; the item is TOOL-dRankedPlan-3's.
- The dupes record kind, its writer and `item.plan.dedupe`'s stand-in row: TOOL-dRankedPlan-3's.
- Overlap detection against the design index: dIndexedDesign's (`cl-dClosedLoop-0384`).
- The priority grammar, the plan view and `plan.unplaced`: TOOL-dRankedPlan-1's. S3 reads its order.
- The ratification predicate: TOOL-dRankedPlan-9's. S3 asks it which rows are ratified.
- Holding a reorder at push time or across `--no-verify`: the hook stops forgetting, not evasion, as
  the policy guard's header says (`tools/policy/guard.py:18-23`).

### Edges

- **consumes-from** `TOOL-dRankedPlan-1` — `PLAN.md`, the plan view whose order, `derive_plan_order`, S3 compares and whose rows `item.plan.place`'s witness reads; without it there is no order to hold and no placement to witness
- **consumes-from** `TOOL-dRankedPlan-9` — `read_plan_ratification`, which tells S3 which rows the owner has ratified, so the planner adds between ratifications and never reorders a ratified row
- **hands-off** `TOOL-dRankedPlan-3` — `gov-planner`, the triager's slot whose body names the `plan.triage-judge` job that unit arms
- **hands-off** `TOOL-dRankedPlan-3` — `check_plan_dupes`, the dedupe finding that unit records as the dupes record, arming `item.plan.dedupe` with its witness reader and deleting its stand-in row
- **hands-off** `TOOL-dRankedPlan-15` — `gov-planner`, the slot that records a plan revision with `revise`, ratified as the plan is
- **hands-off** `TOOL-dRankedPlan-6` — `gov-planner`, the author whose plan record and revision Plan Review reviews
- **consumes-from** external — TOOL-dIndexedDesign-1 S7, a parent build under edge E6: the witness-reader contract, `WITNESS_READERS`, `read_item_witness` and `check_witness_readers`, through which `derive_position_into` reads S5's four entries
- **consumes-from** external — dBoundRoles' `gov-planner.agent.md` and `plan` workflow entry (TOOL-dBoundRoles-1 S2, S4), the `never` field and R5 (TOOL-dBoundRoles-2 S2, S3); the landed `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8 S7), which no unit of dTotalRecall hands off; dDeclaredLoop's `loop.toml`, `read_workflow_order` and stand-in rows (TOOL-dDeclaredLoop-1, -12, -13); dPlacedRequest's claim, request record, content key and `--claims` lease rows (TOOL-dPlacedRequest-1, -19, -21)
- **hands-off** `TOOL-dRankedPlan-21` — `check_ratified_order`'s `ratified` input, which that unit re-points to the recorded `plan.exit` crossing (round-1 spec audit, id 3)
- **hands-off** `TOOL-dRankedPlan-29` — the plan-order hook arm and §3's armed-item count, which that unit's S11 and S12 correct (round-1 spec audit, ids 12, 13)

## 4. Design

### Evidence

- `plan.authority` is catalogued with its three values, default `planner-drafts-owner-ratifies`,
  owner dRankedPlan (`tools/policy/catalogue.toml:895-899`); its presets set `planner-within-themes`,
  the default, `owner-orders` and `planner-within-themes` (v2:1600).
- The owner's terminal proof is the policy guard block's: `[ -t 2 ]` in a hook reads whether a person
  sits at a terminal, since git leaves a hook's stderr as the committer's (`.githooks/pre-commit:186-224`).
- The generator parses front matter in one place,
  `tools/memory-tree/gen_build_index.py#parse_front_matter`. Its
  `tools/memory-tree/gen_build_index.py#read_slot_mode` inserts the policy kit into `sys.path` and
  imports `budgets`, the sibling-kit import PLAY-dOrderedCharter-7 §4 "The policy reads" rules out,
  so S3 reads through `tools/memory-tree/tree_lib.py#read_policy_value`, a `policy.py get`
  subprocess, as the generator's `memory.staged-render` and `leases.offline` reads do.
- `--print-bindings` prints one `S<TAB><path><TAB><kind><TAB><ids>` row per bound record
  (`cmd_print_bindings`, `tools/memory-tree/gen_build_index.py:690`, the row at :770), the read
  `item.plan.research` takes from the loop kit, since a kit imports no sibling kit
  (PLAY-dOrderedCharter-7 §4).
- TOOL-dDeclaredLoop-12 S2 declares one `[[item]]` row per flow-steps item, the Plan program's eleven
  among them: nine carry `owner = "dRankedPlan"`, and `item.plan.recommend` and `item.plan.reason`
  carry `owner = "dDeclaredLoop"`. A `[[stand-in]]` row stands only for an item a transition row
  names (TOOL-dDeclaredLoop-13 §4 "The stand-ins"), so `tools/loop/loop.toml` holds four for this
  build: `item.plan.dedupe`, `item.plan.exit`, `item.plan.triage-rule` and `item.plan.triage-judge`.
- `tools/loop/loop.toml` holds twelve `[[workflow]]` rows at `7c685cecc` (PINNED, 2026-12-03), `plan`
  and `design` among them at order 0: TOOL-dBoundRoles-1 S4 landed each beside its entry in
  `tools/roles/workflows.toml` (its §8 F9), and R6 joins the two files both ways. So §8 F2's ask on
  dBoundRoles is discharged by that parent as built, and the main loop files none.
- The roles render requires a `## Stage <n>` heading for every workflow of stage 1 or more
  (`tools/roles/adopt-roles.sh:46`), which an order of 0 does not.

### The authority

An agent's commit is one without the owner's terminal proof. Rows are the builds `PLAN.md` orders;
a row is ratified when its build's plan ratification holds (I6).

| `plan.authority` | An agent's commit may | It is refused when it |
|---|---|---|
| `planner-drafts-owner-ratifies` | add `priority:` to a build carrying none; change any line of an unratified row | changes the relative order of two ratified rows |
| `planner-within-themes` | change `parents:`, reordering rows within one `priority:` value | adds, changes or removes a `priority:` line, or moves a row across another priority's rows |
| `owner-orders` | change `parents:` where no row moves | adds, changes or removes a `priority:` line, or changes the relative order of any two rows |

The planner's `never` entries, one per row of the table, each enforced by S4's block:

```
never: under planner-drafts-owner-ratifies, commits a change to the relative order of two ratified rows — gen_build_index.py --ratified-order; under planner-within-themes, commits a priority line or a move across another priority's rows — gen_build_index.py --ratified-order; under owner-orders, commits a priority line or a change to the relative order of any two rows — gen_build_index.py --ratified-order
```

The owner's terminal commit is admitted under every value, and is how a drafted reorder of ratified
rows becomes binding. The refusal reads `plan order — refused · <a> before <b> at HEAD, after it
staged · <value>: <remedy>`, the remedy `the planner proposes, the owner commits from a terminal`.
The themes of `planner-within-themes` are the owner's `priority:` values: no theme grammar exists in
any record, and the priority band is the unit the owner sets (§8 F8).

### The witnesses

| Item | Witnessed when | Evidence printed |
|---|---|---|
| `item.plan.input` | the build's claim `refs/gov/claims/<slug>` resolves and carries a `content-key` | the key, and the request record `refs/gov/requests/<key>`'s sha where one exists |
| `item.plan.research` | `gen_build_index.py --print-bindings`, run as a subprocess with the memory-tree kit found through the loop kit's inline `resolve_kit_dir` block, prints an `S` row of kind `research` whose path is under the build's folder and whose ids name one of the build's; its exit 2 is `unwitnessed` naming the refusal | its path |
| `item.plan.place` | `PLAN.md` lists the build | `placed · priority <n>`, or `unplaced`, the outcome `plan.unplaced` routes |
| `item.plan.lease` | `unattended.sh --claims` prints a live row for the build held by this node | the row; `unarmed` while it prints `claims: off` (`tools/unattended/unattended.sh:2082`) |

Each answer is one line, `<item> — witnessed · <evidence>` or `<item> — unwitnessed · <why>`, exit 0
on either and 2 on an item this unit does not arm, naming it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_ratified_order` | function, `tools/memory-tree/gen_build_index.py` | `py.function`, asked at the pass |
| `--ratified-order` | flag of `gen_build_index.py`, with `--staged` and `--plant` | none |
| `read_plan_item_witness`, `check_plan_dupes` | functions, `tools/loop/plan_items.py` | `py.function`, asked at the pass |
| `witness`, `dedupe` | verbs of `plan_items.py` | none |
| the `plan` `[[workflow]]` row | loop definition row, landed by TOOL-dBoundRoles-1 S4 and read here, not minted | none |
| `drafts-reorder-ratified`, `drafts-add-row`, `drafts-reorder-drafted`, `themes-priority`, `themes-parents`, `orders-priority`, `orders-parents-still` | `--ratified-order` plants | none |
| `input`, `research`, `place-placed`, `place-unplaced`, `lease-off`, `lease-live`, `dupes-ask`, `dupes-none` | `plan_items.py` plants | none |

### Migration

None. No README declares `priority:` at base (scout A), so the first commit that adds one is an
addition under every value but `planner-within-themes` and `owner-orders`, where it is the owner's.

### Rollout

Live at landing for gov's own hook. An adopter's hook gains the block with the hook it installs; a
repository whose plan view lists no row admits every commit.

### Files touched (estimate)

- `tools/roles/agents/gov-planner.agent.md`: S1's body paragraph and `never` entries
- `.claude/agents/gov-planner.md`: its render, by `render_agents.py --write`
- `tools/loop/loop.toml`: read only, the `plan` workflow row being landed and no stand-in row naming S5's four items
- `tools/loop/placement.py`: the `step.plan` row of `STAND_INS`, only where §8 F10 takes (a)
- `tools/loop/witness_readers.py` (TOOL-dIndexedDesign-1 S7's): S5's four `WITNESS_READERS` entries
- `tools/loop/plan_items.py` (new): S5, S6 and their plants
- `tools/memory-tree/gen_build_index.py`: S3 and its plants
- `.githooks/pre-commit`: S4's block
- `.githooks/pre-commit.test.sh`: the arm §7 declares
- `help/plan.md`: S7's section

### Alternatives rejected

- **The planner's limits as prose only.** A body sentence binds nothing at the commit an agent makes;
  the check is what makes `owner-orders` mean agents only propose.
- **A second reader of the plan order in the loop kit.** The order lives in the generator beside
  `PLAN.md`; a copy in `tools/loop/` would drift from the view the owner reads.
- **A reorder admitted by any plan ratification in the session.** A ratification is per build; a
  reorder spans two, and no record binds a ratification to the rows it fixed beyond the build's own.

## 5. Production-readiness checklist

- security — S4 narrows agent writes and widens none; the policy value is read from the guarded
  policy file at the landed revision, so an agent cannot loosen it in the same commit. The block stops
  forgetting, not evasion: `--no-verify`, another clone and a rebase pass it, as they pass the policy
  guard.
- perf / scale — the check runs only when a build README is staged: two order computations and one
  predicate call per ratified row.
- error / empty / loading states — a refused policy read or an unreadable index exits 2 and the
  commit is refused, never admitted silently; a plan view with no rows admits.
- observability — every refusal names both builds and the value; every witness answer names its
  evidence or its reason.
- risks — under `planner-within-themes` and `owner-orders` an agent cannot place a new build, so the
  planner's draft waits for the owner; that is the values' stated intent.
- testing — the plants of §6, and the hook arm; the terminal-proof admission is not fixture-observable,
  as the policy guard's is not, and is the same `[ -t 2 ]` line.
- migration — none.
- user docs — `help/plan.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `grep -oE "planner-drafts-owner-ratifies|planner-within-themes|owner-orders"` runs over
  the `## Never` section of the rendered `gov-planner.md` and the output is sorted unique, it prints
  the three values; `grep -c "plan.triage-judge"` over the body prints at least 1; and `python
  tools/roles/check_roles.py` exits 0, naming no R5 or R13 line for `gov-planner`, with the static
  block within its `budget`.
  Red when: a limit sits in the body, where R5 reds it, the `never` field omits a value or names an
  enforcer R13 refuses, the body omits the triager's job, or the static block grows past the role's
  `budget` key.
- **AC2** — When `python loop_lib.py --check` and `python tools/roles/check_roles.py` run at the pass
  tip, both exit 0 and `read_workflow_order` lists `plan` with order 0 and step `step.plan`.
  Red when: the roles kit lists a `plan` workflow the loop definition holds no row for.
  fixture: the row is landed, so this holds at `7c685cecc` before the pass and the pass must keep it.
- **AC3** — When `python3 tools/memory-tree/gen_build_index.py --ratified-order --plant <case>` runs
  under `planner-drafts-owner-ratifies` with the stub predicate ratifying `dA` and `dB`: the plant
  `drafts-reorder-ratified`, an agent commit putting `dB` before `dA`, exits 1 naming both builds and
  `planner-drafts-owner-ratifies`; `drafts-add-row` and `drafts-reorder-drafted` exit 0.
  Red when: the planner reorders ratified rows between ratifications, or cannot add a row.
- **AC4** — When the plants run under `planner-within-themes`: `themes-priority`, an agent commit
  changing one `priority:` value, exits 1 naming `planner-within-themes`; `themes-parents`, a
  `parents:` change reordering two rows of one priority, exits 0.
  Red when: the planner changes a priority the owner set, or cannot order within one.
- **AC5** — When the plants run under `owner-orders`: `orders-priority`, an agent commit adding a
  `priority:` line, exits 1 naming `owner-orders`; `orders-parents-still`, a `parents:` change that
  moves no row, exits 0.
  Red when: an agent writes the plan's order under `owner-orders`.
- **AC6** — In a scratch clone of the pass tip with `git config core.hooksPath .githooks`, whose
  `.governance/policy.toml` gains a `[plan]` table setting `authority = "owner-orders"`, committed with
  `--no-verify` as the fixture's setup: when `git commit -m probe > out.txt 2>&1` runs with one build
  README staged that adds a `priority: 1` line, stderr a file and so not a terminal, it exits non-zero,
  `grep "plan order — refused" out.txt` prints the S3 line naming that build and `owner-orders`, and
  the README is not committed; when the same commit runs with only a non-README file staged,
  `grep -c "plan order" out.txt` prints 0.
  Red when: an agent's reordering commit lands, or an unrelated commit pays for the check.
- **AC7** — When `python plan_items.py --fixture --plant <case>` runs: `input` prints
  `item.plan.input — witnessed` with the claim's key and the request record's sha; `research` prints
  its record's path; `place-placed` prints `placed · priority 1` and `place-unplaced` prints
  `unplaced`; `lease-live` prints the held row and `lease-off` prints `unarmed`; each with its source
  removed prints `unwitnessed` and its reason.
  Red when: an item reads witnessed with no claim, record, plan-view row or lease behind it.
- **AC8** — When the plant `dupes-ask` holds an open ask whose text keys equal to the build's claim,
  `python plan_items.py dedupe --build tFix` prints `dupes — duplicate ask <id>` and `overlap —
  unmeasured`; the plant `dupes-none` prints `dupes — none`.
  Red when: an equal key is missed, or a distinct one is reported.
- **AC9** — When `grep -cE 'item = "item\.plan\.(input|research|place|lease)"'` runs over the pass
  tip's `loop.toml`, it prints 0; and, where §8 F10 takes (a), `grep -c '"item": "item.plan.input"'`
  over `tools/loop/placement.py` prints 0 too.
  Red when: a stand-in row survives beside its armed reader.
  figure: the `loop.toml` count is 0 at `7c685cecc` before the pass, PINNED 2026-12-03, so that half
  cannot go red and the `placement.py` half is the observation.
- **AC10** — When `grep -n "plan.authority" plan.md` runs over the help page, it finds S7's section
  naming the three values and the owner's terminal commit.
  Red when: the page does not describe the planner's authority.
- **AC11** — When `python -c "import sys; sys.path.insert(0, 'tools/loop'); import witness_readers as w;
  print(sorted(t for t in w.WITNESS_READERS if t.startswith('item.plan.')))"` runs at the pass tip,
  the list it prints holds `item.plan.input`, `item.plan.lease`, `item.plan.place` and
  `item.plan.research`.
  Red when: an armed item has no entry, so the position engine reads it `unread`.

## 7. Gates

`check-wiring self-test` · `lexicon naming predicates` · `policy fixtures` · `tier2-review self-test` · `build-index selftest` · `branch-guard self-test` · `roles catalogue` · `roles render wiring` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/gen_build_index.py · covers AC3 AC4 AC5 · the seven `--ratified-order` plants in `--selftest`, the failing case `drafts-reorder-ratified` admitted · none

New arm: .githooks/pre-commit.test.sh · covers AC6 · the plan-order block, the failing case an agent's reordering commit admitted · none

New arm: tools/loop/plan_items.py · covers AC7 AC8 · the `--fixture` plants, the failing case `input` witnessed with no claim · none

## 8. Open questions

- **F1 — Where is "the planner adds but never reorders between ratifications" enforced?** Options:
  (a) an arm on dDeclaredLoop's guard over `guarded-paths.txt`, which lists exact owner-only paths and
  is itself an owner-guarded file, so every build README would become owner-only; (b) a staged check
  beside the plan order in the generator, run by a hook block shaped as the policy guard's; (c) the
  generator's `--check` against the order at the last ratification, which cannot tell the owner's
  commit from an agent's, so `owner-orders` has no observable case. (a) widens a guarded surface
  past the key, (c) fails AC5. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the most
  feature-rich survivor, reusing the policy guard block's terminal proof. widens: none · relaxes: none
- **F2 — Who writes the `plan` workflow's loop row, which no parent owes?** Options: (a) this unit
  writes it where absent, and an ask asks dBoundRoles to write it with its S4; (b) the ask alone; (c)
  this unit alone. (b) leaves this build's Plan workflow unplaced if the ask is not taken; (c) leaves
  dBoundRoles' landing red on the join. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. The
  landed code serves it, so no ask is filed and nothing waits: TOOL-dBoundRoles-1 S4 landed both
  rows in `tools/loop/loop.toml`, the `[[workflow]]` row `plan` with step `step.plan` and the row
  `design` with step `step.design`, each at order 0, and `tools/roles/check_roles.py#check_roles`
  joins every roles workflow to a loop row both ways under R6. This unit's write "where absent" is
  the no-op S2 states. widens: none · relaxes: none
- **F3 — Are the planner and the triager one slot or two?** RESOLVED (agent, 2026-10-26, delegated):
  one, `gov-planner`, rung 1: flow-steps.md:183-184 names the actor of `plan.triage-judge` and
  `plan.record` `planner`. widens: none · relaxes: none
- **F4 — What `order` does the `plan` workflow take?** Options: (a) 0, with step `step.plan`; (b) an
  integer between `orient` and `reuse`, which renumbers every later stage and owes a new `## Stage`
  heading in the roles Skill. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, tie-broken by
  fewer open questions: the step field places it, as `research` is placed by its items. widens: none ·
  relaxes: none
- **F5 — Which rows are "ratified" between ratifications?** Options: (a) the rows whose build's plan
  ratification holds, read through TOOL-dRankedPlan-9's predicate; (b) every row at HEAD, so only the
  owner's terminal commit reorders. (b) refuses the planner's own drafted order before the owner has
  seen it, against "drafted by the planner and binding once the owner ratifies it". RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3. widens: none · relaxes: none
- **F6 — Are the Plan item rows registered by this unit, as I10 proposes?** RESOLVED (agent,
  2026-10-26, delegated): no, rung 1: TOOL-dDeclaredLoop-12 S2 declares all eleven Plan rows and
  TOOL-dDeclaredLoop-13 §4 has an owning build arm each by its witness reader and its stand-in row, so
  `loop_items.py new` would mint a second row. widens: none · relaxes: none
- **F7 — Who arms `item.plan.dedupe`, whose witness is the dupes record TOOL-dRankedPlan-3 owns at a
  later order?** Options: (a) the check here, the record, its witness reader and the stand-in row
  there; (b) all of it there, leaving this owned node unbuilt here; (c) all of it here, writing a
  record kind before its owner registers it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  build order kept. widens: none · relaxes: none
- **F8 — What are the "themes" of `planner-within-themes`?** Options: (a) the owner's `priority:`
  values; (b) a new theme key in front matter. (b) adds a key no clause names. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3: R2.4 offers "the owner sets themes and priorities", and the
  priority band is the one the plan view orders by. widens: none · relaxes: none
- **F9 — How does `read_plan_item_witness` reach the position engine?** F6 and S5 assumed that an
  owning build arms an item by landing its witness reader, which `derive_position` then reads. As
  built it has no such seam: the inner `read_witness` of `tools/loop/position.py#derive_position_into`
  reads the unit table's four forward items, a step's exit item on a recorded move, and an item a
  recorded move names, and answers `None` for every other item (TOOL-dDeclaredLoop-7 §8 F5, pick
  (a)), so nothing calls a `plan_items.py` reader. Options: (a) this unit edits that `read_witness`
  to ask `read_plan_item_witness` for the four tags, an edit to dDeclaredLoop's landed engine that
  joins Files touched; (b) each witness is recorded as a move naming its item, which `read_witness`
  already reads as held, and which owes a transition row per item that no parent declares; (c) the
  readers stay the `plan_items.py witness` verb, read by Plan's exit alone, and `derive_position`
  keeps reading the four `unread`. RESOLVED (owner, 2026-12-04, decision PLAY-dClosedLoop-1005, edge
  E6, the deviation 2026-12-04-build-TOOL-dRankedPlan-3-deviation-833): none of the three. dRankedPlan
  gains dIndexedDesign as a parent, and the engine's per-item seam is TOOL-dIndexedDesign-1 S7's
  witness-reader contract, which `derive_position_into` reads through `read_item_witness`; S5 adds
  the four entries to its `WITNESS_READERS` and edits no engine line, so (a)'s edit, a second route,
  is dropped. widens: none · relaxes: none
- **F10 — Does this pass delete the `step.plan` row of `tools/loop/placement.py#STAND_INS`?** S5
  deleted four `[[stand-in]]` rows of `tools/loop/loop.toml` that do not exist. The one stand-in
  naming an item S5 arms is that row, dPlacedRequest's, which names `item.plan.input` and owner
  dRankedPlan, and whose declaration says the owning build deletes it when the item lands. Options:
  (a) this pass deletes it with S5's reader and re-points the row's own readers in `placement.py`,
  so a passed `new` placement is no longer held at Plan's door; (b) it stays until Plan's exit is
  armed, TOOL-dRankedPlan-10's, since the route is whole only then. Recommendation: (a), the
  declaration's own rule, the row naming `item.plan.input` and no later item. Open for the owner.
- **FACT-QUESTION · F11 — Does the planner's grown static block fit its `budget` of 6379?** The
  probe: `python tools/roles/check_roles.py` at the pass tip, which names an R5 line for
  `gov-planner` where the block exceeds the key. The build run settles it before the unit is
  dispatched. Where it does not fit: (a) the pass raises `budget` in the role file to the measured
  size, the raise named in the pass's record; (b) the paragraph and the three entries are trimmed
  to fit. Recommendation: (b) first and (a) only for the bytes no trim recovers, since a ceiling
  raised to fit what it grades stops grading. Open for the owner.

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 2, R2.4, v2:1283 and :1600, flow-steps
  .md:164-206, the walkthrough's P1 to P4, TOOL-dBoundRoles-1, TOOL-dDeclaredLoop-1, -12 and -13,
  TOOL-dPlacedRequest-1, -19 and -21 at base, and scout B's row -2.
- rev-2 · 2026-10-27 · §3 · gains the hands-off edge to `TOOL-dRankedPlan-21`, the hands-off edge to `TOOL-dRankedPlan-29`, each the reciprocal of that promoted unit's own edge (round-1 spec audit, `reviews/2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md`); no other section moves.
- rev-3 · 2026-10-28 · S1 · S3 · AC1 · §3 · §4 · §10 · re-grounded on the parents at `d1721ef20` by the
  cross-check record `build/2026-10-28-build-TOOL-dRankedPlan-1-parents-crosscheck.md`, rows 6, 7 and
  8: the planner's limits move from the body to its `never` entries, enforced by S4's block, and AC1
  reads them there; `plan.authority` is read through TOOL-dTotalRecall-8 S10's `read_policy_value`;
  `item.plan.research` reads `gen_build_index.py --print-bindings` by subprocess, not `read_bindings`.
- rev-4 · 2026-12-03 · S1 S2 S3 S5 · AC1 AC2 AC9 · §3 · §4 · §8 · §10 · the `plan` workflow row and F2's ask are landed by TOOL-dBoundRoles-1 S4, so S2 reads and writes none; S5 deletes no `loop.toml` stand-in row and names the landed readers, with the engine seam and the `placement.py` row opened as F9 and F10; the owners of the eleven item rows are nine and two; `plan.authority` is read through `tools/memory-tree/tree_lib.py#read_policy_value` and the edge on TOOL-dTotalRecall-8 goes; the planner's ceiling is its `budget` key, F11; `WORKFLOW_NAMES` and `BODY_CEILINGS` go, by the brief 2026-12-03-prompt-TOOL-dRankedPlan-1-reground-brief and the record 2026-12-03-build-TOOL-dRankedPlan-1-asbuilt-crosscheck, rows 4, 5, 6, 7, 8, 9, 10, 11.
- rev-5 · 2026-12-04 · §8 · F2's resolution is re-cited to the landed `[[workflow]]` rows `plan` and `design` of `tools/loop/loop.toml`, joined by `tools/roles/check_roles.py#check_roles` under R6, and its ask on dBoundRoles is dropped, by the brief 2026-12-04-prompt-TOOL-dRankedPlan-2-askfold-brief and the record 2026-12-04-build-TOOL-dRankedPlan-1-askfold, rows 1.
- rev-6 · 2026-12-04 · S5 · AC11 · §3 · §4 · §8 F9 · S5's four readers reach the position engine through TOOL-dIndexedDesign-1 S7's witness-reader contract, one `WITNESS_READERS` entry each, observed by AC11, with a consumes-from external edge on that unit; F9 resolves to the contract and its option (a), this unit's own edit of `read_witness`, goes with `tools/loop/position.py` from Files touched, by the record 2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges and the deviation `2026-12-04-build-TOOL-dRankedPlan-3-deviation-833`, rows none.

## 10. Reuse audit

The seams: the policy guard block's terminal proof (`.githooks/pre-commit:186-224`), which S4 copies
in shape and does not widen; the generator's front-matter parser,
`tools/memory-tree/gen_build_index.py#parse_front_matter`, beside which S3 sits so the order is
computed once, and `tools/memory-tree/tree_lib.py#read_policy_value` for its policy read,
`tools/memory-tree/gen_build_index.py#read_slot_mode` being an in-process import and no precedent;
TOOL-dBoundRoles-1's planner file, entry and loop row; TOOL-dDeclaredLoop-12's rows and -13's stand-in
list, read through `tools/loop/loop_table.py#read_stand_ins`; dPlacedRequest's claim, request record and content key; `gen_build_index.py --print-bindings`; and `unattended.sh
--claims`. `python tools/codebase-map/reuse_lookup.py "refuse an agent commit that reorders the
ratified build priority order unless the owner commits from a terminal"` ranked name stems (`build`,
`build_commit`, `CensusRefused`, `owners_of`); none judges an order, so no existing seam fits the
order rule itself and S3 is new beside the order TOOL-dRankedPlan-1 adds. The recall query returned
the packet's clause and the scout rows, which agree with source. Where records and source disagree:
the brief's I10 has `loop_items.py new` register the Plan rows, which TOOL-dDeclaredLoop-12 S2 already
declares (F6).

Recall terms used: `python tools/memory-recall/query.py "who may reorder the plan between ratifications and how is the planner's authority enforced" --terms "plan.authority planner-drafts-owner-ratifies planner-within-themes owner-orders priority parents ratify reorder gov-planner workflow"`
