# TOOL-dBoundRoles-14 — the `role` and `field` tag namespaces, their extractors and the role binding join

**Status:** CLOSED · rev-7 · 2026-11-22 · node d · Tier-2 · base 4ed9e567 · streams tooling · order 1 · advances TOOL-dBoundRoles-27

**Carries:** cl-dClosedLoop-0179@f74e2fff whole
**Carries:** node:tag-namespace.role
**Carries:** node:tag-namespace.field

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-25-build-TOOL-dBoundRoles-1-reuse-scout-a.md](../build/2026-10-25-build-TOOL-dBoundRoles-1-reuse-scout-a.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-6 TOOL-dBoundRoles-15 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-26 |
| [2026-10-25-build-TOOL-dBoundRoles-1-spec-stage-returns.md](../build/2026-10-25-build-TOOL-dBoundRoles-1-spec-stage-returns.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 |
| [2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-10-26-build-TOOL-dBoundRoles-1-spec-fix-return.md](../build/2026-10-26-build-TOOL-dBoundRoles-1-spec-fix-return.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 |
| [2026-10-26-build-TOOL-dBoundRoles-14-deviation-141.md](../build/2026-10-26-build-TOOL-dBoundRoles-14-deviation-141.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-14-deviation-142.md](../build/2026-10-26-build-TOOL-dBoundRoles-14-deviation-142.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-14-deviation-143.md](../build/2026-10-26-build-TOOL-dBoundRoles-14-deviation-143.md) | deviation | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-1-acceptance-ledger.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-1-acceptance-ledger.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-1-builder-return.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-1-builder-return.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-2-builder-return.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-2-builder-return.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-widen-1.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-widen-1.md) | widen | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-widen-2.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-widen-2.md) | widen | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-widen-3.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-widen-3.md) | widen | — |
| [2026-11-22-build-TOOL-dBoundRoles-14-widen-4.md](../build/2026-11-22-build-TOOL-dBoundRoles-14-widen-4.md) | widen | — |
| [2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md](../build/2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-11-30-build-TOOL-dBoundRoles-14-red-fix-83.md](../build/2026-11-30-build-TOOL-dBoundRoles-14-red-fix-83.md) | red-fix | — |
| [2026-11-30-build-TOOL-dBoundRoles-14-red-fix-90.md](../build/2026-11-30-build-TOOL-dBoundRoles-14-red-fix-90.md) | red-fix | — |
| [2026-10-25-prompt-TOOL-dBoundRoles-1-spec-brief.md](../prompts/2026-10-25-prompt-TOOL-dBoundRoles-1-spec-brief.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 |
| [2026-10-25-prompt-TOOL-dBoundRoles-1-spec-fix-brief.md](../prompts/2026-10-25-prompt-TOOL-dBoundRoles-1-spec-fix-brief.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 |
| [2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-9 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-37 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-66 TOOL-dBoundRoles-69 |
| [2026-10-26-prompt-TOOL-dBoundRoles-1-parents-reground.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-1-parents-reground.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-25 TOOL-dBoundRoles-43 TOOL-dBoundRoles-60 |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-build-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-build-brief.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-fix-1-spec-writer.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-fix-1-spec-writer.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-fix-2-spec-writer.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-fix-2-spec-writer.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-reground-a-spec-writer.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-reground-a-spec-writer.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-1-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-1-brief.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-2-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-2-brief.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief.md) | journal | TOOL-dBoundRoles-2 TOOL-dBoundRoles-1 TOOL-dBoundRoles-21 TOOL-dBoundRoles-37 TOOL-dBoundRoles-22 TOOL-dBoundRoles-49 TOOL-dBoundRoles-16 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-15 |
| [2026-10-26-review-TOOL-dBoundRoles-1-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dBoundRoles-1-spec-audit-round1.md) | spec-audit | TOOL-dBoundRoles-1 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-2 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 |
| [2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md](../reviews/2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md) | diff-review | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 |

<!-- /gen:spec-records -->

## 1. Goal

Register the two tag namespaces this build owns, `role` and `field`, each a row of the namespace
registry with its declaring source and its extractor, so every role slot is a `role.<slot>` tag and
every read key and harness stage key a `field.` tag the core's shape check grades. Until this unit
lands, PLAY-dOrderedCharter-10 S5 keeps every `role` tag red on purpose, and the `reads` vocabulary
keeps its own `:` separator beside the tag grammar's `.` (research-tags-b F1).

## 2. Scope (IN)

- **S1** — Two `[[namespace]]` rows in `tools/playbook/namespaces.toml`, in the registry's row shape
  (`tools/playbook/tag_index.py#REGISTRY_FIELDS`: `ns`, `owner`, `layer`, `source`, `extractor`,
  `role`, `purpose-source`, `join-armed-by`), per §4 "### The two rows". Observed by AC4.
- **S2** — `extract_role` in `tools/playbook/tag_index.py`: one row of kind `tag`, `role.<slot>`, per
  role file `{prefix}/roles/agents/<slot>.agent.md`, `<slot>` the front matter's `name`, parsed by the
  roles kit's `parse_front_matter` behind the verb `check_roles.py --print-tag-rows role`, run as a
  subprocess. The verb is found through `resolve_kit_dir("roles", "check_roles.py", KIT_DIR)`, the
  copy `tools/playbook/policy_value.py` carries and `tools/playbook/tag_index.py#load_memory_tree`
  already imports (§4 "### The extractors", §8 F5), so no second front-matter grammar exists and no
  roles module is imported. The row's text carries the role's raw `rules` value for S5. Observed by
  AC1.
- **S3** — `extract_field` in `tools/playbook/tag_index.py`: one row of kind `tag`,
  `field.<family>.<name>`, per read key of `READ_FAMILIES` in `{prefix}/roles/roles_lib.py`, its text
  the native key (`task:title`); and one, `field.stage.<seg>`, per distinct stage key of every
  `{prefix}/roles/workflows.toml` entry, `<seg>` the key folded by `derive_stage_field_tag` behind the
  same verb's `stage` mode. Observed by AC3.
- **S4** — The one read-key vocabulary, kept in `tools/roles/roles_lib.py`: `READ_KEYS` is derived
  from a new literal `READ_FAMILIES`, a dict from family to its field names holding the same 25 keys
  `READ_KEYS` holds at `760bfa18` (PINNED, measured 2026-11-22), `brief:prompt` and the `upstream`
  family among them. `derive_field_tag(key)` maps a native key to its tag, and
  `parse_read_key(entry)` accepts either spelling, `task:title?` or `field.task.title?`, and returns
  the native key and its optional flag. Every reader of a role's `reads` value reads each entry
  through `parse_read_key` and nothing else: R3 in `tools/roles/check_roles.py`, whose
  must-be-optional checks for `card:reuse` and `upstream:rows` grade the native key and the flag it
  returns; and, in `tools/roles/handoff.py`, `render_handoff` and the `render` verb's `--input` and
  `--upstream` check in `main`. Observed by AC5 and AC6.
- **S5** — The role binding join, `check_role_bindings` in `tools/playbook/gov_tag.py`, run by
  `run_check` under `check`: the widening of the rule-tag binding
  (`tools/roles/roles_lib.py#check_rule_tags`) to `role.<slot>` both ways, per §4 "### The binding
  join". Its units are each indexed unit manifest re-parsed through
  `instruction_units.parse_unit_rows`, one `Unit` the group of its own `role.` and `practice.`
  selectors, each manifest's text read by `read_served_text`, a module function of
  `tools/playbook/tag_index.py` lifted out of `check_namespace_purpose` (§8 F7). It prints `unarmed`
  while no unit it reads names a `role.` selector, never green. Observed by AC2.
- **S6** — The cited-but-undeclared join for both namespaces through PLAY-dOrderedCharter-10 S4's
  `check_namespace_joins` (`tools/playbook/tag_index.py#check_namespace_joins`): a `role.` or `field.`
  tag cited anywhere the index reads and declared by no extractor is red, naming the citation's path
  and line. Observed by AC1 and AC3.
- **S7** — Gov's eleven role files' `reads:` lines rewritten to the tag spelling (`input:spec`
  becomes `field.input.spec`), `gov-tester` among them. The catalogue region of
  `tools/roles/README.md` is re-rendered by `check_roles.py --write`, and that README's paragraph on
  how each `reads` key is sourced gains one sentence saying a key may be spelled as its tag. Arm 22 of
  `tools/roles/adopt-roles.test.sh`, which filters gov-spec-writer's raw `reads` entries by the
  `brief:` prefix, filters on the native key `parse_read_key` returns, so it still hands the brief
  family. A handoff's task block keeps the native key as its `###` heading, so its bytes and its
  task-sha are unchanged for the same inputs. Observed by AC6.
- **S8** — The fixture plants, on PLAY-dOrderedCharter-19 S13's `gov_tag.py --fixture --plant
  <case>`: `role-rows`, `role-binding` and `field-rows`, each a `SHAPE_PLANTS` entry named in
  `PLANTS` (`tools/playbook/gov_tag.py#SHAPE_PLANTS`) and a row of the `run_plant_rows tags` table in
  `tools/playbook/adopt-playbook.sh`. Observed by AC1, AC2 and AC3.
- **S9** — The name-check point and the registry's two pages. `role` and `field` reach `lexicon.py
  --tags`, PLAY-dOrderedCharter-10 S7's hand-off, through the registry they now sit in.
  `tools/playbook/README.md`'s table of the build that arms each later namespace loses its `role`
  row, and a sentence there names dBoundRoles as registering `role` and `field`. `help/tags.md` counts
  twenty registered namespaces where it says eighteen, gains a `role` and a `field` row in its
  namespace table, and loses its sentence saying `role` joins when dBoundRoles registers it. Observed
  by AC4 and AC7.

## 3. Non-goals (OUT)

- The grammar, the registry file, the index, the resolver, the shape check and the join factory:
  PLAY-dOrderedCharter-19's and PLAY-dOrderedCharter-10's, called here and never re-specced.
- The `workflow` namespace and the adopter forms `role.adopter.<name>` and `workflow.adopter.<name>`:
  TOOL-dBoundRoles-20's. `extract_role` yields whatever `name` a role file carries, so an adopter
  role file joins as data once that unit composes it.
- The item actor's native id `role:<slot>` (TOOL-dDeclaredLoop-24 S6) stays as it is; whether an
  actor names a declared role is that kind's composition check, not this join.
- A role item's inputs. `resolve_item_declaration` (`tools/loop/loop_lib.py#resolve_item_declaration`)
  hands a role item its role's `reads` value raw, and the loop's layer check grades only an item row's
  own `inputs`, so neither moves here.
- Renaming the harness stage keys themselves. `specWriter`, `diffFinder` and their siblings are JSON
  keys every harness template reads (`tools/workflows/tier2-review.template.js#ROLE_KEYS`,
  `tools/workflows/unattended-build.template.js#ROLE_KEYS`); only their tags are folded (§8 F2).
- The `[[workflow.stages]]` row form: TOOL-dBoundRoles-22 re-points `extract_field`'s stage half to
  each row's `key` when it moves the table.
- Expanding a `field` tag into the work order: TOOL-dBoundRoles-3 reads the tags when it renders.

### Edges

- **consumes-from** external — PLAY-dOrderedCharter-19's registry, index, resolver and fixture, and PLAY-dOrderedCharter-10's `check_tag_shape` and `check_namespace_joins`; without them neither row has a reader
- **hands-off** `TOOL-dBoundRoles-1` — `role.<slot>`, the member each new role file it adds becomes
- **hands-off** `TOOL-dBoundRoles-20` — `role.<slot>`, the member set a repository's roles compose beside
- **hands-off** `TOOL-dBoundRoles-19` — `role.<slot>`, the tag each house file moved into the overlay selects its role by
- **hands-off** `TOOL-dBoundRoles-3` — `field.<family>.<name>`, the tag a work order names each handed input by
- **hands-off** `TOOL-dBoundRoles-22` — `field.<family>.<name>`, with `field.stage.<seg>` read from the stage rows it moves to
- **hands-off** `TOOL-dBoundRoles-43` — `READ_FAMILIES`, `extract_role` and the cited-but-undeclared join, which unit 43 extends to the work order, `handoff.py`'s vocabulary and the overlay's role rows (ids 15, 34, 38 and 63 of the round-1 spec audit)
- **hands-off** `TOOL-dBoundRoles-59` — `parse_read_key`, through which unit 59 folds each entry unit 53's read check reads (id 21 of the round-1 audit of units 52 to 58)
- **hands-off** `TOOL-dBoundRoles-60` — `parse_read_key`, through which unit 60 reads 58 AC5's control role, and §3, where unit 60's pass mirrors unit 52's new edge (ids 22 and 23 of the round-1 audit of units 52 to 58)

## 4. Design

### The two rows

```toml
# tools/playbook/namespaces.toml, after its last [[namespace]] row (`check`), before its [[native]] rows
[[namespace]]
ns = "role"
owner = "dBoundRoles"
layer = "layer.roles"
source = "{prefix}/roles/agents/*.agent.md"
extractor = "tag_index:extract_role"
role = "selects"
purpose-source = "memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md"
join-armed-by = "dBoundRoles"

[[namespace]]
ns = "field"
owner = "dBoundRoles"
layer = "layer.roles"
source = "{prefix}/roles/roles_lib.py, {prefix}/roles/workflows.toml"
extractor = "tag_index:extract_field"
role = "describes"
purpose-source = "memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md"
join-armed-by = "dBoundRoles"
```

`role` selects: an instruction unit's `scope` names a role (layer-roles `[tags]`, "every instruction
unit names the roles it binds"; PLAY-dOrderedCharter-11 S1 selects by it). `field` describes: it names
an input, and no unit selects by it. Because `role` selects, `check_namespace_joins` grades each
declared role as selecting a unit once any unit's `scope` names a `role.` tag, and prints `selects ·
unarmed` until then; at `760bfa18` no unit row of `tools/playbook/instructions.toml` or
`.governance/instructions.toml` names one. `layer.roles` is a `kind = "core"` row of
`tools/playbook/layers.toml`, the layer `tools/roles/kit.toml` declares, so PLAY-dOrderedCharter-19
S14's `owned` arm (`tools/playbook/tag_index.py#check_owned`) reds neither row's members.

A `source` spells the tool root `{prefix}/`, as the registry's header says
(`tools/playbook/namespaces.toml@760bfa18:11`). The `purpose-source` is the systems record,
path-only: `check_namespace_purpose` (`tools/playbook/tag_index.py#check_namespace_purpose`) reads a
`<path>#<field>` source only at a `.toml` or `.py` path, so rev-5's `.md` source with `#design-tags`
reds both rows, and a path-only source prints in its `path_only` count and grades no field (§8 F6).
`owner = "dBoundRoles"` is a `[[build]]` row of `memory/project/chain.toml`.

| `ns` | Members at `760bfa18` | Source |
|---|---|---|
| `role` | 11, one per file under `tools/roles/agents/` | each file's `name` |
| `field` | 25 read keys plus 7 distinct stage keys | `READ_FAMILIES`; each `stages` key |

The counts are PINNED, measured 2026-11-22 at `760bfa18` (`ls tools/roles/agents`,
`tools/roles/roles_lib.py#READ_KEYS`, the four `stages` tables at
`tools/roles/workflows.toml@760bfa18:37`, `:46`, `:55` and `:64`); the check DERIVES them at every run.

### The extractors

Each keeps the index's extractor contract (`tools/playbook/tag_index.py#_derive_applicable`,
`#_write_parsed`): `fn(ctx, path, text=None)`. With `text` None it is the applicability probe and
returns `""` for a path it reads and None for any other. Given the blob's text it returns 5-tuples
`(tag, kind, line, end, text)`, which `_write_parsed` inserts into `blob_row`. The kind is `tag`:
only a kind of `DEFINE_KINDS` (`doc`, `section`, `tag`) declares a member to `check_namespace_joins`,
`check_tag_shape` and `check_namespace_purpose`, so any other kind leaves both namespaces declaring
nothing and every citation undeclared.

```
extract_role(ctx, path)        -> "" for {prefix}/roles/agents/*.agent.md under the tool root, else None
extract_role(ctx, path, text)  -> [("role.<name>", "tag", n, n, the raw `rules` value)], n the `name:` line
extract_field(ctx, path)       -> "" for {prefix}/roles/roles_lib.py or {prefix}/roles/workflows.toml, else None
extract_field(ctx, path, text) -> roles_lib.py:   ("field.<family>.<name>", "tag", n, n, "<family>:<name>")
                                  workflows.toml: ("field.stage.<seg>", "tag", n, n, the stage key)
```

The tool root is the parent of `ctx["kit"]`, each `{prefix}/` spelling resolved by
`resolve_prefix_token`, as `tools/playbook/tag_index.py#_read_tool_file` derives it for
`extract_step`; `extract_field` probes through `_read_tool_file` itself, and `extract_role` matches
the resolved glob with `fnmatch`. A read key's `n` is the line of its name in the literal; a stage
key's is the first `stages` line that carries it.

`extract_field` reads `READ_FAMILIES` from the blob with `ast.parse` and `ast.literal_eval` of that one
assignment, as `extract_level` reads `LEVELS`, so the index reads the committed vocabulary, never the
importing process's module. The role grammar is reached by subprocess, since a kit imports no sibling
kit (PLAY-dOrderedCharter-7 §4 "The policy reads"; TOOL-dDeclaredLoop-18 §4, "the policy kit is
reached only by that subprocess"): `extract_role` and the `workflows.toml` half of `extract_field`
run the roles kit's `check_roles.py --print-tag-rows role|stage` under `sys.executable`, the blob's
text on stdin. The verb, minted here, prints one JSON object per member, `{"tag", "line", "text"}`,
from `parse_front_matter` over a role file or from `derive_stage_field_tag` over each `stages` key of
a `tomllib` parse, deduped; it reads only the text it is handed, so the rows stay keyed by committed
blob. A blob it cannot parse exits 2 naming the defect, which the extractor prints and yields nothing
for. A `resolve_kit_dir` that raises `LookupError` is printed once, and both extractors yield nothing.
The extractors never validate: a malformed `name` reaches PLAY-dOrderedCharter-10 S3's
`check_tag_shape`, which reds it with its reason.

### The read-key vocabulary

```python
READ_FAMILIES = {"task": ("title", "goal", "in", "out", "todo", "reuse", "acceptance", "gates"),
                 "card": ("route", "records", "classes", "read", "open", "reuse"),
                 "brief": ("prompt", "goal", "items", "acceptance", "gates", "non-goals"),
                 "input": ("spec", "diff", "question", "prompt"),
                 # legal only optional, since only an item naming upstream items has rows (TOOL-dDeclaredLoop-29)
                 "upstream": ("rows",)}
READ_KEYS = frozenset("%s:%s" % (f, n) for f, names in READ_FAMILIES.items() for n in names)
```

The native key `task:title` stays the vocabulary's member and the tag `field.task.title` its tag, the
two-name form systems.md `[design-tags]` gives a node with a native id ("the resolver accepts both").
`parse_read_key` strips one trailing `?` as the optional flag, folds `field.<family>.<name>` to
`<family>:<name>`, and returns any other entry unchanged. R3 grades what it returns on all four
checks, where `tools/roles/check_roles.py@760bfa18:209-222` grades the raw entry today: a key outside
`READ_KEYS` (`field.task.titel` folds to `task:titel`), with the message naming the raw entry; a key
named twice, the two spellings of one key included; and `card:reuse` or `upstream:rows` without the
flag, whichever spelling carries it. `render_handoff`'s family dispatch and its `### <key>` block
headings (`tools/roles/handoff.py#render_handoff`), and the `render` verb's `--input` and `--upstream`
check (`tools/roles/handoff.py#main`), read native keys exactly as at `760bfa18`. The `upstream` family
TOOL-dDeclaredLoop-29 added is one `READ_FAMILIES` entry, and a later family joins the same way.

### The stage-key fold

`derive_stage_field_tag(key)` lower-cases each capital and puts a hyphen before it:
`specWriter` → `field.stage.spec-writer`. `STAGE_KEY_RE` (`tools/roles/check_roles.py#STAGE_KEY_RE`,
`^[a-z][A-Za-z]*$`), by which R9 grades every stage key, admits no digit and no hyphen, so the fold is
injective and no two keys share a tag. The extractor dedupes a key several workflows share
(`specFinder`, `builder`, `skeptic`, `synthesis`).

### The binding join

layer-roles `[tags]` widens the `rules:` binding both ways: a unit's `role.*` scope and each role's
`rules:` must agree. The index holds no grouping of a unit's selectors: `extract_unit` puts its `tag`
row on the `tag =` line and each selector row on the line of the `scope` entry holding it, so neither a
shared line nor the nearest `tag` row above groups them, since `scope` may precede `tag`
(`tools/playbook/instruction_units.py#extract_unit`; §8 F7). The join re-parses instead:

- Its paths are the view's `tag` and `selector` rows whose extractor is one of
  `tools/playbook/tag_index.py#UNIT_EXTRACTORS`, each path once: the kit manifests and the overlay
  `extract_repo` serves, and never a change record, whose row is of kind `retired`.
- Each path's text is `read_served_text(ctx, path)`: the worktree file, which is the served blob,
  since the view is HEAD plus this worktree's edits and an edited file's blob is a `hash-object`
  written to no object store (`tools/playbook/tag_index.py#build_overlay`), so no read by blob id
  reaches it. `check_namespace_purpose` holds that read inline today as `read_served`
  (`tools/playbook/tag_index.py#check_namespace_purpose`); it is lifted to the module function both
  call, the cache staying the caller's, rather than copied.
- Each text goes through `instruction_units.parse_unit_rows(text, path)`
  (`tools/playbook/instruction_units.py#parse_unit_rows`), its faults left to the schema check. One
  `Unit` is one group: its `role.` selectors are its `scope` entries with that prefix, and its
  practices each `<tag>` of a `scope` entry `practice.<tag>`.

A unit is named by its `tag`, or `unit row <index>` when it has none, at `<path>:<line>`, its
`[[unit]]` header's line. A role's `rules` value is its `role` row's text (S2), read through
`tools/playbook/tag_index.py#read_text_of`, and a red against a role sits at that row's path and line.

```
for each unit u whose scope names role.<slot> and practice.<tag>:
    red unless <tag> is among <slot>'s rules entries, ? stripped        "unit <u> binds <tag> to role.<slot>, whose rules does not cite it"
for each role <slot> whose rules cites <tag>:
    let B = units whose scope names practice.<tag> and any role. selector
    red when B is non-empty and no unit in B names role.<slot>          "role.<slot> cites <tag>, and no role-bound unit of it selects role.<slot>"
```

A unit naming `practice.<tag>` and no role selector binds every reader, so it is never a disagreement.
While no unit read names a `role.` selector, the join prints one `unarmed` line and grades nothing.
`check_rule_tags` itself is unchanged: it still grades a `rules` value against the charter's
practices, and this join grades the same value against the units. `run_check`
(`tools/playbook/gov_tag.py#run_check`) calls the join beside `check_namespace_joins` and adds its
reds to the run's.

### Inventory

Minted: the two rows of S1; `extract_role` and `extract_field`; `read_served_text`; `READ_FAMILIES`, `derive_field_tag`,
`parse_read_key` and `derive_stage_field_tag` in `roles_lib.py`; the `--print-tag-rows role|stage`
mode of `check_roles.py`; `check_role_bindings`; the plants of S8. Naming cells: each function is
asked of `python tools/lexicon/lexicon.py --suggest <name> --as py.function` at the pass.

### Migration

Additive. The colon spelling stays legal in every `reads` value, so an adopter's own role file renders
unchanged; gov's eleven files move to the tag spelling in this unit (S7). At `760bfa18` no tracked
Markdown outside the build records cites a backticked or bracketed `role.` or `field.` span (PINNED,
`git grep` on 2026-11-22), and the join grades no build record, so its first run grades the members
alone.

### Rollout

Live at landing on the `tags (the resolver's checks)` leg, `gov_tag.py check`, which already runs every
registered namespace's extractor, and on the `roles catalogue` leg for R3.

### Files touched (estimate)

- `tools/playbook/namespaces.toml`
- `tools/playbook/tag_index.py` (the extractors, and `read_served_text` lifted out of `check_namespace_purpose`)
- `tools/playbook/gov_tag.py`
- `tools/playbook/adopt-playbook.sh` (the plant rows of S8)
- `tools/playbook/README.md`
- `tools/roles/roles_lib.py`
- `tools/roles/check_roles.py` (R3 and the `--print-tag-rows` mode)
- `tools/roles/handoff.py`
- `tools/roles/adopt-roles.test.sh` (arm 22's filter and the new R3 arm)
- `tools/roles/agents/` (the eleven `reads:` lines)
- `tools/roles/README.md` (the catalogue region, rendered by `check_roles.py --write`, and one sentence)
- `help/tags.md`

### Alternatives rejected

- **Renaming the stage keys to kebab case.** Every harness template and its suite spells them as
  JSON keys, and the fold gives the same tag with none of that churn (§8 F2).
- **`READ_KEYS` read by importing `roles_lib` inside the extractor.** The import reads the working
  tree, and the index's rows are keyed by committed blob (PLAY-dOrderedCharter-19 S4); a kit imports
  no sibling kit either (PLAY-dOrderedCharter-7 §4), the rule that puts the role grammar behind S2's
  subprocess verb.
- **A second front-matter parser in `tag_index.py`.** `parse_front_matter` refuses an indented,
  repeated or unknown key, and a copy would drift from it.

## 5. Production-readiness checklist

- security — no write path; the extractors parse committed blobs read-only, and `ast.literal_eval`
  evaluates one literal and never runs code.
- perf / scale — two extractors over thirteen blobs (eleven role files, `roles_lib.py` and
  `workflows.toml`), one subprocess per role or `workflows.toml` blob, twelve on a cold index; the
  index re-parses only changed blobs.
- error / empty / loading states — an empty population prints `unarmed`, never green; a roles kit the
  index cannot resolve leaves both namespaces `unarmed` with one line saying why.
- observability — `gov_tag.py check` names each armed namespace on its joins line and prints one
  `unarmed` line per empty one, and the binding join adds one line with its graded pair count.
- risks — a role file renamed without its citations reds the join at that pass, which is the intent;
  the fold hides a stage key's case from the shape check, said in §4. The extractor version hashes
  `tag_index.py` and its import closure (`tools/playbook/tag_index.py#derive_extractor_versions`), and
  `check_roles.py` and `roles_lib.py`, reached by subprocess, sit outside it: an edit to
  `parse_front_matter` or `derive_stage_field_tag` re-parses no blob the index already holds until that
  blob or `tag_index.py` changes, and `gov_tag.py --rebuild` is what clears it.
- testing — the plants of S8 and the R3 case, observed by a pass through the fixture and the checker;
  the suite arms in §7 are observed RED then GREEN by the main loop at the close.
- migration — none owed by an adopter, as §4 Migration says.
- user docs — `help/tags.md`, the page on the tag registry, is updated by S9; no page under `help/`
  describes the `reads` grammar. `tools/playbook/README.md` and `tools/roles/README.md` are updated
  by S7 and S9.

## 6. Acceptance criteria

- **AC1** — When `python gov_tag.py --fixture --plant role-rows` runs, its fixture holding role files
  named `gov-builder` and `gov-skeptic` and a guide citing `role.gov-builder` and `role.gov-buildr`, the
  index holds both `role` members and the check exits 1 naming `role.gov-buildr` alone as cited and
  undeclared in `role`; and `grep -nE "import roles_lib|roles_lib\.(parse|derive)" tag_index.py` run in
  `tools/playbook/` prints nothing.
  Red when: `extract_role` yields nothing, or yields a kind outside `DEFINE_KINDS`, so both citations
  read undeclared; or the `role` row is absent, so both read `namespace not registered`; or the
  extractor imports the roles library.
- **AC2** — When `python gov_tag.py --fixture --plant role-binding` runs, its fixture declaring
  `practice.verify` and `practice.yagni` and holding one unit manifest, the fixture kit's,
  whose first row is `unit.beta`, its `tag` line before `scope = ["practice.verify", "role.gov-skeptic"]`,
  and whose second is `unit.alpha`, `scope = ["role.gov-builder", "practice.yagni"]` before its `tag`
  line, beside a `gov-builder` whose `rules` cites `verify` and not `yagni` and a `gov-skeptic` citing
  `verify`: it exits 1 with two role-binding reds, one naming `unit.alpha` at its `[[unit]]` line and
  one naming `role.gov-builder` as citing `verify`, and no role-binding red names `unit.beta`. With
  `gov-builder`'s `rules` set to `yagni` alone, it exits 0.
  Red when: `check_role_bindings` grades one direction only, so the `role.gov-builder` red is absent;
  or it groups selectors by a shared line, so no unit binds a role and the `unit.alpha` red is absent;
  or by the nearest `tag` row above, so `unit.alpha`'s selectors read as `unit.beta`'s and a red names
  `unit.beta`.
- **AC3** — When `python gov_tag.py --fixture --plant field-rows` runs, the index holds
  `field.task.title`, `field.input.spec` and `field.stage.spec-writer`, each once, and a guide citing
  `field.task.titel` exits 1 naming it.
  Red when: the stage half yields `field.stage.specWriter`, which the shape check reds as `segment
  outside seg`, or a shared key such as `skeptic` is yielded twice.
- **AC4** — When `grep -cE '^ns = "(role|field)"' namespaces.toml` runs in `tools/playbook/`, it
  prints 2; `grep -nE '^purpose-source = "[^"]*\.md#' namespaces.toml` run there prints nothing;
  `grep -n 'dBoundRoles' README.md` run there names `role` and `field` as registered; and
  `grep -cE '^\| .(role|field). \|' help/tags.md` run at the repository root prints 2.
  Red when: a row is missing, so a tag in that namespace still reads `namespace not registered`; or a
  row's `purpose-source` names a field in a `.md` file, which the `purpose` arm reds.
- **AC5** — When `python -c "import roles_lib as l; print(l.parse_read_key('field.task.title?'), l.parse_read_key('task:title'), l.derive_stage_field_tag('diffFinder'))"`
  runs in `tools/roles/`, it prints `('task:title', True) ('task:title', False) field.stage.diff-finder`.
  Red when: the tag spelling is not folded to the native key, so `render_handoff` dispatches it to no
  family.
- **AC6** — When `python check_roles.py` runs in `tools/roles/` over the tree with the eleven migrated
  `reads:` lines, it exits 0; with one entry planted as `field.task.titel` it exits 1 with one R3 line
  naming it; with gov-reuse-scout's `field.card.reuse?` planted without its `?` it exits 1 with one R3
  line saying `card:reuse` must be optional; and `python handoff.py render --role gov-skeptic --build
  dBoundRoles --input spec=<a spec path> --stdout` prints the same `task-sha=` before and after the
  migration.
  Red when: R3 reads the raw entry rather than `parse_read_key`'s result, so a migrated line reds or
  the bare tag spelling of `card:reuse` passes; or the `render` verb's input check reads the raw entry,
  so `--input spec` is refused as a key gov-skeptic does not read; or the task block's heading moves
  to the tag spelling and the task-sha changes.
- **AC7** — When `printf 'role.field.x\n' | python tools/lexicon/lexicon.py --tags` runs, it exits 1
  refusing a first segment that is a namespace word, the word read from the registry.
  Red when: `field` is not a registered word, so the name passes.

## 7. Gates

The pass adds no leg: the `tags (the resolver's checks)` leg, `gov_tag.py check`, runs every
registered namespace's extractor and the joins, and this unit's rows join it as data.

`roles catalogue` · `roles render selftest` · `roles adopter self-test` · `playbook render selftest` · `tags (the resolver's checks)` · `govkit acceptance matrix` · `policy fixtures` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/playbook/adopt-playbook.sh · covers AC1 AC2 AC3 · the playbook-render selftest runs `gov_tag.py --fixture` under each plant of S8, its failing case staged by `role-rows` and `role-binding` · none
New arm: tools/roles/adopt-roles.test.sh · covers AC6 · a fixture role whose `reads` carries `field.task.titel` stages the failing case, one R3 line, while `field.task.title` yields none · none

## 8. Open questions

- **F1 — Which spelling do gov's own role files carry once the tag exists?** Options: (a) the tag
  spelling `field.task.title`, the colon spelling still legal; (b) keep the colon spelling and emit the
  tag only in the index; (c) the tag spelling with the colon refused, which reds every adopter role
  file on update and needs an upgrade step. (c) widens the unit into a migration nobody asked for, and
  (b) leaves two separators in gov's own text, against research-tags-b F1's "migrate, so one
  separator remains". RESOLVED (agent, 2026-10-25, delegated): (a), rung 1, research-tags-b F1 and
  systems.md `[design-tags]` "the resolver accepts both" for a node with a native id; the colon
  spelling is a native id and is never retired, so no follow-up is owed.
  widens: none · relaxes: none
- **F2 — How do the harness stage keys become tags, when the shape forbids capitals?** Options: (a)
  rename every stage key to kebab case in `workflows.toml` and every harness template and suite;
  (b) fold each key into its tag, `specWriter` to `field.stage.spec-writer`, the key unchanged;
  (c) leave stage keys out of the namespace. (c) fails the brief's shared interface I2, which names
  `field.stage.<key>`; (a) changes a harness argument contract for a name. RESOLVED (agent,
  2026-10-25, delegated): (b), rung 3, the most feature-rich survivor, tie-broken by fewer open
  questions; the fold is injective under `STAGE_KEY_RE`, said in §4.
  widens: none · relaxes: none
- **F3 — Where does the binding join live?** Options: (a) in `tools/playbook/gov_tag.py check`, reading
  the role rows and unit rows the index already holds; (b) in `check_rule_tags`, importing the
  playbook kit's unit reader into the roles kit. (b) makes a core kit's library import a sibling kit
  for every render, and the index already holds both halves. RESOLVED (agent, 2026-10-25,
  delegated): (a), rung 3, reuse of the join seam PLAY-dOrderedCharter-10 S4 sets.
  widens: none · relaxes: none
- **F4 — The parent sections this unit calls are specced and not built at `4ed9e567`.**
  PLAY-dOrderedCharter-19 S2, S4, S13 and PLAY-dOrderedCharter-10 S3, S4, S7 have no code at base.
  RESOLVED (agent, 2026-10-25, delegated): the build run re-grounds on each section at its base and
  stops this unit if one is still absent then, rung 1, the brief's rule for every unbuilt parent.
  Discharged at `760bfa18`: each section has code there, as the first builder's return
  `2026-11-22-build-TOOL-dBoundRoles-14-1-builder-return` records and rev-6 re-read.
  widens: none · relaxes: none
- **F5 — How do the playbook kit's extractors reach the roles kit's front-matter parser and stage
  fold?** A kit imports no sibling kit (PLAY-dOrderedCharter-7 §4; TOOL-dDeclaredLoop-18 §4, the
  pattern this unit copies). Options: (a) a roles-kit verb, `check_roles.py --print-tag-rows role|stage`,
  minted here and run as a subprocess with the blob's text on stdin; (b) a declared `requires_if` row
  on the playbook kit's descriptor naming `roles`, keeping the import, the shape of the `requires_if`
  rows of `tools/memory-tree/kit.toml`; (c) a parser and a fold copied into `tag_index.py`. (b) makes
  the playbook kit the one in-process consumer of a kit its siblings reach by subprocess, and (c) is
  the second grammar §4 rejects. Rev-3 imported `roles_lib` through `resolve_kit_dir`, which the rule
  rules out. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1, PLAY-dOrderedCharter-7 §4 and
  TOOL-dDeclaredLoop-18 §4.
  widens: none · relaxes: none
- **FACT-QUESTION · F6 — Which `purpose-source` do the two rows carry, when the `purpose` arm reads no
  field in a `.md` file?** Options: (a) rev-5's systems record, path-only, its `#design-tags` dropped;
  (b) `#h1` for `role`, each role file's first `# ` line, and `{prefix}/roles/roles_lib.py#READ_FAMILIES`
  for `field`; (c) each row's own source path-only, `tools/roles/README.md` for `role`. The probe:
  `check_namespace_purpose` reads `h1` only as a Markdown member's first `# ` line, and
  `grep -c "^# " tools/roles/agents/*.agent.md` prints 0 for all eleven at `760bfa18`, since R5
  refuses a `# ` line in a role body, so (b)'s `role` half reds every member; its `field` half grades
  only the read-key members, and only that the module assigns the name. (c) grades no more than (a)
  and moves rev-5's source for nothing. RESOLVED (agent, 2026-11-22, delegated): (a), rung 2, the
  probe leaves path-only the one form the `role` row can pass, and (a) keeps rev-5's source, the
  brief's non-goal of no change beyond what a divergence forces.
  widens: none · relaxes: none
- **F7 — How does the binding join group a unit's `role.` and `practice.` selectors, when the index
  carries no grouping?** `extract_unit` gives each selector row the line of its `scope` entry and the
  `tag` row its own line, and no row carries the unit's span (the second builder's return
  `2026-11-22-build-TOOL-dBoundRoles-14-2-builder-return`). Options: (a) `check_role_bindings`
  re-parses each indexed unit manifest's blob through `instruction_units.parse_unit_rows`, which
  `gov_tag.py` already imports; (b) `extract_unit` emits each unit's selector rows at its `tag` row's
  line, or carries the unit's span as the `tag` row's end line; (c) another grouping key. (b) widens
  Files touched into `tools/playbook/instruction_units.py` and moves the red locations
  `check_namespace_joins` prints for every selector; (c) names no key the code carries. RESOLVED
  (agent, 2026-11-22, delegated): (a), rung 3, reuse of a seam already imported; the served text it
  parses is read by `read_served_text`, lifted out of `check_namespace_purpose` in a file Files touched
  already names, per §4 "### The binding join".
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-25 · initial draft, from the packet's Items 14, the brief's shared interface I2 and
  owned-node table, scout A's row for cl-0179, TOOL-dDeclaredLoop-18 as the pattern, and the roles kit
  at base `4ed9e567`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the **hands-off** bullet mirroring the edges of TOOL-dBoundRoles-43, promoted by the round-1 spec audit of the 26 unit specs; nothing else moved.
- rev-3 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dBoundRoles-59 and TOOL-dBoundRoles-60, the HIGH promotion and the minors batch of the round-1 audit of units 52 to 58; nothing else moved.
- rev-4 · 2026-10-26 · S2 · S3 · §4 The extractors · §4 Inventory · §4 Files touched · §4
  Alternatives rejected · §5 · AC1 · §8 F5 · re-grounded on the cross-check record
  `2026-10-26-build-TOOL-dBoundRoles-1-parents-crosscheck`, row 27: the extractors reach the role
  grammar through the roles kit's new `check_roles.py --print-tag-rows` by subprocess and import no
  roles module; the rejected `READ_KEYS` import now also cites the sibling-kit rule.
- rev-5 · 2026-11-22 · §7 · the leg line gains `policy fixtures`, whose guard holds
  `tools/playbook/tag_index.py` that §4 Files touched names, by
  `2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief`; nothing else moved.
- rev-6 · 2026-11-22 · S1 to S9 · §3 · §4 · §5 · AC1 · AC4 · AC6 · §7 · §8 F4 F5 F6 · §10 · re-grounded
  at `760bfa18` by `2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-1-brief`, folding the four
  divergences of `2026-11-22-build-TOOL-dBoundRoles-14-1-builder-return`: `READ_FAMILIES` holds all 25
  keys, `brief:prompt` and the `upstream` family included, and R3's must-be-optional checks grade
  `parse_read_key`'s native key; eleven role files, `gov-tester` among them; the extractor contract
  `fn(ctx, path, text=None)` returning 5-tuples of kind `tag`; a path-only `purpose-source` (F6) and
  `source` spelled from `{prefix}/`. Stale claims re-grounded: `handoff.py`'s `render` input check
  and arm 22 of `adopt-roles.test.sh` read `reads` too, so S4 and S7 name them; `help/tags.md` is the
  registry's user page, so S9 and §5 owe it; the leg is `tags (the resolver's checks)`; §5 states the
  extractor version's subprocess gap; every moved citation re-pointed to a symbol or a pinned line.
- rev-7 · 2026-11-22 · S5 · §4 The binding join · §4 Inventory · §4 Files touched · AC2 · §8 F7 · §10 ·
  by `2026-11-22-prompt-TOOL-dBoundRoles-14-spec-fix-2-brief`, folding the divergence of
  `2026-11-22-build-TOOL-dBoundRoles-14-2-builder-return`: the join re-parses each indexed unit
  manifest through `parse_unit_rows`, one `Unit` per group, its text read by `read_served_text`, lifted
  out of `check_namespace_purpose`; AC2's fixture puts `scope` before `tag` so a line-keyed or
  nearest-tag grouping reds it; nothing else moved.

## 10. Reuse audit

The seam extended is PLAY-dOrderedCharter-19's namespace registry and PLAY-dOrderedCharter-10's
extractor module, shape check and per-namespace join, built at `760bfa18`
(`tools/playbook/tag_index.py#read_namespaces`, `#check_tag_shape`, `#check_namespace_joins`), with
TOOL-dDeclaredLoop-18 S1-S6 as the copied pattern and `extract_step`, `extract_level` and
`_read_tool_file` as the extractors copied. In the roles kit the seams are `READ_KEYS`
(`tools/roles/roles_lib.py#READ_KEYS`), `parse_front_matter` (`#parse_front_matter`),
`check_rule_tags` (`#check_rule_tags`) and R3 (`tools/roles/check_roles.py@760bfa18:209-222`), each
re-read at `760bfa18`; the kit reaches the roles kit through the `resolve_kit_dir` copy
`tools/playbook/tag_index.py#load_memory_tree` already imports from `policy_value.py`, and the plants
extend `tools/playbook/gov_tag.py#SHAPE_PLANTS`. The binding join reuses `parse_unit_rows`
(`tools/playbook/instruction_units.py#parse_unit_rows`), the one manifest parser, through the
`instruction_units` import `gov_tag.py` already holds (`tools/playbook/gov_tag.py@71b54e13:42`), and the
served-text read of `tools/playbook/tag_index.py#check_namespace_purpose`, lifted, never copied (§8 F7). The task's recall named TOOL-dBoundRoles-6 and
TOOL-dWitnessedBar-23, the unit that added `gov-tester`, the eleventh role file. `python
tools/codebase-map/reuse_lookup.py "register a tag namespace for role slots and read-key fields"` ranked
generic name stems at rev-1, before the registry existed; at rev-6, `python
tools/codebase-map/reuse_lookup.py "a tag extractor reading a sibling kit's file under the tool root"`
ranked `resolve_kit_dir` and `read_rows` as seams, both reused here. The recall probe returned this
build's brief row, scout A's row, TOOL-dDeclaredLoop-18's rows and TOOL-dWitnessedBar-12's `leg` rows
as the precedents; scout A's line numbers for `RULE_KEY_RE` and `check_rule_tags` are base-era, and
the symbols above replace them.

Recall terms used: `python tools/memory-recall/query.py "how are the role and field tag namespaces registered" --terms "role namespace field namespace READ_KEYS reads vocabulary stage keys tag extractor namespaces.toml rule tags"`
