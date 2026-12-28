# TOOL-dIndexedDesign-20 — two-level re-entry: `design.input`'s pin, `design.reentry`'s additive-versus-breaking diff record, and the re-design inventory

**Status:** CLOSED · rev-7 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 9 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0390@a096f77c part 2/2
**Carries:** node:item.design.input
**Carries:** node:item.design.reentry
**Carries:** node:item.design.inventory
**Carries:** node:policy-key.design.reentry
**Carries:** node:record-kind.diff
**Carries:** node:record-kind.inventory

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-10-28-build-TOOL-dIndexedDesign-20-deviation-201.md](../build/2026-10-28-build-TOOL-dIndexedDesign-20-deviation-201.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-20-deviation-202.md](../build/2026-10-28-build-TOOL-dIndexedDesign-20-deviation-202.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-20-deviation-203.md](../build/2026-11-05-build-TOOL-dIndexedDesign-20-deviation-203.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-20-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-610.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-610.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-611.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-611.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-612.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-612.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-613.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-613.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-614.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-614.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-615.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-615.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-616.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-616.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-617.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-617.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-618.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-618.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-20-deviation-619.md](../build/2026-12-27-build-TOOL-dIndexedDesign-20-deviation-619.md) | deviation | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-20-1-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-20-1-spec-writer.md) | journal | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-20-1-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-1-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-20-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-20-fold.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-20-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-20-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-20-2-spec-writer.md) | log | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

gap-flow-01 (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`, Register)
says a change that breaks a feature cannot be told from one that touches a unit, so re-design has no
granularity but the unit; gap-flow-25, in the same register, says a revised plan has no re-design inventory of
completed work. The owner settled two-level re-entry as a policy, `design.reentry` (flow FL-D2, FL-D5,
`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-flow.md`, "Forks asked" and "Follow-ups
asked" under Design), and that an additive interface change stays at the unit while a breaking one re-designs
the feature (FL-B4, "Settled for Build" there), by a structural diff of the interfaces each feature design
declares ("Settled after the follow-ups" there; v2 P17,
`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md`).

This unit carries cl-dClosedLoop-0390 in part 2 of 2: the items `design.input`, `design.reentry` and
`design.inventory` of flow-steps
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md`, `[design]`), the
`diff` and `inventory` record kinds, and `design.reentry` read through I3. Part 1, the feature level
itself and fork resolution by `design.forks`, is TOOL-dIndexedDesign-8 (its §8 F1); this unit reads that
unit's feature design records and adds no second grammar for them.

## 2. Scope (IN)

Landed, and called here, not built: the record-kind factory
`tools/memory-tree/record_kinds.py#add_record_kind`, the `new` verb appending a `fields` row to
`tools/memory-tree/record-kinds.toml` and re-rendering the kind region of
`tools/memory-tree/HYGIENE.template.md`, with `--home`, `--layer`, `--lifecycle`, `--purpose` and `--reader` or
`--readers-none` each required; the `[[item]]`, `[[transition]]` and `[[stand-in]]` rows of
`tools/loop/loop.toml`. Sibling units this unit calls and does not build: `read_feature_designs`, the
`feature-design` kind, `--decompose-fixture` and the `unarmed` key admitted on an untyped row
(TOOL-dIndexedDesign-8 S1, S2, S10, S14); `read_spec_section` (TOOL-dIndexedDesign-9, I1);
`read_design_policy` (TOOL-dIndexedDesign-16, I3); the table `WITNESS_READERS` of
`tools/loop/witness_readers.py` (unit 1 S7, at order 4).

Shared files the build run sequences, in order 8 then 9: `tools/loop/loop.toml`, where
TOOL-dIndexedDesign-8 S11 arms `item.design.decompose`'s row, TOOL-dIndexedDesign-13 S6 adds an
`upstream` entry to that same row and S10 below edits three other rows; `tools/memory-tree/design_lib.py`,
whose feature reader S1 widens after TOOL-dIndexedDesign-8 lands it;
`tools/memory-tree/record-kinds.toml`, which units 8, 13 and this one each append to; and
`tools/memory-tree/BUILD-METHOD.template.md` M2, where TOOL-dIndexedDesign-8 S12 and S12 below each add a
clause.

- **S1** — The feature reader at a revision. `read_feature_designs(root, slug, rev=None, held=None)` gains
  `rev` as its third argument, ahead of TOOL-dIndexedDesign-8's `held`, the records already read, which every
  caller passes by keyword. With `rev` absent it reads the working tree as TOOL-dIndexedDesign-8 S2 states; set,
  it reads through `read_kind_records_at(root, kind, slug, rev)`, which lists the build at that commit by
  `git ls-tree -r --name-only` through `tools/memory-tree/tree_lib.py#read_git_output`, reads every record
  `tree_lib.record_paths` selects there, not the home names alone, through
  `tools/memory-tree/tree_lib.py#read_blobs_at`, and keeps one whose first `**Serves:**` line, by
  `tree_lib.BIND_RE` over the first `BIND_HEAD_LINES` unfenced lines, names kind `feature-design`. Both
  bindings parse a record through one function, `parse_feature_design(text, path)`, split out of the S2
  reader the way `tools/memory-tree/gen_build_index.py#parse_spec_text` was split from `parse_spec`.
  A `feature-design` record not at its home name `build/<date>-build-<unit id>-feature-<seg>.md` is a
  refusal at either binding, so the two hold one population: a reader of home names alone would never see the
  misnamed record, and its feature would read as added. Observed by AC1 and AC2.
- **S2** — The interface diff, `derive_interface_changes(base, head)` in `design_lib.py`, over two values
  of S1: per feature, one change per declared `Interface` element that differs, keyed by the
  interface's name, each classified `additive` or `breaking` from §4's direction table alone, each with
  the units it touches by that table and, for a `breaking` change, the units the base declaration names
  on that interface. `Units` and `Boundary` are read and never classified. The name being the key,
  `parse_feature_design` refuses a second interface of one name in a design, at both bindings, since the diff
  would drop one of the two in silence. Observed by AC1 and AC2.
- **S3** — The re-entry level, `derive_reentry_level(changes, values, flags)`: a feature re-enters at
  `feature` when any value of `values` holds by §4's trigger table, and at `unit` otherwise; the route is
  `item.design.decompose` for `feature` and `item.design.unit-spec` for `unit` (flow-steps `[design]`).
  `values` is read once per run by the literal call `read_design_policy("design.reentry", root)` (I3),
  a list; `flags` are the CLI's `--flag` values, admitted only for `review-cross-unit-flaw` and
  `planner-or-owner-flag`. Observed by AC3 and AC4.
- **S4** — The diff record, kind `diff`, tag `record.diff`, registered by `python record_kinds.py new
  diff --tag record.diff --writer "design_lib.py --reentry --write" --check "memory hygiene" --layer
  layer.memory --home "memory/builds/*/build/*-diff-[0-9]*.md" --lifecycle append-only --readers-none "no
  work-order read key hands a diff record; the loop reads its printed route" --field
  Feature --field Base --field Head --field Change --field Affected --field Triggers --field Level
  --field Route --purpose "a feature's interface changes between two revisions, each additive or
  breaking, and the re-entry level they derive"` (I15), the purpose within `PURPOSE_BYTES`, 120 bytes (PINNED
  there), schema `{ form = "fields" }` from the `--field` flags. No diff record is tracked at landing, so the
  row carries
  `unarmed = "no diff record yet; design_lib.py --reentry --write arms it"`, set by hand since `new` writes
  none: the registry check reds an empty `fields` home without it, and admits it on an untyped row from
  TOOL-dIndexedDesign-8 S14 on. TOOL-dIndexedDesign-34 types the kind and re-points the row.
  Home `memory/builds/<slug>/build/<date>-build-<unit id>-diff-<n>.md`, `<unit id>`
  the feature's first unit in its `Units` order at head, or at base for a feature head no longer
  declares, and `<n>` the next number free for that unit; bound `**Serves:** diff <every unit the
  feature declares at base or head>`; fields as §4's example spells them, one `Change` line per change. The
  writer spells a `**Caused-by:**` line, naming that first unit, under the record's `**Serves:**` line, and S11's
  plants spell one under each of theirs, so `record_causes.py --check` is owed no census marker. Observed by AC5
  and AC9.
- **S5** — The re-entry CLI, `python design_lib.py --reentry <slug> --base <rev> [--head <rev>] [--flag
  <value>]... [--write]`, `--head` defaulting to `HEAD`: one line per change, `design-lib: reentry
  <feature> · <element> · <field> <op> · <class>`, two per feature, `design-lib: reentry <feature> ·
  affected <unit ids or none>`, the value of the diff record's `Affected` field, and then `design-lib: reentry
  <feature> · level <unit|feature> · triggers <values or none> · route <item>`, and one population line naming the
  features read at each side and what the diff does not check. `--write` writes S4's record per changed
  feature. Exit 0 when every feature is classified; 1 on a usage error, a `--flag` S3 does not admit, or a
  slug neither commit holds a build for, which would else read as a build that classified nothing;
  2 on a record S1 or S2 refuses, a revision naming no commit, or a key S3 cannot resolve. Observed by AC1 to
  AC5.
- **S6** — The input pin, `python design_lib.py --input <slug> --kind <kind> <path> [--at <rev>]`,
  `--at` defaulting to `HEAD`. The kinds and their routes are `item.design.input`'s `outcomes` and
  `routes` in `tools/loop/loop.toml`, six today, `plan-record`, `amendment`, `plan-revision`, `patch`,
  `finding` and `playbook-run`, read with `tomllib` by `read_input_kinds(root)` through
  `resolve_kit_dir("loop", "loop.toml", <start>)`, the kit's inline copy
  `tools/memory-tree/backlog.py#resolve_kit_dir`, imported at the call as `build_records.py` imports it, so no
  second list of kinds exists. `<start>` is this kit's place under `root`, `tree_lib.kit_rel()` joined to it:
  the running kit's own directory in an install, and the fixture's own loop row in AC6's plant. It prints
  `design-lib: input <slug> · <kind> · <path>@<sha8> · route <item>`, `<sha8>` the commit `--at`
  names. Exit 0; 1 on a kind the row's outcomes do not hold, naming them, or a path the revision does
  not hold; 2 on no loop kit or no `item.design.input` row. Observed by AC6.
- **S7** — The inventory record, kind `inventory`, tag `record.inventory`, registered by `python
  record_kinds.py new inventory --tag record.inventory --writer hand --check "memory hygiene" --layer
  layer.memory --home "memory/builds/*/build/*-inventory-[0-9]*.md" --lifecycle append-only --readers-none "no
  work-order read key hands an inventory; gen_build_index.py --inventory joins it" --field
  Input --field Of --field Verdict --purpose "a revised plan's verdict on each built unit, pinned to
  the input that revised it"`, schema `{ form = "fields" }`, with, set by hand as S4's is,
  `unarmed = "no inventory record yet; the architect's first one arms it"`. The home's `[0-9]` keeps out the
  one tracked file a bare glob names, `2026-09-07-build-TOOL-aQuenchedHarness-6-arm-inventory-check-line-length.md`,
  which holds none of these fields. Home
  `memory/builds/<slug>/build/<date>-build-<unit id>-inventory-<n>.md`, `<unit id>` the first id its
  `Verdict` lines name; bound `**Serves:** inventory <each unit id a Verdict line names>`; fields
  `- **Input:** <path>@<sha8>`, the pin S6 printed; one `- **Of:** <slug> @ <rev>` per build whose built
  units it rules on (the revised build itself, a superseded build at its kept branch's tip, or a
  withdrawn parent under `deps.on-parent-withdrawn = "adopt-parent-work"`); one `- **Verdict:** <unit
  id> · <verdict> · <reason>` per built unit, `<verdict>` one of §4's three verdict forms. Observed by
  AC7 and AC9.
- **S8** — The inventory join, `check_inventory(root, conf, slug)` in `gen_build_index.py` and its mode
  `python gen_build_index.py --inventory <slug>`: for each `inventory` record of the build, selected by its
  `tree_lib.read_bindings` binding, and each `Of` line, the units whose spec reads `CLOSED` at `<rev>`, read by
  `tools/memory-tree/gen_build_index.py#read_tree_paths`,
  `tools/memory-tree/gen_build_index.py#read_blobs_at_rev` and `parse_spec_text`. Findings, each naming the
  record, the unit
  and the token: a `CLOSED` unit with no `Verdict`; a unit with two; a `Verdict` for a unit not
  `CLOSED` there; a verdict outside §4's forms or an empty reason; an amending unit that is not a unit
  of `<slug>` or is the built unit itself, or whose spec's `section.goal` and `section.scope` bodies,
  read through `design_lib.read_spec_section`, name the built unit's id in backticks in neither; a
  record with no `Of` or no `Input`. One population line names the records, builds and units graded and
  what the join does not check. Exit 1 on a finding, 0 on none, and 2, naming the record, on what it
  could not grade: a record bound `inventory` that the bindings reader does not admit, which is each one until
  TOOL-dIndexedDesign-34 types the kind; an `Of` line of another shape; an `Of` revision naming no commit; an
  `Of` build with no spec at its revision; or a record it cannot read. Each would else print a clean verdict over
  nothing graded. Observed by AC7 and AC8.
- **S9** — The key. The `design.reentry` row of `tools/policy/catalogue.toml`, owner dIndexedDesign,
  gains `summary` and the `usage` line `design.reentry = ["interface-change", "planner-or-owner-flag"]`,
  its allowed set, `empty = "never"` and default unchanged; the name leaves
  `tools/policy/unsummarised-keys.txt` through `python policy.py lists --write`; no second row is
  added. `help/reference/policy.md`, the catalogue's render, then documents the key, and its row leaves the
  shrink-only `memory/project/docs-undocumented.txt`. Observed by AC4 and AC10.
- **S10** — The items name their programs, and `item.design.reentry` goes live. Of the three it alone holds a
  `[[stand-in]]` row, since those rows stand for the transition tables' items and row F6 names it. That row
  leaves `tools/loop/loop.toml` in the landing that adds the item's entry to `WITNESS_READERS`, as
  unit 1 S7 requires (§8 F6): a reader answering `held` where the build holds a record bound
  `diff`, its `inputs` the last commit that changed each such record. The `by` of the three rows' `witness`
  names `design_lib.py --input`, `design_lib.py --reentry` and `gen_build_index.py --inventory`. The
  `returns` of the second moves from `record-kind.interface-diff`, a kind no registry row declares, to
  `record-kind.diff@1`, and the third, a role item that declares none, gains
  `returns = "record-kind.inventory@1"`, as `item.adopt.decisions` declares its own beside its role's: the
  versioned form TOOL-dDeclaredLoop-24 §4 "Records at a version" gives `returns`. Their
  `[[record-version]]` rows in `tools/loop/loop.toml` hash the per-kind table rows
  `TOOL-dIndexedDesign-34` S1 adds, so they land in that unit's pass (its S3), not here:
  `tools/loop/loop_items.py#check_record_versions` refuses a row naming no typed kind, and asks for one only of
  a `returns` whose kind is typed, so the `@1` stands unpinned between the two passes. This pass adds one row TOOL-dIndexedDesign-15 left missing,
  for the typed kind `record-kind.stream-plan` its `item.design.streams` returns, which that check refused
  without. `tools/loop/README.md` names the armed items. The three items' needs stay as
  transcribed, and so do the outcomes and routes of every row but `item.design.reentry`'s, which are S13's.
  Observed by AC9.
- **S11** — The plants. TOOL-dIndexedDesign-8's `--decompose-fixture <dir> --plant <case>` gains the
  cases of §6: `reentry-additive`, `reentry-consumer`, `reentry-breaking`, `input`, `inventory`,
  `inventory-missing`, `inventory-unbuilt`, `inventory-amender` and `inventory-of`, each a scratch
  repository whose base and head are two commits, so one fixture writer serves both units. Observed by
  AC1 to AC8.
- **S12** — The prose. `tools/memory-tree/BUILD-METHOD.template.md` M2's Act paragraph gains, after "each owes
  a recorded amendment", the clause ", a revised plan a re-design inventory; a `design.reentry` diff sets its
  level", 78 bytes (PINNED by count), "re-design inventory" written unbroken on one line. It takes the room of
  M1's raise-history sentence "The 2026-08-25 raise cleared a two-line breach; a trim was offered and
  declined.", 81 bytes with its trailing space (PINNED by count), so the render grows by no byte: units 36, 8
  and 46 spend what the owner's size row leaves (§8 F7). `memory/guides/BUILD-METHOD.md` re-renders. The rule at length,
  the two verbs, the inventory joined by `gen_build_index.py --inventory`, and additive staying at the unit
  while a breaking change or a held trigger re-designs the feature, goes in `tools/memory-tree/README.md`
  beside `design_lib.py`'s verbs. Observed by AC11.
- **S13** — Row F6 reads the feature level. At HEAD `04fefcde5c` `item.design.reentry`'s row in
  `tools/loop/loop.toml` declares the outcomes `additive` and `breaking`, routed to
  `item.design.unit-spec` and `item.design.decompose`, and the feature transition F6 fires on `breaking`
  alone, so S3's `feature` level from a held trigger with no breaking change moves no feature. The
  row's outcomes become S3's two levels, `unit` and `feature`, routed to those two items as today, and
  F6's `outcome` becomes `feature`, its witness the diff record naming the level;
  `tools/loop/loop_table.py#check_transition_tables` holds F6's outcome inside the item's set. S5's
  level line names the outcome the mover records. S11 gains the plant `reentry-held`.
  `KIT_LOOP_VERSION` stays as it is, since a version line is the lander's to mint. The build run
  closes ask TOOL-dIndexedDesign-29 in `memory/builds/dIndexedDesign/BACKLOG.md` when this unit lands. Observed by AC12.

## 3. Non-goals (OUT)

- Part 1 of the clause: the feature design record, the roster kind, fork records and `design.forks`
  (TOOL-dIndexedDesign-8).
- Classifying a change to `Units` or `Boundary`: neither is an interface, and a unit joining or leaving
  a feature is `design.decompose`'s act, which the inventory records.
- Deciding the two judgment triggers: whether a review names a cross-unit flaw, or the planner or owner
  flags a feature, is the caller's, passed as `--flag`.
- Writing the inventory: its writer is the architect (`hand`), as flow-steps `[design]` names the actor.
- Running the loop: routing from a printed route to the next item, and the transition rows, are
  dDeclaredLoop's (TOOL-dDeclaredLoop-12, -13).
- Pinning a kept branch's tip: the caller names the revision on the `Of` line; this unit reads it.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-8` — `read_feature_designs`, the `Interface` fields S2 diffs, the `--decompose-fixture` writer S11 extends and S14's `unarmed` key on an untyped row, which S4 and S7 write; without them there is no declaration to diff
- **consumes-from** `TOOL-dIndexedDesign-9` — `read_spec_section`, the reader S8's amender test reads `section.goal` and `section.scope` through
- **consumes-from** `TOOL-dIndexedDesign-16` — `read_design_policy`, I3, the one reader S3 calls for `design.reentry`; without it the level has no trigger set
- **consumes-from** `TOOL-dIndexedDesign-1` — S7's `WITNESS_READERS`, for S10
- **consumes-from** external — `tools/memory-tree/record_kinds.py#add_record_kind` (S4, S7), with its column flags; `tools/loop/loop.toml`'s item, stand-in and transition rows, and the versioned `returns` `tools/loop/loop_items.py#check_record_versions` reads (S10, S13); each landed
- **hands-off** `TOOL-dIndexedDesign-34` — the `diff` and `inventory` kinds of S4 and S7, which that unit makes typed, and the diff record's name, which it takes from the factory (report id 21, HIGH); and S10's `@1` versions, whose `[[record-version]]` rows that unit's S3 adds over its S1 table rows
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 10 and 48, each a scope item of that batch unit
- **hands-off** `TOOL-dIndexedDesign-43` — S7's inventory grammar, one `Of` line per build and one `Verdict` line per built unit, and S4's one `Change` line per change, which that unit's repeatable set admits (id 13)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- No reader of a feature design exists, and TOOL-dIndexedDesign-8 S2 states "TOOL-dIndexedDesign-20's
  structural diff reads these fields and no other".
- `design.reentry` has its row in `tools/policy/catalogue.toml` and no reader, and
  `tools/policy/unsummarised-keys.txt` lists it; the presets of `tools/policy/presets.toml` set it, one with
  `two-plus-units`. `policy.py get design.reentry` prints the three default members one per line and exits 0,
  and `[]` is refused for a set whose row says `empty = "never"` ("[] is refused: this set is never empty").
- The house reads a pinned tree as bytes through one batch, `tree_lib.read_blobs_at`, and parses a
  record's text apart from its file (`tools/memory-tree/gen_build_index.py#parse_spec_text`).
- The feature transition F6 re-enters on `item.design.reentry` with outcome `breaking`, and the unit
  transition U5 on `item.test.attribute` with `spec-wrong` (`tools/loop/loop.toml`).
- `item.design.input` and `item.design.inventory` hold no `[[stand-in]]` row and never did.
- The only re-design prose is M2's AMEND act (`memory/guides/BUILD-METHOD.md`).
- That render is 31612 bytes (PINNED at `04fefcde5c`) of its owner-reserved row in
  `tools/template-size-limits.txt`.

### The direction table

A change to a declared interface, keyed by its name, is classified from this table alone, the rule
PLAY-dOrderedCharter-36 S5 states for its rows (direction declared per field, class derived from the
declaration); a name present at one side only is an interface added or removed, so a rename reads as
both.

| Field | Operation | Class | Units it touches |
|---|---|---|---|
| interface | added | `additive` | its producer and consumers at head |
| interface | removed | `breaking` | its producer and consumers at base |
| `producer` | changed | `breaking` | the old and the new producer |
| `contract` | changed | `breaking` | its producer and consumers |
| `consumers` | a consumer added | `additive` | that consumer |
| `consumers` | a consumer removed | `breaking` | that consumer |

### The trigger table

| `design.reentry` value | Holds for a feature when |
|---|---|
| `interface-change` | any of its changes is `breaking` |
| `two-plus-units` | its changes touch two or more distinct units |
| `review-cross-unit-flaw` | `--flag review-cross-unit-flaw` is given |
| `planner-or-owner-flag` | `--flag planner-or-owner-flag` is given |

Under the default set an additive change stays at the unit and a breaking one re-designs the feature,
FL-B4's settlement; a set without `interface-change` lets the owner keep a breaking change at the unit
(§8 F1).

### A diff record

```markdown
# TOOL-tFix-1 diff 1 — feature.record-door

**Serves:** diff TOOL-tFix-1 TOOL-tFix-2
**Caused-by:** TOOL-tFix-1

- **Feature:** feature.record-door
- **Base:** 1a2b3c4d
- **Head:** 5e6f7a8b
- **Change:** record door · contract changed · breaking
- **Affected:** TOOL-tFix-1 TOOL-tFix-2
- **Triggers:** interface-change two-plus-units
- **Level:** feature
- **Route:** item.design.decompose
```

### The inventory verdicts

| Verdict form | Means |
|---|---|
| `kept` | the built unit stands as built |
| `amended <unit id>` | a new unit of the revised build changes it, its spec naming the built unit |
| `retired` | the built unit's work is withdrawn; a new unit owes any code change |

A built unit is never revised in place (v2 P19); every verdict carries its reason.

### What it does not check

Whether a contract change is truly breaking in meaning (a re-spelled token reads `breaking`); a change
to an interface nobody declared; whether a `--flag` was warranted; whether an inventory's verdicts are
the right ones; an `Of` line the architect left out; and a hand-edited diff record, which re-running
`--reentry` over its `Base` and `Head` would print differently.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `parse_feature_design`, `read_kind_records_at`, `derive_interface_changes`, `derive_reentry_level`, `read_input_kinds` | functions in `design_lib.py` | `py.function`, satisfied |
| `InterfaceChange` | the one type, in `design_lib.py` | `py.type`, satisfied |
| `check_inventory` | function in `gen_build_index.py` | `py.function`, satisfied |
| `--reentry`, `--base`, `--head`, `--flag`, `--write`, `--input`, `--kind`, `--at` | flags of `design_lib.py` | none |
| `--inventory` | flag of `gen_build_index.py` | none |
| the `item.design.reentry` reader | function in `tools/loop/witness_readers.py`, S10 | `py.function`, satisfied |
| `unit`, `feature` | outcomes of `item.design.reentry`, S13 | none |
| `reentry-held` | `--decompose-fixture` plant, S13 | none |
| `diff`, `inventory` | record kinds, rows of `record-kinds.toml` | none |
| `Feature`, `Base`, `Head`, `Change`, `Affected`, `Triggers`, `Level`, `Route`, `Input`, `Of`, `Verdict` | record fields | none |

Every other function the pass mints was asked under `py.function` too, and satisfies it. The flags have no cell to
ask: the lexicon declares no command-line surface.

### Migration

None: no feature design, diff or inventory record exists at base.

### Rollout

Live at landing; `item.design.reentry`'s stand-in leaves in the commit its reader entry lands in.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S1, S2, S3, S5, S6, S11
- `tools/memory-tree/gen_build_index.py`: S8 and the arms of §7
- `tools/memory-tree/record-kinds.toml`: S4, S7, written by the factory, each `unarmed` key by hand
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: the kind region
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`: S9
- `.governance/policy.json`: the policy mirror, which names the blob of the catalogue it renders and so follows S9
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S9's render and the drained row
- `help/policy.md`: what each value of `design.reentry` sends back to the feature design
- `tools/loop/loop.toml`: S10, its `record-kind.stream-plan` version row included, and S13's outcomes and row F6
- `tools/loop/README.md`: S10's armed items
- `tools/loop/witness_readers.py`: S10's entry
- `tools/memory-tree/BUILD-METHOD.template.md`, render `memory/guides/BUILD-METHOD.md`: S12
- `tools/memory-tree/README.md`: S12
- `.claude/agents/gov-architect.md`, `.claude/agents/gov-spec-writer.md`: re-rendered, for S12's clause and the
  architect's S10 return
- `memory/map/generated/symbols.json`, `memory/guides/SESSION-KICKOFF.md`: the symbol map and the kickoff
  manifest's audit stamp, which follow

### Alternatives rejected

- **A second feature-record reader for the base side** — lost to `[one-fact]`: two parsers of one record
  can disagree on a field, while one parser with two bindings is the house's answer to a pinned read ·
  `tools/memory-tree/gen_build_index.py#parse_spec_text`
- **Reading the base by a scratch worktree** — lost to cost: a checkout per run where one `ls-tree` and
  one `cat-file --batch` read the build's records · `tools/memory-tree/tree_lib.py#read_blobs_at`
- **The kinds as a list in `design_lib.py`** — lost to `[one-fact]`: the item row already declares its
  outcomes and routes, and a second list would need a parity check of its own ·
  `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-12.md`, S2
- **The inventory join in `design_lib.py`** — lost to the import graph: `gen_build_index.py` imports
  `design_lib` and holds the pinned spec reader the join needs (§8 F5) ·
  `tools/memory-tree/gen_build_index.py#parse_spec_text`

## 5. Production-readiness checklist

- security — reads tracked blobs at named revisions and the policy kit's value by its own reader;
  writes only the diff record, under the build's own folder.
- perf / scale — two `ls-tree` and two batch reads per `--reentry`; one per `Of` line for `--inventory`.
- error / empty / loading states — exit 2 naming an unreadable record, a revision naming no commit or
  an unresolved key; a build with no feature design prints that it classified nothing.
- observability — every change, level and finding names its feature, unit and token; each population
  line names what it does not check.
- risks — a re-spelled contract token reads `breaking`, which errs toward re-designing the feature.
- testing — each plant's red case and its clean twin, each `design.reentry` value planted, `[]`
  refused where no valid revision precedes it.
- migration — none.
- user docs — M2's clause, the kit README's rule, the loop README's armed items and the key's entry in
  `help/policy.md`; `help/reference/policy.md` renders keys from the
  catalogue, whose row gains its summary.

## 6. Acceptance criteria

- **AC1** — When `python design_lib.py --decompose-fixture <dir> --plant reentry-additive` writes a base
  whose `feature.record-door` declares `record door` and a head that adds `close record` (producer
  `TOOL-tFix-1`, consumer `TOOL-tFix-2`), `design_lib.py --reentry tFix --base HEAD~1` run there with no
  policy file prints `close record · interface added · additive`, level `unit` and route
  `item.design.unit-spec`, and exits 0.
  Red when: an added interface reads `breaking`, or the default set routes it to `item.design.decompose`.
- **AC2** — When `--reentry tFix --base HEAD~1` runs over `--plant reentry-breaking`, whose head changes
  `record door`'s contract, removes an interface and removes a consumer, it prints each of the three
  changes `breaking`, names `TOOL-tFix-1` and `TOOL-tFix-2` as affected, and prints level `feature` and
  route `item.design.decompose`; over `--plant reentry-consumer`, which only adds a consumer, it prints
  one `additive` change touching that consumer alone.
  Red when: a removal or a contract change reads `additive`.
- **AC3** — When a committed `.governance/policy.toml` sets `design.reentry = ["interface-change"]`,
  `--reentry` prints level `feature` over `reentry-breaking` and `unit` over `reentry-additive`; with
  `["two-plus-units"]` it prints `feature` over `reentry-additive`, whose change touches two units, and
  `unit` over `reentry-consumer`, whose change touches one.
  Red when: either value holds where its row of the trigger table does not, or fails where it does.
- **AC4** — When the committed set is `["review-cross-unit-flaw"]`, `--reentry` over `reentry-breaking`
  prints level `unit`, over `reentry-consumer` with `--flag review-cross-unit-flaw` prints `feature`, and
  with `--flag planner-or-owner-flag` prints `unit`; with `["planner-or-owner-flag"]` the latter prints
  `feature`; with `[]`, committed where no valid revision of the policy file precedes it, it exits 2 naming
  `design.reentry`, while over an earlier valid value the run reads that value, the policy kit's
  `policy-file.on-invalid` default, so the arm plants the empty set first; and `--flag interface-change` exits 1.
  Red when: a flag outside the set raises the level, or the empty set is read as a value.
- **AC5** — When `--reentry tFix --base HEAD~1 --write` runs twice over `reentry-breaking`, it writes
  `…-TOOL-tFix-1-diff-1.md` and then `…-diff-2.md`, each bound `**Serves:** diff TOOL-tFix-1
  TOOL-tFix-2`, whose `Change`, `Triggers`, `Level` and `Route` lines equal the printed ones.
  Red when: the record and the printed classification differ.
- **AC6** — When `--plant input` writes a loop row whose outcomes are `amendment` and `plan-revision`,
  `python design_lib.py --input tFix --kind amendment <path>` prints `amendment`, the path at the head's
  sha8 and route `item.design.reentry`, and `--kind plan-revision` prints `item.design.inventory`;
  `--kind patch` exits 1 naming the two outcomes; a path the head does not hold exits 1; with no loop
  row it exits 2.
  Red when: a kind the row does not declare is admitted.
- **AC7** — When `python gen_build_index.py --inventory tFix` runs over `--plant inventory`, whose record
  rules `kept`, `amended TOOL-tFix-4` and `retired` on three `CLOSED` units, it exits 0; over
  `inventory-missing` (a `CLOSED` unit with no verdict), `inventory-unbuilt` (a verdict for an `OPEN`
  unit) and `inventory-amender` (an amending spec naming the built unit in neither its Goal nor its
  Scope) it exits 1 naming the unit and the token.
  Red when: any of the three plants exits 0.
  fixture: read at TOOL-dIndexedDesign-34's pass tip, the first at which an `inventory` record binds.
- **AC8** — When `--inventory tFix` runs over `--plant inventory-of`, whose `Of` line names build `tOld`
  at a revision where `TOOL-tOld-1` read `CLOSED` and HEAD reads it `WONTDO`, it exits 1 until a
  `Verdict` names `TOOL-tOld-1`, then 0; with the `Of` revision naming no commit it exits 2.
  Red when: the join reads the build at HEAD instead of the named revision.
  fixture: read at TOOL-dIndexedDesign-34's pass tip, as AC7 is.
- **AC9** — When `python record_kinds.py --check` runs at the pass tip, it prints a `diff: unarmed` and an
  `inventory: unarmed` line, each with its row's reason, and exits 0; a `python -c` `tomllib` read of
  `record-kinds.toml` finds the two rows with tags `record.diff` and `record.inventory`, form `fields`, writers
  `design_lib.py --reentry --write` and `hand`, check `memory hygiene`, their purposes, layer, homes,
  lifecycle and `readers-none`; and one of `loop.toml` finds no `[[stand-in]]` row for `item.design.input`,
  `item.design.reentry` or `item.design.inventory`, whose `witness` names `--input`, `--reentry` and
  `--inventory` in its `by`, and whose
  `returns` for the second and third read `record-kind.diff@1` and `record-kind.inventory@1`, while
  `WITNESS_READERS` holds an entry for the second and `python tools/loop/loop_items.py check` exits 0. The
  `[[record-version]]` rows those versions name are `TOOL-dIndexedDesign-34` AC5's.
  Red when: a row lacks a column the registry check requires, the stand-in survives its
  witness or leaves with no reader, or a `returns` names its kind with no version.
- **AC10** — When `python policy.py get design.reentry` runs with no policy file it prints
  `interface-change`, `review-cross-unit-flaw` and `planner-or-owner-flag`; after `python policy.py lists
  --write` the unsummarised list no longer names `design.reentry`; and `grep -n
  'read_design_policy("design.reentry"' design_lib.py` finds the literal reader.
  Red when: the row stays unsummarised or no literal call reads the key.
- **AC11** — When `grep -n "re-design inventory" BUILD-METHOD.md BUILD-METHOD.template.md` runs over the
  render and its template, both print M2's clause naming `design.reentry`, the render matches its
  template, and `wc -c` of the render at the pass tip is at most its count at the pass's base.
  Red when: the render or the template omits it, or the render grew.
- **AC12** — When `python tools/loop/loop_table.py move --level feature --from designed --item
  item.design.reentry --outcome feature` runs at the pass tip, it prints a `move —` line entering
  `decomposed` with no `stand-in` part, and with `--outcome unit` it prints `refused —`; `python tools/loop/loop_table.py check`
  exits 0; and `--reentry tFix --base HEAD~1` over `--plant reentry-held`, an additive change touching
  two units under a committed `design.reentry = ["two-plus-units"]`, prints `level feature` and `route
  item.design.decompose`.
  Red when: a feature-level re-entry with no breaking change moves no feature, or F6 fires on `unit`.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `build-index selftest` · `kit/dogfood doc parity` · `policy check` · `policy fixtures` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `loop transition tables` · `loop definition` · `kit version markers` · `branch-guard self-test` · `govkit selftest` · `record-kinds` · `record causes (causes and orphans over the legacy population)` · `loop item kind` · `loop position fixtures` · `docs` · `check-wiring self-test`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · each re-entry, input and inventory plant red and its clean twin green, the four `design.reentry` values and `[]` planted, staged by classifying a removal `additive` · none

New arm: tools/memory-tree/gen_build_index.py · covers AC12 · the `reentry-held` plant and the F6 move on `feature`, staged by F6 keeping `outcome = "breaking"` · none

## 8. Open questions

- **F1 — What does `interface-change` add once FL-B4 keeps an additive change at the unit?** Options: (a) it is the breaking-change trigger: present, a breaking change re-designs the feature, and a set without it keeps one at the unit; (b) breaking always re-designs the feature and `interface-change` also raises an additive change, which under the default set contradicts FL-B4; (c) breaking always re-designs the feature and the value is inert. (b) fails FL-B4's settled default; (c) leaves a catalogue value no reader can see. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the option that keeps every value live and the owner's set adjustable (FL-D5, "user-adjustable, per the flexibility principle"), equal to flow-steps:236 under the default. It makes a feature re-entry possible on a held trigger with no breaking change, which row F6 of `tools/loop/loop.toml` reads only as `breaking` at HEAD 418a4dfed. The ask once filed for dDeclaredLoop, TOOL-dIndexedDesign-29, is withdrawn: this unit makes F6 read the feature-level outcome itself as S13, and the build run closes that row when it lands. widens: none · relaxes: none
- **F2 — Where does `design.input` get the input's kind?** Options: (a) the caller names it with `--kind`, checked against the item row's outcomes; (b) derived from the input record's own kind; (c) derived where a kind exists, declared otherwise. (b) and (c) need a map from record kinds to input kinds whose plan, plan revision, patch and finding kinds belong to builds that are not this build's ancestors and name no kind at base. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the most capable option that names no unlanded kind; the row stays the one list. widens: none · relaxes: none
- **F3 — Is PLAY-dOrderedCharter-36 S5's widening classifier the seam?** Options: (a) call its `classify_patch`; (b) state the same rule, a direction declared per field and the class derived from it, as §4's table in `design_lib.py`. (a) classifies a patch against gov's row rather than one revision against another. RESOLVED (agent, 2026-10-28, delegated): (b), rung 3. At HEAD 418a4dfed dOrderedCharter is landed and an ancestor, its classifier `tools/playbook/row_checks.py#derive_patch_class`, in the playbook kit, which this kit imports nothing of; §4's table states the same rule for an interface's fields, and the ask once named for dOrderedCharter is withdrawn. widens: none · relaxes: none
- **F4 — How does each non-structural trigger hold?** Options: (a) `two-plus-units` counts the distinct units the diff's changes touch by §4's table, and the two judgment values hold only on the caller's `--flag`; (b) `two-plus-units` counts the units the input names, and the judgment values are read from a review record. (b) reads an input shape and a review field no landed or ancestor spec defines. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, derivable from the diff alone. widens: none · relaxes: none
- **FACT-QUESTION · F5 — Can the inventory join live in `design_lib.py`?** Probe: `grep -n "design_lib\." tools/memory-tree/gen_build_index.py`. Observation that decides: `gen_build_index.py` calling into `design_lib`, which makes the reverse import a cycle. Liveness: the probe prints nothing where no call exists. Run at writing: it printed the calls of `design_lib.read_spec_writes` and `design_lib.read_spec_edges`; at `04fefcde5c` it prints `design_lib.extract_spec_head` in their place, among others. RESOLVED (agent, 2026-10-28, delegated): the join lives in `gen_build_index.py`, beside `read_tree_paths`, `read_blobs_at_rev` and `parse_spec_text`. widens: none · relaxes: none
- **F6 — May `item.design.reentry`'s stand-in leave with no reader entry?** TOOL-dIndexedDesign-1 S7 rules
  that a row goes only in the landing that adds its item's entry to `WITNESS_READERS`. Options: (a) land the
  entry with the deletion; (b) keep the row. (b) fails AC9, which reds a surviving stand-in. RESOLVED (agent,
  2026-12-26, delegated): (a), as TOOL-dIndexedDesign-8 F6 picks for the decompose item. options: (a) · pick:
  (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — What pays for M2's words?** The render's size row reserves its next raise to the owner, and units 36,
  8 and 46 spend the bytes it leaves. Options: (a) a short clause in M2, funded in the same edit by deleting
  M1's sentence on the 2026-08-25 raise, the rule at length in the kit README; (b) the full sentence and a
  raised row; (c) the kit README alone. (b) needs an act withheld from a run; (c) fails AC11. The sentence (a)
  deletes is history the row's own comment and git keep, and no reader greps it. RESOLVED (agent, 2026-12-26,
  delegated): (a). options: (a) · pick: (a) · admitted-by: principle.p18 · grants: PLAY-dClosedLoop-3
  BUILD-METHOD's Act paragraph and budget raise history · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 8 part 2/2 as TOOL-dIndexedDesign-8 §8 F1
  splits it, gap-flow-01 and gap-flow-25, flow FL-D2, FL-D5 and FL-B4, flow-steps:235-237, v2 P17 and
  P19 and its `[policies]` row, scout C's row 8, and the parent rows of TOOL-dDeclaredLoop-12, -13, -24
  and TOOL-dTotalRecall-1.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from edges of TOOL-dIndexedDesign-34, TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from
  edge of TOOL-dIndexedDesign-43, promoted by the round-1 spec audit of units 31 to 38; nothing else
  moved.
- rev-4 · 2026-11-05 · §2 preconditions, S4, S7, S10 · §3 Edges · §4 Files touched · §6 AC9 · S4's and
  S7's `new` calls gain `--purpose` (TOOL-dTotalRecall-16 S2), TOOL-dTotalRecall-18 S1's columns set
  through its landed verb and TOOL-dTotalRecall-42 S2's `unarmed`; S10's `returns` read `@1`
  (TOOL-dDeclaredLoop-24 §4), their version rows land in TOOL-dIndexedDesign-34's pass; AC9 reds a
  missing column, by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-5 · 2026-12-04 · §2 preamble, S10, S13 · §3 Edges · §4 Evidence, Inventory, Files touched · §6 AC9, AC12 · §7 · §8 F1, F3 · the landed preconditions re-cite `tools/memory-tree/record_kinds.py#add_record_kind` and `tools/loop/loop_items.py`, S10's version rows read in `tools/loop/loop.toml`, and drop the wait, F3 re-cites `tools/playbook/row_checks.py#derive_patch_class` and withdraws its ask, and F1's ask is withdrawn as S13 makes row F6 of `tools/loop/loop.toml` fire on the feature level, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 29, 30, 31.
- rev-6 · 2026-12-26 · §1 · §2 preamble, S1, S3, S4, S6 to S10, S12, S13 · §3, its Edges · §4 Evidence, A diff record, Inventory, Rollout, Files touched, Alternatives rejected · §5 · AC6 to AC9, AC11, AC12 · §7 · §8 F5, F6, F7 · §10 · the factory takes its columns as flags and writes no `unarmed` key, which TOOL-dIndexedDesign-8 S14 admits on an untyped row; the inventory home names a digit, since a bare glob matches a landed record; of the three items only `item.design.reentry` holds a stand-in, which leaves with its `WITNESS_READERS` entry; the input row's outcomes read `plan-revision`; an inventory binds from TOOL-dIndexedDesign-34's pass on; M2's clause is funded inside the render; line citations became symbols; the leg line gains `branch-guard self-test`, `govkit selftest`, `record-kinds`, `record causes (causes and orphans over the legacy population)`, `loop item kind`, `loop position fixtures` and `docs`; an edge to unit 1, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-7 · 2026-12-27 · §2 S1, S2, S4, S5, S6, S8, S10, S13 · §4 A diff record, Inventory, Files touched · §5 testing, user docs · AC4 · §7 · folds `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-610`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-611`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-612`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-613`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-614`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-615`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-616`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-617`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-618`, `2026-12-27-build-TOOL-dIndexedDesign-20-deviation-619` against the pass commits 3335d080c2 and b565090490: `rev` stands ahead of `held`; the revision binding reads every record of the build; a doubled interface name and a slug naming no build are refused; the affected units print on their own line; the diff record carries its cause; the input kinds are read from the loop kit under the root graded; the empty set is refused only where no valid revision precedes it; the inventory join refuses what it could not grade; no lexicon surface grades a flag; Files touched gains the pages and the renders that follow, the policy mirror among them, and no kit version moves; §7's leg line gains `check-wiring self-test`, which the agent files trip, by `2026-12-26-prompt-TOOL-dIndexedDesign-20-fold`.

## 10. Reuse audit

The seams extended are TOOL-dIndexedDesign-8's `read_feature_designs` and `--decompose-fixture`, the
pinned-read pair `tree_lib.read_git_output` and `tree_lib.read_blobs_at`, `tree_lib.BIND_RE` for the Serves
line, `gen_build_index`'s `read_tree_paths`, `read_blobs_at_rev` and `parse_spec_text`,
the kit's inline `tools/memory-tree/backlog.py#resolve_kit_dir`, and `read_design_policy` (I3); each
verified at `04fefcde5c`. `python tools/codebase-map/reuse_lookup.py "classify an interface change
between two revisions as additive or breaking by a structural diff of declared fields"` (retired since by
TOOL-dLinkedLibrary-3) ranked name
stems (`field`, `changed`, `classify` in `tools/govkit/census.py`, `read_spec_revisions`,
`declared_list`); none diffs two declarations, and `read_spec_revisions` reads a spec's history rather
than a record's fields, so no existing seam fits the classifier and S2 adds it beside the reader it
calls. A second probe, "give each completed unit of a revised plan a verdict kept amended or retired and
join it to every built unit", ranked `plan`, `plan_state` and several `derive_*_verdict` functions, each
a verdict over runs, branches or reviews, none over units; no existing seam fits the inventory join. The
recall query's hit for flow-steps cites the chunk's first line, not the `design.reentry` row under
`[design]`; scout C's citations of `design_lib.py` and `catalogue.toml` held at `4bf0f400d`.

Recall terms used: `python tools/memory-recall/query.py "how does design re-enter at the unit or the feature after an amendment, and inventory completed units after a plan revision" --terms "design.reentry re-entry additive breaking interface diff record inventory kept amended retired plan revision feature design"`
