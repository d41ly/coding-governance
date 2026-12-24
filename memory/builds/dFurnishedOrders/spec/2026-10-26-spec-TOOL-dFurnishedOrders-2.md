# TOOL-dFurnishedOrders-2 — prompt-writer calls batched by `prompts.batch`: one call frames a step's tasks of one role, split per task at render

**Status:** CLOSED · rev-6 · 2026-12-23 · node d · Tier-2 · base 2193e25d · streams tooling · order 19 · advances TOOL-dFurnishedOrders-21

**Carries:** cl-dClosedLoop-0193@a564937b whole

**Carries:** node:policy-key.prompts.batch

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-c.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 |
| [2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-2-deviation-21.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-2-deviation-21.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-837.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-837.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-838.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-838.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-839.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-839.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-840.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-840.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-841.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-841.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-2-widen-35.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-2-widen-35.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-2-deviation-889.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-2-deviation-889.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-58 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-2-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-2-1-spec-writer.md) | journal | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-2-landed-cycle.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-2-landed-cycle.md) | research | — |
| [2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-16 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dBoundRoles-4 puts a prompt writer before every direct role dispatch: one prompt-writer call per
destination task. The owner's FR-10 answered how many calls a step costs when it sends several workers
of one role at once, "five spec writers, say": "One per batch (Recommended)"
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-roles.md:261-263`), kept as
`prompts.batch`, `per-batch` or `per-task`, default `per-batch` (v2:1237). This unit lets one
prompt-writer call frame every task of one role at one step, gives its return a per-task key, and
splits that return per task when each destination's work order is rendered.

## 2. Scope (IN)

- **S1** — The batch render. `handoff.py render --role gov-prompt-writer --for <dest> --item <tag>`
  takes `--unit` repeated (`tools/roles/handoff.py#main`'s render parser today takes one). With two or more units under
  `prompts.batch = per-batch` it renders one work order whose `## Task` holds one
  `### input:work-order:<unit id>` block per unit, in the order given, each holding what
  TOOL-dBoundRoles-4 S1 hands for that unit; its marker carries `unit=-` and its opening names the
  batch's units. A unit's `input:spec` is the one file under the build's `spec/` folder whose first line
  defines that unit's id, the rule `tools/roles/handoff.py#resolve_build_ledger` reads ids by, found by
  `resolve_unit_spec`: no such file leaves the key unsupplied, which the destination's own render refuses
  where the role requires it, and two refuse, naming both. `--input spec=` beside several units refuses,
  naming the flag and that rule, since one path is one unit's spec (§8 F7). Every other value,
  `--upstream`, `--card` and `--allowance` among them, reaches each block alike, as
  `tools/roles/handoff.py#render_for_work_order` takes one of each. Under `per-task` a
  second `--unit` refuses, naming `prompts.batch`, its value and the route, one `--for` render per unit. One `--unit` renders TOOL-dBoundRoles-4's single
  `### input:work-order` block under either value. A second `--unit` on any other render refuses.
  Observed by AC1 and AC2.
- **S2** — The batch's bound: one step's fan of one role. Every unit of a batch is the `<dest>` role's
  task at the one `--item`, and the render refuses a batch whose `<dest>` does not act at that item:
  `derive_role_matrix` (TOOL-dFurnishedOrders-9), read through
  `tools/roles/roles_lib.py#read_item_matrix`, must list the item's tag under a step of
  `roles[<dest>]`; the refusal names the item and the role. Where that reader answers None, no loop kit
  resolving, the batch refuses, naming the loop kit and the route, one `--for` render per unit (§8 F5);
  its RolesError, for a verb that does not answer, refuses the render as it stands. A batch of more units
  than `read_agent_limit(root)` (TOOL-dBoundRoles-22 S5) refuses, naming `runtime.agents-in-flight` and
  both counts; a None there refuses too, naming the key and the same route, and never reads as no limit
  (§8 F6). S5's read comes first, so with no policy kit the second `--unit` has already refused. A
  batch with no `--item` refuses, naming the flag. Observed by AC3.
- **S3** — The per-task key. `gov-prompt-writer`'s `return` (TOOL-dBoundRoles-4 S2) becomes
  `outcome:framed, job:text?, population:text?, added:text?, nostop:text?, tasks:list?`, the template
  `tools/roles/agents/gov-prompt-writer.agent.md` carries today plus `tasks`. A prompt writer that
  cannot frame a batch refuses through the shared `[return.refusal]` arm of
  `tools/roles/role-schema.toml` (`rule`, `remedy`, `actor`), as every role does: `check_roles.py`'s R2
  refuses a role whose own `outcome` set holds `refused`. Handed a batch, the prompt writer returns `tasks`, one object per unit,
  `{"unit", "job", "nostop"[, "population"][, "added"]}`, and leaves the top-level `job` and `nostop`
  out, since `tools/roles/roles_lib.py#check_return_value` refuses an empty `text`. A template with a
  `list` field is read from JSON alone (`tools/roles/roles_lib.py#extract_return_object`), so from this
  unit every prompt writer's return is JSON, one unit's too. Its role body gains one sentence for the
  batch's return and one for JSON, and its last paragraph, which lists the shapes a return takes, names
  `framed` with `tasks` beside `framed` with `job` and `nostop`. Observed by AC4.
- **S4** — The split. `handoff.py render --role <dest> --unit <id> --framed-by <agent-id>`
  (TOOL-dBoundRoles-4 S3) reads the prompt writer's work order through its transcript as that unit
  does; it is a batch where `read_batch_units(text)` finds `### input:work-order:<unit id>` heads outside
  every fence, so a head quoted in handed content is none. Of a batch's return,
  `tools/roles/handoff.py#read_framing` requires `tasks` in place of the top-level `job` and `nostop`, and
  places no top-level framing field; of any other return it requires what it does today. It grades every
  entry, not the destination's alone, before any destination is rendered:
  - `check_batch_tasks(tasks, units)` refuses a return whose `tasks` omits a batch unit, names one outside
    the batch, names one twice, or carries an entry that is no object, lacks `job` or `nostop`, or holds a
    framing field that is not a non-empty string, naming each: `check_return` grades a `list` as a JSON
    array and reads no entry.
  - Each framing field of each entry meets `tools/roles/roles_lib.py#check_authored_lines`, the line check
    a top-level field meets, since it is placed unfenced in the hashed task; the refusal names the unit,
    the field and the line.

  One failing entry refuses the split for every destination, as the join does. A `--unit` outside the
  batch, or none, refuses. `read_framing` then answers the destination's own entry as its `fields`, so the
  `### framing:` blocks are `tools/roles/handoff.py#render_framing_blocks`' over that entry, and the
  `population` an `--item` render requires is that entry's. The `Framed by:` line names the batch's
  prompt path and task-sha, the line TOOL-dBoundRoles-4 S4's rule-6 check reads. Observed by AC4 and
  AC5.
- **S5** — The key read. `prompts.batch` is read once in a render naming several units and in no other:
  for one unit the key decides nothing, its block being the same under either value and with no policy
  kit, so that render reads no key and prints no note. The read goes through
  `read_policy_setting("prompts.batch", root, with_default=True)` (TOOL-dBoundRoles-21 S1), the form
  TOOL-dBoundRoles-43 S21 gives a read with a catalogue default, so the policy kit answers its catalogue
  row's `per-batch` (the `prompts.batch` row of `tools/policy/catalogue.toml`) where the key is
  unset, and the roles kit types no copy of it. A None answer then means only that no policy kit was found: the render reads
  `per-task`, TOOL-dBoundRoles-4's cycle, and refuses, the note naming the absent kit one line of that
  refusal (§8 F3). Observed by AC2.
- **S6** — The docs. The build Skill (`tools/roles/SKILL.template.md`) states the batch route in its
  three-call sequence, and `help/roles.md` "How a task reaches an agent" and `tools/roles/README.md`'s
  handoff section name `prompts.batch`, the batch work order and the split. Observed by AC6.

## 3. Non-goals (OUT)

- The prompt writer, its cycle, `--for`, `--framed-by` and rule 6's framing check:
  TOOL-dBoundRoles-4. Rule 6 is unchanged: every destination of a batch names one prompt-writer file
  holding one marker, which it already admits.
- Harness stages. A harness's stage prompts do not pass through the prompt writer
  (TOOL-dBoundRoles-4 §8 F2), so a stage row's `fan` (TOOL-dBoundRoles-22 S1) bounds nothing here; the
  executor that frames a harness stage is dWellOiledMachine's.
- The role-by-step matrix and its arms: TOOL-dFurnishedOrders-9. The agent limit's key and reader:
  TOOL-dGroundRules-10 and TOOL-dBoundRoles-22.
- Validating the return's shape: TOOL-dBoundRoles-5's `tools/roles/roles_lib.py#check_return`; this unit adds the batch's
  join over `tasks` and the grading of its entries, which that check, reading a `list` as an array, does not see.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-9` — `derive_role_matrix`, through `read_item_matrix`, whose `roles` map must hold the batch's item under the destination role; without it a batch of a role the step does not seat passes
- **consumes-from** external — TOOL-dBoundRoles-4 S1 to S4 (`--for`, `gov-prompt-writer`'s `return`, `--framed-by`, the `Framed by:` line), TOOL-dBoundRoles-5's `check_return`, TOOL-dBoundRoles-17 S3's `--item`, TOOL-dBoundRoles-21 S1's `read_policy_setting`, TOOL-dBoundRoles-22 S5's `read_agent_limit`; each built and CLOSED at `7c685cecc`
- **hands-off** `TOOL-dFurnishedOrders-29` — the batch render, whose join moves into the return schema and whose key read, matrix read and refusals unit 29 S13, S16, S24 and S27 settle (ids 33, 36, 57, 12)

## 4. Design

### The cycle, batched

```
driver   handoff.py render --role gov-prompt-writer --build S --item item.design.unit-spec \
             --for gov-spec-writer --unit U-1 --unit U-2 --unit U-3 --input question="<details>"
           -> prompts/<…>-prompt-writer.md     ### input:question
                                               ### input:work-order:U-1 … :U-3
driver   Agent(subagent_type=gov-prompt-writer, prompt=<that task>)            one call
writer   {"outcome":"framed","tasks":[{"unit":"U-1","job":"…","nostop":"…"}, … U-3]}
driver   handoff.py render --role gov-spec-writer --build S --unit U-2 --framed-by <writer id>
           -> ### framing:job (U-2's entry) … Framed by: <the batch prompt> task-sha=<12hex>
driver   Agent(subagent_type=gov-spec-writer, prompt=<that task>)              once per unit
```

Under `per-batch` a step's three spec writers cost one prompt-writer call where TOOL-dBoundRoles-4
costs three. The driver still types its details once; the framing still never passes through it.

### The bound

A batch is the tasks one step sends at once to one role. The step is the work order's `--item`, and
the role must act there by `derive_role_matrix`, the matrix TOOL-dFurnishedOrders-9 derives from the
item declarations; the count is bounded by the agent limit, the one every stage's `cap` sits under,
because the batch's destinations are spawned together. A bound that cannot be read refuses the batch:
an unread matrix or limit is never read as no bound, and one render per unit stays open.
`check_batch_bound` holds the whole decision, made before any value is read: the key read of S5, the
item, the `--input spec=` flag, the matrix and the limit of S1 and S2.

### The join

`check_batch_tasks(tasks, units)` classes each entry by its `unit` as TOOL-dDeclaredLoop-29 S6 classes
rows: a batch unit with no entry is `dropped`, an entry outside the batch `invented`, a unit with two
entries `doubled`; each refuses the split for every destination, so no task is framed from a return
another task's entry contradicts. An entry of the wrong shape, or one holding a line
`check_authored_lines` refuses, refuses the split for every destination too: the entries are one
return, and a forged line in one leaves none of it trusted. The refusal names the class or the field,
the unit, and the route: render the prompt writer again.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tasks` | return field of `gov-prompt-writer` | none |
| `### input:work-order:<unit id>` | block head | none |
| `read_batch_units`, `check_batch_tasks`, `resolve_unit_spec`, `check_batch_bound` | functions in `handoff.py` | `py.function`, OK each |

### Migration

None stored. A single-unit render hands TOOL-dBoundRoles-4's `### input:work-order` block unchanged; the
prompt writer's own role text and return schema gain `tasks`, so its role-sha moves and the role index is
rendered again. The role file declares a `budget` larger by the bytes its rendered agent file gained and
by nothing else, since a role shipped over its budget is a defect in an install whose caps refuse and a
warning on every run here. A prompt file rendered before this unit is never a batch.

### Rollout

Live at landing at the default `per-batch` where the policy kit is installed; an owner who sets
`per-task` keeps one call per task.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/agents/gov-prompt-writer.agent.md`, rendered to `.claude/agents/gov-prompt-writer.md` and
  its row of `.claude/roles.json`
- `tools/roles/README.md`
- `tools/roles/SKILL.template.md`, rendered to `.claude/skills/build/SKILL.md`
- `tools/roles/adopt-roles.test.sh`
- `help/roles.md`

### Alternatives rejected

- **One prompt-writer call per batch whose framing every destination shares verbatim.** Five spec
  writers of one step write five different units; one shared `job` frames none of them well, so the
  return carries one entry per task.
- **The batch bounded by a stage row's `fan`.** No direct route has a stage row: rows exist on
  `workflow`-driver entries only (TOOL-dBoundRoles-22 S1), and those harnesses bypass the prompt
  writer.

## 5. Production-readiness checklist

- security — no new write path; a batch work order hands the same content `--for` hands per unit,
  the split takes each destination's framing only from its own entry, and every entry meets the line
  check a top-level framing field meets before any is placed.
- perf / scale — one prompt-writer spawn per batch in place of one per task; the batch work order
  grows by one `### input:work-order:` block per unit, bounded by the agent limit.
- error / empty / loading states — every refusal names its cause: the key under `per-task`, the
  matrix cell, the absent loop kit, the limit or its absence, a missing `--item`, an `--input spec=`
  beside several units, the join's class and unit, or an entry's field and line.
- observability — the batch's opening line names its units; each destination's `Framed by:` names
  the one batch file.
- risks — a prompt writer framing several tasks at once writes a weaker frame per task; `per-task`
  restores one call per task.
- testing — AC1 to AC6 by fixtures of the renderer and a planted transcript; the arm of §7 at the
  close.
- migration — none.
- user docs — `help/roles.md` names the key and the batch route (S6).

## 6. Acceptance criteria

- **AC1** — When `python handoff.py render --role gov-prompt-writer --build tFix --item item.build.unit-pass
  --for gov-builder --unit TOOL-tFix-1 --unit TOOL-tFix-2 --allowance <path> --input question=q --stdout`
  runs over a fixture build with `prompts.batch` unset, `<path>` one routed path of the fixture, since the
  builder's item is of the product class and its render refuses a work order granted none, it prints one
  work order whose task holds `### input:work-order:TOOL-tFix-1` and `### input:work-order:TOOL-tFix-2`,
  the `### input:spec` of each naming that unit's own spec file, and a marker carrying `unit=-`; with
  `--input spec=<path>` added it exits 1 naming that flag.
  Red when: the render writes one work order per unit, one block for both, or one unit's spec in both.
- **AC2** — When AC1's render runs with `prompts.batch = "per-task"` in the fixture's policy file, it
  exits 1 naming `prompts.batch` and the one-render-per-unit route; with one `--unit` and that unit's
  `--input spec=<path>` it renders a single `### input:work-order` block under both values; with no policy kit resolved it refuses a
  second `--unit` and prints the note naming the absent kit.
  Red when: `per-task` still batches, or the absent kit reads as `per-batch`.
- **AC3** — When AC1's render runs over a fixture loop kit whose `loop_items.py matrix --json` lists
  `item.build.unit-pass` under no step of `gov-builder`, it exits 1 naming the item and `gov-builder`;
  with no loop kit resolved, it exits 1 naming the loop kit and the one-render-per-unit route; with a
  stubbed `read_agent_limit` of 1, and with one answering None, it exits 1 naming
  `runtime.agents-in-flight`; with no `--item` it exits 1 naming `--item`.
  Red when: a batch of a role the step does not seat, larger than the limit, or under a bound that
  cannot be read, renders.
- **AC4** — When `python handoff.py render --role gov-builder --build tFix --unit TOOL-tFix-2 --input
  spec=<TOOL-tFix-2's spec> --framed-by <id>` reads a planted prompt-writer transcript whose work order is
  AC1's and whose return carries `tasks` for `TOOL-tFix-1` and `TOOL-tFix-2`, the task's `### framing:job`
  holds `TOOL-tFix-2`'s `job` byte for byte and not `TOOL-tFix-1`'s; a return whose `tasks` lacks
  `TOOL-tFix-2` refuses naming `dropped` and `TOOL-tFix-2`, one naming `TOOL-tFix-9` refuses naming
  `invented`, one naming `TOOL-tFix-1` twice refuses naming `doubled`; and one whose `TOOL-tFix-1` entry's
  `added` holds the line `### framing:job` refuses naming `TOOL-tFix-1`, `added` and the line, for
  `--unit TOOL-tFix-2` as for `TOOL-tFix-1`.
  Red when: the split takes a sibling's entry, frames a task from a return that drops another, or renders
  any destination from a return one of whose entries holds a forged line.
- **AC5** — When AC4's render runs for `TOOL-tFix-1` and for `TOOL-tFix-2`, both tasks' `Framed by:` lines
  name the one batch prompt path and the same task-sha.
  Red when: a destination names a per-unit file that does not exist, so rule 6 refuses its spawn.
- **AC6** — When `grep -n 'prompts.batch' help/roles.md` runs at the root and
  `grep -n 'per-batch' SKILL.template.md` in `tools/roles/`, each names the key and the batch route.
  Red when: the driver meets the batch flag with no route on its page.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `policy fixtures` · `check-wiring self-test` · `lexicon naming predicates` · `spawn-guard self-test` · `unattended-build self-test` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 AC4 · a batch render and its split over a planted transcript, staged by a render that ignores `prompts.batch`, by a split that takes the first entry, and by one that line-checks the destination's entry alone · none

## 8. Open questions

- **F1 — What bounds a batch on the direct route?** The brief's J-list reads a batch as "one stage's
  fan of one role". Options: (a) the destination role's tasks at one item, the role checked against
  `derive_role_matrix` and the count against the agent limit; (b) a stage row's `fan`, named by a
  `--stage` flag; (c) no bound but the units the driver names. (b) names rows that exist only on
  harness entries, whose stages never pass through the prompt writer (TOOL-dBoundRoles-4 §8 F2), so it
  bounds nothing a batch can be; (c) lets one call frame tasks of several steps, which FR-10 does not
  ask. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich survivor, its step
  FR-10's own word; the brief's "stage" is read as the item's step. widens: none · relaxes: none
- **F2 — One framing for the batch, or one per task?** Options: (a) a `tasks` list, one entry per
  unit; (b) the top-level fields shared by every destination; (c) both, a shared frame plus per-task
  deltas. (b) frames five different units with one job; (c) adds a merge rule for no stated need.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the brief's "the prompt writer's return gains a
  per-task key". widens: none · relaxes: none
- **F3 — With no policy kit, batch or not?** Options: (a) `per-task`, TOOL-dBoundRoles-4's cycle with
  a note; (b) the catalogue default `per-batch`, which only the absent kit can read. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3; the roles kit cannot read the catalogue without the policy kit,
  and the unbatched cycle is the parent's behaviour. widens: none · relaxes: none
- **F4 — The parents this unit calls.** TOOL-dBoundRoles-4, -5, -17, -21 and -22 were specced and
  unbuilt at base `2193e25d`. As built at `7c685cecc` all five are CLOSED,
  `tools/roles/agents/gov-prompt-writer.agent.md` exists, and `--framed-by` reads the transcript through
  `tools/roles/handoff.py#read_framing`, which finds it by `tools/roles/handoff.py#resolve_agent_transcript`,
  so the stop below fires for none of them. RESOLVED (agent,
  2026-10-26, delegated): the build run re-grounds on each section and stops the unit if one is still
  absent then, rung 1, the brief's rule for every deferred parent. widens: none · relaxes: none
- **F5 — With no loop kit, what does a batch do?** `read_item_matrix` answers None there. Options: (a)
  refuse, naming the loop kit and the one-render-per-unit route; (b) batch with the item unchecked and a
  note. Veto 1 discards (b): it renders the batch AC3 reds on, a role the step does not seat, since
  nothing read says otherwise. RESOLVED (agent, 2026-12-23, delegated): (a). options: (a) · pick: (a) ·
  admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — With no agent limit to read, what does a batch do?** `read_agent_limit` answers None where no
  policy kit does, a case S5 refuses first, so this one is the guard behind it. Options: (a) refuse,
  naming the key and the one-render-per-unit route; (b) read None as no limit; (c) a default typed in the
  roles kit. Veto 1 discards (b), since AC3 reds on a batch larger than the limit and an unread limit
  cannot show it is not. (c) copies a value the policy catalogue owns, so it ranks after (a). RESOLVED
  (agent, 2026-12-23, delegated): (a). options: (a) > (c) · pick: (a) · admitted-by: principle.p18 ·
  widens: none · relaxes: none
- **F7 — How does each unit's spec reach its block?** `--input` is one value per key. Options: (a) derive
  it per unit from the build's `spec/` folder by the id its first line defines, and refuse `--input spec=`
  beside several units; (b) a per-unit spelling, `--input spec:<unit id>=<path>`; (c) hand the one
  `--input spec=` to every block. Veto 1 discards (b) and (c): AC1's render passes no spec and
  `gov-builder` requires one, so under either it refuses, and (c) also hands a unit its sibling's spec.
  RESOLVED (agent, 2026-12-23, delegated): (a). options: (a) · pick: (a) · admitted-by: principle.p18 ·
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 2, FR-10, v2:1237 and :1559, the brief's
  J1 and J13, scout C's row for cl-0193, TOOL-dBoundRoles-4 and -22, and `tools/roles/handoff.py` at
  base `2193e25d`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-29, promoted from the round-1 spec audit (`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-28 · §2 S5 · re-grounded on dBoundRoles at `ac8ab8d5f`, by the cross-check record
  `build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`, row 6: `prompts.batch` is read
  with `with_default=True` (TOOL-dBoundRoles-21 S1, TOOL-dBoundRoles-43 S21), the roles-kit copy of
  `per-batch` goes, and a None means only the absent policy kit, F3's `per-task`; nothing else moved.
- rev-4 · 2026-12-03 · §2 S1 S3, §3, §7, §8 F4, §10 · the checker is named `check_return`; S3's template drops `refused` and `why`, the batch's refusal going through the shared refusal arm; the `--unit`, `render_handoff` and transcript cites become symbols and `read_transcript` goes; `--item` is TOOL-dBoundRoles-17 S3's; F4 and the Edges line state the five parents as built; the leg line gains `spawn-guard self-test` and `unattended-build self-test`, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-1-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows 3, 4, 5, 6, 7.
- rev-5 · 2026-12-23 · §2 S1 to S5, §3, §4 The bound, The join, Inventory, Migration and Files touched, §5, §6 AC1 to AC4, §7 the New arm line, §8 F5 to F7, §10 · corrected against the code at `c56889d64d`: the matrix is read through `read_item_matrix`, a batch whose matrix or agent limit cannot be read refuses, each unit's spec is derived from the build's spec folder, every entry of `tasks` meets the shape and line checks before any destination renders, a batch's return omits the top-level `job` and `nostop`, every prompt writer's return is read from JSON alone, and the catalogue row is cited by name; no earlier fork moved; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-2-landed-cycle.
- rev-6 · 2026-12-23 · §2 S3 S5, §4 The bound, Inventory and Migration, §6 AC1, and AC4 and AC5 for the unit ids alone, §10 · folds the deviation records of the built unit, read at `69c2c024dd`: `2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-837`, `2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-838`, `2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-839`, `2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-840` and `2026-12-23-build-TOOL-dFurnishedOrders-2-deviation-841`; no fork's decision moved; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-2-fold.

## 10. Reuse audit

The seams extended: TOOL-dBoundRoles-4's cycle on `tools/roles/handoff.py#render_handoff`, its
`--unit` flag, declared and checked against `UNIT_RE` in `tools/roles/handoff.py#main`, and its
transcript read, `tools/roles/handoff.py#read_framing` over
`tools/roles/handoff.py#resolve_agent_transcript`; the `return` template
grammar of TOOL-dBoundRoles-2 S4, whose `list` type carries the per-task key; TOOL-dDeclaredLoop-29
S6's dropped, invented and doubled classes, which the batch join reuses by name;
`tools/roles/roles_lib.py#read_item_matrix`, the one reader of `derive_role_matrix` in the roles kit, for
the step's role; `tools/roles/roles_lib.py#check_authored_lines` for the entries' lines; and the
first-line id rule of `tools/roles/handoff.py#resolve_build_ledger` for a unit's spec. `python tools/codebase-map/reuse_lookup.py "frame several
same-role tasks in one prompt writer call and split its return per task"` ranked stem matches
(`write`, `write_record`, `extract_prompt_marker`, `render_role`); no batching exists at base, and
nothing renders one work order for several units, so the four functions are new beside the parent's
cycle. Scout C's line cites for `--unit` and its check were read at base and are replaced by the
symbols above. The recall probe returned the
brief's and scout C's rows, FR-10 (flow-roles.md:274) and TOOL-dBoundRoles-4; none disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "how many prompt writer calls does a batch of
same-role tasks cost" --terms "prompt writer batch per-batch per-task framing work order fan stage role
FR-10"`
