# TOOL-dFurnishedOrders-18 — the work order selecting instruction units by `feature.*`, and its code-notes slot filled from the tag's bundle as `annotations.delivery` says

**Status:** CLOSED · rev-8 · 2026-12-23 · node d · Tier-2 · base 2193e25d · streams tooling · order 18 · advances TOOL-dFurnishedOrders-21

**Carries:** cl-dClosedLoop-0209@97727c41 whole

**Carries:** node:policy-key.annotations.delivery

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-reuse-scout-b.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-1-spec-stage-returns.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-18-deviation-181.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-18-deviation-181.md) | deviation | — |
| [2026-12-04-build-TOOL-dFurnishedOrders-18-deviation-612.md](../build/2026-12-04-build-TOOL-dFurnishedOrders-18-deviation-612.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-831.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-831.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-832.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-832.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-833.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-833.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-834.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-834.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-835.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-835.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-836.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-836.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-red-fix-23.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-red-fix-23.md) | red-fix | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-18-widen-34.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-18-widen-34.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-18-deviation-903.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-18-deviation-903.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-73-2-seen-red.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-73-2-seen-red.md) | log | TOOL-dFurnishedOrders-73 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-46 |
| [2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dFurnishedOrders-1-spec-brief.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-58 |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-18-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-18-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-18-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-18-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-18-landed-arm.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-18-landed-arm.md) | research | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-18-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-18-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-18-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-18-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-18-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-18-fold.md) | research | — |
| [2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-16 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

Orienting on one feature, `roles`, took about 42 calls and 734 KB read whole, and its bare name hit
44 code files of which 16 were real readers (night pass, point 4,
`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-night-pass.md:231-272`). The
design answers it by attaching instructions and notes to a feature's tag: "pulling a feature's tag
brings its instructions with its regions". This unit makes the work order select its instruction
units by `feature.*` once dLinkedLibrary arms that selector, and fills the order's code-notes slot from
the tag's bundle, delivered in the work order, on demand or not at all as `annotations.delivery` says.
The selector is armed and `load_sets.py` reads it; what is missing is the work order's side of it.

## 2. Scope (IN)

- **S1** — The feature part's own lines. `tools/playbook/load_sets.py#derive_load_set` already selects a
  unit whose `scope` carries a `feature.<name>` tag in its `features` argument, and the `derive` verb
  already takes `--feature <tag>`, repeated (PLAY-dOrderedCharter-11 S1). The part is armed:
  `tools/playbook/load_sets.py#check_selector_armed` finds the `feature` row of
  `tools/playbook/namespaces.toml`, whose `role` reads `selects` since TOOL-dLinkedLibrary-20 S1; this
  unit writes no namespace row. Over a registry with no such row the part selects nothing and reports
  `feature — unarmed — feature.*: no feature namespace is registered`, never empty and green. What the
  reader does not say is which units the part brought: the verb prints the tags of every part in one
  list, and a count per part, `feature — <n> unit(s)`. This unit adds to the report, after that count,
  one `feature · <unit tag> · <text>` line per unit the feature part adds, that is, one it selects and no
  earlier part of the same call picked, `<text>` the unit's `text` field (PLAY-dOrderedCharter-9 S1),
  each newline in it a space, since a registered unit's text may hold several lines. The
  list and the counts stay as they are, and a call with no `--feature` prints what it prints today.
  Observed by AC1.
- **S2** — The work order's feature units. `render_order_instructions(root, role, item, features)` in
  `tools/roles/handoff.py`, called by `tools/roles/handoff.py#render_handoff` for a work order cut with `--item`
  (TOOL-dBoundRoles-3 S1), makes one call where `features` is not empty, `role` the bare slot and the
  verb's reader the tag `role.<slot>`, as `tools/roles/roles_lib.py#check_load_set` spells it:
  `load_sets.py derive --root <root> --reader role.<role> --item <item> --feature <tag>`, `--feature`
  once per feature. A bare slot is no reader tag: it picks none of the role's units and reports its own
  name as an unregistered namespace. The script is found through
  `roles_lib.resolve_kit_dir("playbook", "load_sets.py", KIT_DIR)`. S2 reads the units from the lines
  opening `feature · ` alone, each split at its first two ` · `, and never from the tag list, which mixes
  every part's. A unit another part also selected is in that list and has no such line, so it is not
  rendered here. The units render in an `### instructions` block, as `instructions.slices`
  says: under `handed` one `- <unit tag> · <text>` line per unit, under `pointer` one
  `- <unit tag> · <command>` line, never the unit's text, the command the `show <unit tag>` one of
  `render_tag_command(root, kit, verb, tag)`. That function, minted here in `handoff.py`, spells
  `python <path> <verb> <tag>`, `<path>` being `gov_tag.py` in the kit directory `resolve_kit_dir` finds,
  relative to `root` where it sits inside it, since an adopter may install the kits under another prefix.
  The key is read through `tools/roles/roles_lib.py#read_slice_mode`, TOOL-dFurnishedOrders-8 S4's
  reader, which calls `read_policy_setting("instructions.slices", root, with_default=True)`
  (TOOL-dBoundRoles-21 S1) and holds the no-policy-kit fallback. The block renders through
  `render_slot("instructions", state, body)` (TOOL-dFurnishedOrders-4 S1), whose closed `ORDER_SLOTS`
  holds `instructions` already: `filled` when a unit is added, `searched-empty` when the
  feature part is armed and adds none, `not-installed: <why>` when it reports `unarmed`, the order
  carries no feature, no playbook kit resolves, or the call exits non-zero. Observed by AC2 and AC3.
- **S3** — The order's features. `features` is a keyword of `render_handoff` defaulting to the empty
  tuple, and `tools/roles/handoff.py#render_for_work_order` takes it with the same default and hands it to
  the destination's own render, so a work order the prompt writer frames holds the features its order
  carries. The `render` command passes none, since nothing maps an order to its feature tags at
  `e8a857f6c9`: `tools/roles/handoff.py` names no feature, and dLinkedLibrary's landed
  house index, `tools/codebase-map/house_index.py`, describes a whole tree and takes no item. It prints
  a `feature.<name>` tag only for a reuse entry, and this repository tracks no `*.reuse.toml`
  file, so here it prints none. A later reader that maps an item's seed to its features fills the argument, and
  no flag lets a caller type features in its place. With none, S2 renders `not-installed: no feature
  tags for this order; no reader maps an order to its features yet`. Observed by AC3.
- **S4** — The code notes from the bundle. `read_code_notes(root, features, delivery)` in `handoff.py`,
  `delivery` defaulting to `work-order` and read as S5 says, returns the `(rows, rest)` pair
  `tools/roles/roles_lib.py#render_code_notes_slot` (TOOL-dFurnishedOrders-11 S2)
  renders into `### code-notes` under its `CODE_NOTES_BYTES` cap, in place of the `(None, None)`
  `render_handoff` passes it today. For each feature in order it runs,
  on the `gov_tag.py` that `resolve_kit_dir` finds, PLAY-dOrderedCharter-25 S1 and S3's `bundle <tag> --inline --bytes
  2048`, each printed row one entry of `rows`: its `path:span` line with the `|` content lines under
  it. The line a bundle prints for a folded group, its directory, its row count and the
  `--under` flag that opens it (`tools/playbook/tag_bundle.py#derive_folds`), is an entry as well, since
  the bundle counts it among its printed rows. The section and count lines are no entry. `rest` is one
  string, as that renderer takes it, naming the query by tag, S2's `render_tag_command` with `bundle <tag>`
  per feature, where the rows past the cap are read
  (`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md:217-218`). The cut to
  the cap is unit 11's `derive_slot_cut`, whole rows only; this unit cuts nothing a second time. No
  feature, no `gov_tag.py` resolved or a bundle refusal returns `rows` as None, which that renderer
  reads `not-installed`; armed features whose bundles print no row return an empty list, read
  `searched-empty`. Observed by AC4.
- **S5** — `annotations.delivery`, read once per render through
  `tools/roles/roles_lib.py#read_slot_setting`, called with the key, `root`, `"work-order"` and the
  render's notes (TOOL-dFurnishedOrders-11 S7). It calls `read_policy_setting` with `with_default=True`
  (TOOL-dBoundRoles-21 S1), the catalogue-default form of TOOL-dBoundRoles-43 S21, so an unset key
  answers the default of its row in `tools/policy/catalogue.toml`, `work-order`. The literal
  `work-order` stays only for a None, no policy kit found, with one note naming the key. The value
  is `read_code_notes`'s third argument, so the rows and the queries are built in one place. Under
  `work-order` the block holds S4's rows. Under `on-demand` `rows` is one query line per feature, the same
  `bundle <tag>` command `rest` names, so the block hands the query by tag, runs no bundle and inlines
  nothing; with no feature `rows` is None there too. Under `off`
  `render_handoff` does not call `render_code_notes_slot` and the work order carries no
  `### code-notes` block. Observed by AC5.
- **S6** — The docs. `tools/roles/README.md`'s handoff section and `help/roles.md`'s "How a task
  reaches an agent" name the `### instructions` and `### code-notes` blocks, the three delivery values
  and that no reader hands an order its feature tags yet. Observed by AC6.

## 3. Non-goals (OUT)

- Registering the `feature` namespace and the `gov:feature` and `gov:note` annotations:
  dLinkedLibrary's. This unit reads the selector and builds none of them.
- The reader that maps an item's seed to its features. The landed house index is not one, and no unit
  of this build or of dLinkedLibrary specs it. This unit takes the features once a reader hands them.
- The bundle verb, its fold and its inline budget semantics: PLAY-dOrderedCharter-25. The load-set
  deriver, its selectors, the feature part among them, and its refusals: PLAY-dOrderedCharter-11.
- The code-notes slot's head, `render_code_notes_slot`, its 2 KB cap and `derive_slot_cut`:
  TOOL-dFurnishedOrders-11. This unit passes the slot its rows.
- The protocol slices under `### Method slices` and the key's catalogue row: TOOL-dFurnishedOrders-8.
  This unit reads the key for the feature units it adds.
- `annotations.lookup` and the read hook under `annotations.grammar: pushed-at-read`: dLinkedLibrary's.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-8` — `instructions.slices`, whose `handed` or `pointer` value decides how each feature-selected unit is rendered into the order; without it the block has no rendering rule
- **consumes-from** `TOOL-dFurnishedOrders-11` — `### code-notes`, the slot and its 2 KB cap, rendered by `render_code_notes_slot` from the rows S4 reads off the tag's bundle; without it the notes have no slot and no cap
- **consumes-from** `TOOL-dFurnishedOrders-4` — `render_slot`, the one renderer of the `### instructions` and `### code-notes` state lines
- **consumes-from** external — PLAY-dOrderedCharter-11 S1's `derive_load_set` and its `derive` verb; PLAY-dOrderedCharter-25 S1 and S3's `gov_tag.py bundle --inline --bytes`; PLAY-dOrderedCharter-19 S2's `namespaces.toml`; TOOL-dBoundRoles-3 S1's `--item`; TOOL-dBoundRoles-23 S1's `FRAME_SLOTS`
- **consumes-from** external — TOOL-dLinkedLibrary-20 S1, landed: `role = "selects"` on the `feature` row of `tools/playbook/namespaces.toml`, which arms the feature part S1 extends through `tools/playbook/load_sets.py#check_selector_armed`; dLinkedLibrary is this build's parent by E4
- **hands-off** external — a later reader, specced by no unit at `e8a857f6c9`: handing each order's feature tags to `render_handoff`, which arms S1 to S4 with no change here
- **hands-off** `TOOL-dFurnishedOrders-29` — the instructions slot and its readers, which unit 29 S26 holds once in `ORDER_SLOTS` and S24 bounds (ids 10, 57)

## 4. Design

### The flow

```
render_handoff --item <tag>
  features, a keyword, () by default               S3: nothing fills this yet
  render_order_instructions(root, role, item, features)
    no feature -> no call, not-installed
    load_sets.py derive --root <root> --reader role.<role> --item <item> --feature <t>...
      -> the lines "feature · <unit tag> · <text>" | "feature — unarmed — feature.*: <why>"
    -> ### instructions   slot instructions · filled | searched-empty | not-installed: <why>
  annotations.delivery
    off        -> no block
    else       -> read_code_notes(root, features, delivery) -> (rows, rest)
      work-order -> gov_tag.py bundle <t> --inline --bytes 2048    per feature, in order
      on-demand  -> rows = the queries, one render_tag_command(root, kit, "bundle", <t>) line per feature
    -> render_code_notes_slot(rows, rest)    unit 11: ### code-notes, cut by derive_slot_cut
    -> work-order and filled: the body in one handed fence | else: the body as it is
```

A bundle's rows are file content, and a backticked `blob:` or `record:` span in one of them would be
graded as an anchor of the order and refuse the render. So `tools/roles/handoff.py#render_handoff` puts
the body of a filled block, its cut line included, in one handed fence under `work-order`, where no line
of it is graded, as the problems slot does. The query lines of `on-demand` are the order's own text and
stay unfenced.

### The blocks

```
### instructions

slot instructions · not-installed: no feature tags for this order; no reader maps an order to its features yet

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot
```

Both sit in `## Task`, so the task-sha covers them. `### instructions` sits in TOOL-dBoundRoles-23's
`boundaries` slot, since a unit instructs. `tools/roles/handoff.py#FRAME_BLOCK_SLOTS` puts four blocks
there today, `### allowance`, `### script`, `### allow` and `### bug-classes`, in that order, and gains
the head. `render_handoff` appends the block right after `### bug-classes`, so it closes the slot:
`derive_frame` is a stable sort, and `adopt-roles.test.sh` pins `### bug-classes` as the block after
`### allow`. The order of an item's rendered headings is `tools/roles/render_agents.py#FRAME_ORDER`,
which gains `### instructions` between `### bug-classes` and `### framing:population`.
`### code-notes` sits where TOOL-dFurnishedOrders-11 places it. A feature-selected unit already in the
role's static block is not repeated: the derive call returns the item's set, and S2 renders only the
units its feature part adds. A unit scoped to both the item and a feature is left out by the same rule;
no unit is scoped to an `item.*` or a `feature.*` tag at `57accd137c`.

### One cap, one cut

Each bundle is asked for at most the slot's whole cap, so no single bundle can print more inline
content than the slot holds, and the bundle never cuts a range mid-content (PLAY-dOrderedCharter-25
S3). Across features the rows are concatenated in feature order and cut once, by unit 11's
`derive_slot_cut` inside `render_code_notes_slot`, which keeps whole rows and names `rest` on its cut
line. The cap is spelled once, as `CODE_NOTES_BYTES`; the literal `2048` on the bundle call reads it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `feature · <unit tag> · <text>` | report line of `derive_load_set`, printed by `load_sets.py derive` | none |
| `render_order_instructions`, `render_tag_command`, `read_code_notes` | functions in `handoff.py` | `py.function`, OK |
| `### instructions` | key of `FRAME_BLOCK_SLOTS` and member of `FRAME_ORDER`, a block head | none |

### Migration

None stored. A work order rendered before this unit carries neither block.

### Rollout

Live at landing; both blocks read `not-installed` until a reader hands an order its feature tags, and
arm with no change here when one does. The landed house index maps no order to a tag.

### Files touched (estimate)

- `tools/playbook/load_sets.py`
- `tools/playbook/adopt-playbook.sh`
- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `tools/roles/adopt-roles.test.sh`
- `help/roles.md`

### Alternatives rejected

- **A `--feature` render flag the driver types.** It has the driver type what a reader should derive,
  the `[derive]` rule's defect, and adds a public flag no clause names.
- **The order's features derived now from the tag index's `feature` rows whose sites meet the seed.**
  That is the relation from a seed to its features, a mechanism of its own, which the brief forbids
  building here.
- **A running budget split across features here.** It is a second cut beside unit 11's
  `derive_slot_cut`, two rules for one cap.

## 5. Production-readiness checklist

- security — no new write path; the bundle's content is the repository's own bytes, which the role
  could read anyway; the inline budget bounds what a render pulls.
- perf / scale — one `derive` subprocess and at most one `bundle` subprocess per feature per render,
  none until features exist.
- error / empty / loading states — `filled`, `searched-empty` and `not-installed: <why>` for both
  blocks; `off` renders no code-notes block by the owner's choice.
- observability — each state line names its reason; the absent policy kit prints one note line.
- risks — a feature-scoped unit that duplicates a static-block unit; S1 prints a line only for a unit
  the feature part adds, and S2 reads those lines alone.
- testing — the selection and the `unarmed` report are landed, so AC1 is red only on S1's line; AC2 to
  AC6 by fixtures of the renderer; the arms of §7 at the close, the landed feature and role plants
  repaired first, by one change to `build_plant_tree`.
- migration — none.
- user docs — `help/roles.md` names both blocks and the delivery values (S6).

## 6. Acceptance criteria

- **AC1** — When `python -c` calls `load_sets.derive_load_set` over a fixture registry holding a unit
  scoped `feature.roles`, with `features=("feature.roles",)`, the unit is selected and the report carries
  its `feature · <unit tag> · <text>` line once a planted `namespaces.toml` declares a `feature` row
  whose `role` is `selects`, and without that row the call does not select it and its report carries
  `unarmed — feature.*`. A second unit scoped `feature.roles` and `reader.every` is selected and has no
  such line. At `57accd137c` the function already selects the unit and reports `unarmed`, so S1's line is
  what this unit adds.
  Red when: an unregistered selector reads as an empty set, so "no feature units" passes green, or the
  report names no unit of the feature part, or names one another part also selects.
- **AC2** — When `python -c` calls `handoff.render_order_instructions` over the same fixture with
  `features=("feature.roles",)` and `instructions.slices` set to `pointer`, the returned block opens
  `### instructions`, reads `slot instructions · filled` and holds the unit as a pointer; with `handed`
  it holds the unit's text.
  Red when: the block hands the unit whole under `pointer`, or ignores the key.
  fixture: TOOL-dFurnishedOrders-8's slice rendering, built before this unit's pass in build order.
- **AC3** — When `python handoff.py render --role gov-builder --build tFix --unit TOOL-tFix-1 --item
  item.build.unit-pass --allowance <routed path> --input spec=<fixture spec> --stdout` runs in a scratch
  adopter, its `## Task` holds `### instructions` with `slot instructions · not-installed: ` saying
  no reader maps an order to its features yet, and `### code-notes` with
  `slot code-notes · not-installed: `. The item is of the product class and its
  role reads the spec, so the render refuses without `--allowance` or `--input spec=`.
  Red when: either block is absent or reads `searched-empty`, so a role reads "nothing applies" where
  nobody handed the order a feature.
- **AC4** — When `python -c` calls `handoff.read_code_notes` with two planted features whose
  `gov_tag.py bundle` fixture rows exceed 2048 bytes together, and passes its pair to
  `render_code_notes_slot`, the block reads `slot code-notes · filled`, holds whole rows of both
  features in feature order within 2048 bytes, and its cut line names the two `gov_tag.py bundle`
  queries; with no feature the pair renders `not-installed`.
  Red when: the rows are cut a second time here, or a row is split, so the slot hands half a range.
  fixture: PLAY-dOrderedCharter-25's `--fixture --plant` repository, built before this build run.
- **AC5** — When AC4's render runs under `annotations.delivery = "on-demand"`, the block holds one
  `gov_tag.py bundle` query line per feature and no inlined content; under `off` the work order carries
  no `### code-notes` head; under the default it inlines as AC4 says.
  Red when: `off` still delivers notes, or `on-demand` inlines them.
- **AC6** — When `grep -n 'code-notes' README.md` runs in `tools/roles/` and
  `grep -n 'annotations.delivery' help/roles.md` runs at the root, each names the block and the three
  delivery values.
  Red when: a role reads a block no page explains.

## 7. Gates

`playbook render selftest` · `playbook render wiring` · `govkit acceptance matrix` · `roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `policy fixtures` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `spawn-guard self-test` · `unattended-build self-test`

New arm: tools/playbook/load_sets.py · covers AC1 · the landed namespace plants, rows of `tools/playbook/adopt-playbook.sh`, are repaired once: `build_plant_tree` appends a plant's row to the shipped registry, whose `role`, `item` and `feature` rows all select by now, so it leaves those three out of every plant tree before it appends. Today `feature-registered`, `role-registered` and `required-away` exit 1 on a namespace registered twice, the `--checks refuse` row of `required-away` with no `--budgets-enforce` passing on that wrong refusal; `feature-unregistered` and `role-unregistered` select the unit they expect left out, and `role-unregistered` reads `item — none named`. Repaired, each row meets what it already wants: `feature-registered` selects `unit.roles` and `feature-unregistered` prints `feature — unarmed — feature.*`; `role-registered` lists `unit.builder` and not `unit.skeptic`; `role-unregistered` prints `role — unarmed — role.*` and `item — unarmed`, the one row the `item` row moves; `required-away` refuses naming `unit.needed` with no prompt file written, prints `Missing required unit: unit.needed` under `warn` and the `**Load gaps:**` line under `record`. No other plant's verdict moves: the `role-unregistered` rows under `--code-budget` and the `charter-over`, `role-block-over` and `code-*` rows pass before and after. For S1's line the feature plants' `unit.roles` gains a text and a second unit is scoped `feature.roles` and `reader.every`, and a new `feature-registered` row wants the line for `unit.roles` and none for the second, staged by a report with no such line and by one that prints it for both units · none
New arm: tools/roles/render_agents.py · covers AC3 · arm 25, moved: `FRAME_ORDER` holds `### instructions` after `### bug-classes`, staged by a render that appends no such block · none
New arm: tools/roles/adopt-roles.test.sh · covers AC3 AC4 AC5 · a work order cut with no features, and the notes read over planted bundles under each delivery value, staged by a reader that splits a row at the cap and by `off` still rendering the block · none

## 8. Open questions

- **F1 — Where does a work order's feature list come from before a reader hands one?** Options:
  (a) nowhere: the `render` command passes none and both blocks read `not-installed`, a later reader
  filling the argument at its landing; (b) derived now from the tag index's `feature` rows whose
  sites meet the item's seed; (c) a `--feature` render flag. (b) builds the relation from a seed to its
  features, a mechanism the packet's Non-goals keep out; (c) has a caller type what the design
  derives and adds a public surface no clause names, veto 2. RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, the clause's own "once dLinkedLibrary arms that selector". widens: none · relaxes: none.
  Re-cited 2026-12-22: the fork named dLinkedLibrary's house index as that reader; the index landed
  and maps no order to a feature tag, so the reader is unassigned and (a) stands.
- **F2 — Who arms `feature.*`, dLinkedLibrary or dTotalRecall?** The night pass says dTotalRecall
  registers the namespace (night-pass.md:268-269) and PLAY-dOrderedCharter-25 §3 repeats it; the
  clause says dLinkedLibrary. RESOLVED (agent, 2026-10-26, delegated): the clause, rung 1; S1 keys on
  the registry row, not on its author, so either build's landing arms it. widens: none · relaxes: none.
  Re-cited 2026-12-22: the landed `feature` row reads `role = "selects"`, set by TOOL-dLinkedLibrary-20
  S1 and read by `tools/playbook/load_sets.py#check_selector_armed`; dLinkedLibrary
  is this build's parent by the owner's edge E4, so S1 consumes that row and builds none.
- **F3 — Where do feature-selected units render?** J4's eight block heads
  hold no instruction slot. Options: (a) a ninth point, `instructions`,
  in `ORDER_SLOTS`, rendered by `render_slot` in the frame's `boundaries` slot; (b) inside the
  role's static block through `render_static_block`; (c) appended to the charter rule blocks. (b) is
  per role and cannot vary by item; (c) gives one block two sources and no state line. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3, the way TOOL-dFurnishedOrders-11 S6 widens the same renderer's
  state set; the point is named to the main loop as an addition to J4's list. widens: none ·
  relaxes: none. Re-cited 2026-12-22: TOOL-dFurnishedOrders-4 S1 landed `ORDER_SLOTS` with
  `instructions` in it, so this unit adds no member.
- **F4 — What does `off` render?** Options: (a) no block, the owner's "not at all"; (b) a
  `not-installed` line naming the key. (b) calls a chosen policy an absent component.
  TOOL-dFurnishedOrders-11 S2 puts the block "in every work order"; the clause's `off` narrows that.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 1, v2:1357's values read as the clause words them;
  the disagreement with unit 11's sentence is named to the main loop. widens: none · relaxes: none
- **F5 — The parents this unit calls.** PLAY-dOrderedCharter-11, -19 and -25, TOOL-dBoundRoles-3 and
  -23 are specced and unbuilt at base `2193e25d`. RESOLVED (agent, 2026-10-26, delegated): the build
  run re-grounds on each section and stops the unit if one is still absent then, rung 1, the brief's
  rule for every deferred parent. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 18, the brief's J4, J15 and J19, scout
  B's row for cl-0209, night-pass.md:231-272, systems.md:200-220 and :325-370, PLAY-dOrderedCharter-11
  and -25, and `tools/roles/handoff.py` at base `2193e25d`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-29, promoted from the round-1 spec audit (`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-28 · §2 S2 · S5 · re-grounded on dBoundRoles at `ac8ab8d5f`, by the cross-check record
  `build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`, row 77: `annotations.delivery`
  is read with `with_default=True` (TOOL-dBoundRoles-21 S1, TOOL-dBoundRoles-43 S21), the literal
  `work-order` kept only for the no-policy-kit None; S2's `instructions.slices` call takes the same form,
  matching TOOL-dFurnishedOrders-8 S4 at its rev-3 (row 35); nothing else moved.
- rev-4 · 2026-12-03 · §2 S2 · §4 · §7 · §10 · `render_handoff` cited by symbol, `### instructions` placed in the `boundaries` slot beside `### allowance`, the slot's one block as built, and the leg line gains `spawn-guard self-test` and `unattended-build self-test`, legs whose guard a Files touched path trips, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows 43, 44.
- rev-5 · 2026-12-04 · §2 S1, §3 Edges, §8 F2 · the `feature` row's `role = "selects"` is consumed from TOOL-dLinkedLibrary-20 S1 of the parent dLinkedLibrary, read by `tools/playbook/load_sets.py#check_selector_armed`, by a consumes-from external edge, the hands-off keeping only the order's feature tags, by the record 2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges and deviation `2026-12-04-build-TOOL-dFurnishedOrders-18-deviation-612`, rows 11.
- rev-6 · 2026-12-22 · §2 S3 S6, §3 Non-goals and Edges, §4 The flow, The blocks, Rollout and Alternatives rejected, §6 AC3, §8 F1 · corrected against the code at `e8a857f6c9`: the landed house index maps no order to a feature tag and nothing else does, so the stand-in line's reason is that no reader maps an order to its features yet; no fork's decision moved; by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-11-landed-index.
- rev-7 · 2026-12-22 · §1, §2 S1 S2 S4 S5, §3 Non-goals and Edges, §4 The flow, The blocks, Inventory and Files touched, §5, §6 AC1 AC3, §7, §8 F2 F3, §10 · corrected against the code at `57accd137c`: the `feature` row selects, `derive_load_set` and `--feature` are landed and S1 adds only the feature part's own lines, S2 passes `role.<slot>` and reads those lines, `ORDER_SLOTS` holds `instructions`, `### instructions` closes a `boundaries` slot of four blocks and joins `FRAME_ORDER`, the slot and policy readers are cited by symbol, and the landed feature, role and `required-away` plants, red on the shipped registry's selecting rows, are repaired by one change to `build_plant_tree`; no fork's decision moved; by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-18-landed-arm.
- rev-8 · 2026-12-23 · §2 S2 S3 S4 S5, §4 The flow and Inventory, §6 AC3, §8 F1 option (a)'s wording, §10 · folds the deviation records of the built unit, read at `f64c917c92`: `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-831`, `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-832`, `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-833`, `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-834`, `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-835` and `2026-12-23-build-TOOL-dFurnishedOrders-18-deviation-836`; no fork's decision moved; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-18-fold.

## 10. Reuse audit

The seams extended: PLAY-dOrderedCharter-11's `derive_load_set`, whose landed feature part selects by
tag, reports an unregistered selector `unarmed` and gains one report line per unit it adds;
PLAY-dOrderedCharter-25's `bundle`
verb, whose `--inline --bytes` bounds each bundle by the slot's cap; TOOL-dFurnishedOrders-11's
`render_code_notes_slot` and `derive_slot_cut`, which render and cut the rows this unit reads, so the
cap has one cut, and its `read_slot_setting`; TOOL-dFurnishedOrders-8's `read_slice_mode`;
TOOL-dFurnishedOrders-4's `render_slot`, whose `ORDER_SLOTS` holds the point; `render_handoff`'s blocks list
(`tools/roles/handoff.py#render_handoff`) and `roles_lib.resolve_kit_dir`, the roles kit's one route to a
sibling kit. `python tools/codebase-map/reuse_lookup.py "select instruction units for a work order by a
feature tag and fill a notes slot from a bundle"` ranked only stem matches (`note`, `units`,
`check_rule_tags`, `derive_int_slots`), none of them a selector or a notes reader; at `57accd137c`
nothing in the roles kit asks for a feature's units or reads a bundle, so the three functions in
`handoff.py` are new around the parents' verbs. Scout B's row agrees with source: `annotations.delivery` exists only as its catalogue row
in `tools/policy/catalogue.toml`. The recall probe returned the brief's and scout B's rows,
PLAY-dOrderedCharter-25's H1 and v2:1760; none disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "how are a work order's code notes and
feature-scoped instructions delivered" --terms "feature selector instruction units load set code-notes
bundle annotations.delivery gov:note tag"`
