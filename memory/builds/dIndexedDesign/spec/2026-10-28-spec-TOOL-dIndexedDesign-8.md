# TOOL-dIndexedDesign-8 — the feature level: `design.decompose`'s feature designs, roster and fork records, forks resolved as `design.forks` says

**Status:** CLOSED · rev-9 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 8 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0390@a096f77c part 1/2
**Carries:** node:item.design.decompose
**Carries:** node:policy-key.design.forks
**Carries:** node:record-kind.feature-design
**Carries:** node:record-kind.fork
**Carries:** node:record-kind.roster

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-c.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-c.md) | research | TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-1 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-10-28-build-TOOL-dIndexedDesign-8-deviation-81.md](../build/2026-10-28-build-TOOL-dIndexedDesign-8-deviation-81.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-8-deviation-82.md](../build/2026-11-05-build-TOOL-dIndexedDesign-8-deviation-82.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-8-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-600.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-600.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-601.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-601.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-602.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-602.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-603.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-603.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-604.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-604.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-605.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-605.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-606.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-606.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-607.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-607.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-608.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-608.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-deviation-654.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-deviation-654.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-disposition-1.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-disposition-1.md) | disposition | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-red-fix-5.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-red-fix-5.md) | red-fix | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-red-fix-6.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-red-fix-6.md) | red-fix | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-widen-33.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-widen-33.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-8-widen-34.md](../build/2026-12-27-build-TOOL-dIndexedDesign-8-widen-34.md) | widen | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-8-1-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-8-1-spec-writer.md) | journal | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-8-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-8-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-8-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-8-fold.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-8-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-8-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-8-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-8-2-spec-writer.md) | log | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

gap-flow-01 (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`, Register):
there is no feature level between build and unit, so the interfaces between a feature's units have no
record and re-design has no granularity but the unit. The owner settled build, features, units, each
feature carrying the design of its units' interfaces (flow FL-D4,
`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-flow.md`, "Follow-ups asked", settled in
"Settled for Design" and "Settled after the follow-ups"), and agents resolving forks by the most feature-rich and expandable option with
a full record, configurable as `design.forks` (FL-D3 in the same file; v2 P18 and `[policies]`,
`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md`).
This unit is `design.decompose` (flow-steps:238): the feature design records with each interface
declared structurally, the roster as a record kind, every raised fork joined to its fork record, and
the join refusing a resolution `design.forks` does not admit.

It carries cl-dClosedLoop-0390 in part 1 of 2 (§8 F1). Part 2, the two-level re-entry by
`design.reentry` with its additive-versus-breaking classification by the `diff` record, `design.input`
and the re-design inventory of gap-flow-25, is TOOL-dIndexedDesign-20; it reads this unit's
structured interface fields through `read_feature_designs`.

## 2. Scope (IN)

Landed, and called here, not built: the record-kind factory
`tools/memory-tree/record_kinds.py#add_record_kind`, the `new` verb appending a row of form `fields`,
`fence` or `generated` to `tools/memory-tree/record-kinds.toml` and re-rendering the kind region of
`tools/memory-tree/HYGIENE.template.md`, with `--home`, `--layer`, `--lifecycle`, `--purpose` and
`--reader` or `--readers-none` each required; the fork record inside a section 8 span, `options:`, `pick:`
and `admitted-by:`, with its key `FORK_RECORD_CUTOFF` (TOOL-dBoundRoles-11); the `[[item]]` and `[[stand-in]]` rows of `tools/loop/loop.toml`
and the item factory `tools/loop/loop_items.py#write_item_row`. Sibling units this unit calls and
does not build: `read_spec_section` and the tag `section.open-questions` (TOOL-dIndexedDesign-9,
I1); `read_spec_edge_lines` (TOOL-dIndexedDesign-12, I2); `read_design_policy` (TOOL-dIndexedDesign-16,
I3); the `spec` row's `sections` column and the `### Interfaces` sub-head (TOOL-dIndexedDesign-7, I8, its
S4); the table `WITNESS_READERS` of `tools/loop/witness_readers.py` (TOOL-dIndexedDesign-1 S7, at order 4).

Shared files the build run sequences, this unit at order 8: `tools/loop/loop.toml`, where
TOOL-dIndexedDesign-2 S10 names `item.design.overlaps`' witness first, at order 6, S11 arms
`item.design.decompose`'s row, TOOL-dIndexedDesign-13 S6 adds an `upstream` entry to that same row
and TOOL-dIndexedDesign-20 S10 arms the `input`, `reentry` and `inventory` rows;
`tools/memory-tree/design_lib.py`, whose `read_feature_designs` TOOL-dIndexedDesign-20 S1 widens with a
revision argument; and `tools/memory-tree/BUILD-METHOD.template.md` M2, where S12 and
TOOL-dIndexedDesign-20 S12 each add a sentence.

- **S1** — The feature design record, kind `feature-design`, tag `record.feature-design`, registered by
  `python record_kinds.py new feature-design --tag record.feature-design --writer hand --check "memory
  hygiene" --purpose "a feature's design: its units, the interfaces between them by producer,
  consumers and contract, and its write bounds" --field Feature --field Units --field Interface
  --field Boundary` (I15), with the home, layer, lifecycle and readers flags §4 "The registry rows"
  states. Home
  `memory/builds/<slug>/build/<date>-build-<first unit id>-feature-<seg>.md`, bound `**Serves:**
  feature-design <unit ids>`, its fields one per line: `- **Feature:** feature.<seg>`; `- **Units:**`
  the feature's unit ids; one `- **Interface:** <name> · producer <unit id> · consumers <unit id>[,
  <unit id>] · contract <token>` per interface; one `- **Boundary:** <path>` per path the feature may
  write, or none. In the same commit `feature-design` joins the untyped head of `RECORD_KIND_TOKENS`
  (`tools/memory-tree/tree_lib.py`), since `read_bindings` reads a record of an unlisted kind as malformed.
  Observed by AC1.
- **S2** — The one reader, `read_feature_designs(root, slug)` in `tools/memory-tree/design_lib.py`:
  `{feature: {"path", "units", "interfaces": [(name, producer, consumers, contract)], "boundaries"}}`
  over the build's records bound `feature-design`, read through `tree_lib.read_bindings`, which admits
  the kind by S1's token. A record naming one feature twice, or two records naming one feature, is a
  refusal naming both.
  TOOL-dIndexedDesign-20's structural diff reads these fields and no other. Observed by AC1 and AC2.
- **S3** — Membership. A unit joins its feature by `**Edges:** implements=feature.<seg>` in its spec,
  read only through `read_spec_edge_lines(text)` (I2, I9). Observed by AC2.
- **S4** — The roster kind: a row `roster`, tag `record.roster`, writer `hand`, check `memory hygiene`,
  its purpose "a build's planned units: the README's authored Units table, the roster the build
  method detects", its other columns as §4 "The registry rows" states. It is appended by hand and the kind region
  re-rendered by `python record_kinds.py --write`, because its form is `rows`, which `new` refuses. Its
  home is the build README's `<!-- roster:units -->` region, which M2 already names as the roster
  (`memory/guides/BUILD-METHOD.md`, "Detect"), in the file the `build-readme` row also homes. No column of
  that table changes, so `read_roster_at` and the packet renderer read it as they do. Observed by AC8.
- **S5** — The interface schema check, `check_feature_designs(root, slug)` in `design_lib.py`, the
  decompose item's witness. Findings, each naming the record or spec and the token: (a) a record's unit
  not on the roster; (b) an `implements=feature.<seg>` no record designs; (c) a record's unit whose spec
  does not declare `implements=` for that feature; (d) an interface whose producer or a consumer is not
  one of the feature's units; (e) a §3 `**hands-off**` bullet, or a `### Interfaces` row of the Design
  section (TOOL-dIndexedDesign-7 S4, read through `read_spec_section(text, "section.design")`), between
  two units of one feature that backticks neither the name nor the contract of an interface the feature
  declares; (f) a unit's declared write path, by `read_spec_writes`, outside every `Boundary` of a feature
  that declares one: a path is inside a boundary where it equals it or lies under it, so a directory wider
  than the boundary is a finding. A root file nobody has written yet is graded too, where its extension, one of
  `ROOT_FILE_EXTENSIONS`, says it is a file, and every other dotted word that holds no slash and names no file is
  printed as ungraded on S10's population line, since the word alone cannot be told from a policy key. A build
  with no `feature-design` record is graded by nothing and says so.
  Observed by AC2 and AC3.
- **S6** — The fork record, kind `fork`, tag `record.fork`, registered by `python record_kinds.py new
  fork --tag record.fork --writer hand --check "memory hygiene" --purpose "one resolved fork of a
  spec's open questions: its level, class, resolver, its ranked options and the pick" --field Fork
  --field Level --field Class --field Resolver --field Options --field Pick`, with the flags §4 "The
  registry rows" states. It carries what the span's own record cannot, the fork's level, class and
  resolver, and repeats its ranking and pick, which S8 holds equal (§8 F4). Home
  `memory/builds/<slug>/build/<date>-build-<unit id>-fork-<n>.md`, `<n>` the F-item's number, bound
  `**Serves:** fork <unit id>`; fields `- **Fork:** F<n>`; `- **Level:** unit|feature`; `- **Class:**
  fact|preference|goal`; `- **Resolver:** agent|owner`; `- **Options:**` the admitted options in
  rank order, joined by ` > `; `- **Pick:**` one of them. Its id is `<unit id>#F<n>`. The
  token `fork` joins the untyped head beside S1's, and TOOL-dIndexedDesign-32 S1 moves it to the typed
  kinds. Observed by AC4.
- **S7** — The F-item reader, `read_fork_items(text)` in `design_lib.py`: the body of
  `section.open-questions` through `read_spec_section`, split by the F-item opener the template's
  FORK_ITEM_CUTOFF section states, each item's `F<n>`, its `FACT-QUESTION` flag, its mark's resolver and
  date by the documented shape, or none, and its span's fork record, `options:`, `pick:` and
  `admitted-by:`, or none. It is the Python twin of the functions check 12 and
  `tools/unattended/unattended.sh#plan_state` each carry, `check_fitem_open`, `check_span_mark`,
  `check_agent_mark` and `check_fork_record`, held in agreement by the marker-contract harness's table,
  never an import. Observed by AC5.
- **S8** — The fork join, `check_fork_records(root, slug, forks)`, over every spec of the build dated on
  or after `SPEC_FORK_RECORD_CUTOFF`: each resolved F-item has a fork record for that unit and `F<n>`
  whose `Resolver` equals the mark's; each fork record has its F-item; where the span carries its own
  record, the file's `Options` and `Pick` equal the span's `options:` and `pick:`; and the mark's resolver
  is one the `forks` value admits for the record's `Class`, as §4 "The forks rule" states, a `Class` outside
  `fact`, `preference` and `goal` admitted by no value. Two records of one unit and `F<n>`, and a record
  whose F-item carries no mark, are each a finding naming the record. Observed by AC4 and AC6.
- **S9** — The key. The CLI reads `design.forks` once, by the literal call
  `read_design_policy("design.forks", root)` (I3), and hands its value to `check_fork_records`. The
  row in `tools/policy/catalogue.toml`, owner dIndexedDesign, gains its `summary` and a
  `usage` line, `design.forks = "preference-forks-park"`, and the name leaves
  `tools/policy/unsummarised-keys.txt` through `python policy.py lists --write`; no second row is added.
  `help/reference/policy.md`, the catalogue's render, then documents the key, and its row leaves the
  shrink-only `memory/project/docs-undocumented.txt`. Observed by AC6 and AC7.
- **S10** — The CLI and its wiring. `python design_lib.py --decompose [<slug>]` runs S5 and S8 over one
  build or every build, printing `design-lib: decompose <check> <path> — <detail>` per finding and one
  population line naming what it graded and what it does not check; exit 1 on a finding, 0 on none, 2
  on a record it could not read or a key it could not resolve. Check 12 runs it after its §3 edge
  joins when `SPEC_FORK_RECORD_CUTOFF` is set, a non-zero exit failing 12, held with one announce line
  under `--staged` and `--spec`, as TOOL-dIndexedDesign-6 S7 holds its call: it grades whole builds and
  takes no staged population, where the edge joins now do. `--decompose-fixture <dir> --plant <case>` writes a scratch
  repository per case: each state AC2, AC3, AC4 and AC6 read is a plant of its own, none edited by hand, and a
  plant that sets `design.forks` writes its own `.governance/policy.toml`. Four more plants stage faults no
  criterion names: `unclaimed-unit`, a design's unit whose spec does not implement the feature;
  `foreign-party`, a consumer that is none of the feature's units; `boundary-wide`, a write directory wider
  than the boundary; and `fork-stray`, a record whose F-item the spec does not hold. Observed by AC2 to AC6.
- **S11** — The item goes live. `item.design.decompose`'s `[[stand-in]]` row leaves
  `tools/loop/loop.toml` in the landing that adds the item's entry to `WITNESS_READERS`, as
  TOOL-dIndexedDesign-1 S7 requires (§8 F6): a reader answering `held` where the build holds a record bound
  `feature-design` and `design_lib.py --decompose <slug>` exits 0, its `inputs` the last commit that
  changed each such record. The `by` of its row's `witness` names `design_lib.py --decompose` and its
  `returns` reads `record-kind.feature-design@1`, the versioned form TOOL-dDeclaredLoop-24 §4 "Records at a version"
  gives `returns`; its needs, outcomes and routes stay as TOOL-dDeclaredLoop-12 transcribed them. S13
  adds the `[[record-version]]` row `@1` names, `feature-design` staying untyped (TOOL-dIndexedDesign-32
  S2). Observed by AC8.
- **S12** — The keys and the prose. `SPEC_FORK_RECORD_CUTOFF`, the file record's key and never the landed
  `FORK_RECORD_CUTOFF`, which grades the span's, joins the defaults block of
  `check-memory-hygiene.sh`, `tools/memory-tree/.memory-tree.conf.example` and
  `.memory-tree.conf`, blank in each, with its blank ledger row and widen record; only the fixture confs arm
  it. `tools/memory-tree/SPEC-TEMPLATE.template.md`'s
  §8 skeleton paragraph and FORK_ITEM_CUTOFF section gain one paragraph each: a resolved F-item owes a
  fork record from the cutoff, and `design.forks` decides which resolver is admitted;
  `tools/memory-tree/BUILD-METHOD.template.md` M2 names the feature design record as the overview's
  interface home, by a clause of at most 45 bytes (PINNED) on its **interface** axis, such as ", a
  feature's from its feature design": the render's row is reserved to the owner and nearly spent
  (TOOL-dIndexedDesign-36 §4). `memory/TEMPLATE-SPEC.md` and `memory/guides/BUILD-METHOD.md` re-render. Observed by AC9.
- **S13** — An untyped kind's version. `tools/loop/loop_items.py#check_record_versions` refuses today a
  `[[record-version]]` row whose kind is no key of `build_records.py`'s `KINDS`, and its docstring says
  an untyped kind's version "reads 1". It admits such a row where the kind is a row of the record-kind
  registry, read through `tools/memory-tree/record_kinds.py#read_record_kinds`, and pins its `fields` to
  `derive_record_hash` over `{"required": <that row's schema fields>}`, an empty `closed`; a kind in
  neither table still refuses, and a typed kind is hashed as today. The docstring's `WHAT THIS DOES NOT
  CHECK` states the untyped kind's pin in place of "reads 1", and so does the `[[record-version]]` comment
  of `tools/loop/loop.toml`, which says today that an untyped kind "reads version 1 and has no row". This
  unit then adds the row `kind = "record-kind.feature-design"`,
  `version = 1`, `fields` the hash the check prints, to `tools/loop/loop.toml`; `KIT_LOOP_VERSION`
  stays, the lander's to mint. Observed by AC10.
- **S14** — An untyped kind's empty home. `tools/memory-tree/record_kinds.py#check_record_kinds` reds an
  untyped `fields` row whose home matches no tracked record, and reds the `unarmed` key on any untyped
  row, so neither `feature-design` nor `fork`, which TOOL-dIndexedDesign-32 types one order later, can be
  registered before its first record. It admits the key on an untyped `fields` row (§8 F5): with the home
  empty the row prints `render_unarmed_line`'s line and passes, with a record graded the key is red as on a
  typed row, and an empty home with no key stays red. The module's docstring, the header of
  `tools/memory-tree/record-kinds.toml` and the kit README say "a typed kind's" no more. The key is set by
  hand, as it is on a typed row, since `new` writes none. Observed by AC8.

## 3. Non-goals (OUT)

- Part 2 of the clause: `design.reentry`, `item.design.reentry`, `item.design.input`,
  `item.design.inventory`, the `diff` and `inventory` kinds and the additive-versus-breaking classifier
  (PLAY-dOrderedCharter-36 S5 is its nearest seam): TOOL-dIndexedDesign-20 (§8 F1).
- Writing a door for these records: their writer stays `hand`, legal on any row TOOL-dTotalRecall-2 S9
  does not move (TOOL-dTotalRecall-1 §4 "Data model"). S9 is a one-time pass of dTotalRecall that lands
  before this build, so it never moves these rows, and no door is promised for them; this unit adds
  none.
- Changing `plan_state`'s FORKED reading or its one-token contract: a mark the key refuses fails the
  join, and the spec writer then parks the fork, which `plan_state` already reads as FORKED.
- The feature transition table and its states: TOOL-dDeclaredLoop-13 S4 owns F1 to F6.
- Grading any landed spec: the fork join starts at its cutoff; the feature checks grade only a build
  that writes a feature design record.
- The span's own fork record, its two awk readers and `FORK_RECORD_CUTOFF`: TOOL-dBoundRoles-11, unchanged.
  `tools/loop/breakpoints.py` keeps reading every delegated fork as major; reading `Class` there is no part
  of this unit.
- The FORKED hold `--dispatch` makes as `run.on-owner-question` answers: unchanged. `design.forks` decides
  whose mark is admitted, and never whether an open fork holds a dispatch.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-9` — `read_spec_section` and the tag `section.open-questions`, the body `read_fork_items` splits; without it S7 holds a second section walk
- **consumes-from** `TOOL-dIndexedDesign-12` — `read_spec_edge_lines`, the one reader of `**Edges:** implements=feature.<seg>`, the membership S3 and S5 join on
- **consumes-from** `TOOL-dIndexedDesign-16` — `read_design_policy`, the one reader S9 calls for `design.forks`; without it the join has no value to grade a mark against
- **consumes-from** `TOOL-dIndexedDesign-7` — `record-kind.spec`, the `spec` row whose `sections` column S5 reads a unit's declared sections through, beside which S1, S4 and S6 register their rows, and its `### Interfaces` sub-head, each unit's half of a feature's interfaces that S5's arm (e) joins
- **consumes-from** `TOOL-dIndexedDesign-1` — S7's `WITNESS_READERS` table, to which S11 adds the entry of `item.design.decompose`; without it that item's `[[stand-in]]` row cannot leave
- **consumes-from** external — the factory `tools/memory-tree/record_kinds.py#add_record_kind` and its registry, with its column flags, and the `unarmed` key S14 widens; the span's fork record, TOOL-dBoundRoles-11's, which S7 reads and S8 joins; `tools/loop/loop.toml`'s `[[item]]` and `[[stand-in]]` rows for `item.design.decompose`, which S11 arms, and the versioned `returns` `tools/loop/loop_items.py#check_record_versions` reads, which S11 writes and S13 widens; each landed
- **hands-off** `TOOL-dIndexedDesign-20` — `read_feature_designs` and the `Interface` fields its structural diff classifies `additive` or `breaking`, part 2/2 of cl-dClosedLoop-0390
- **hands-off** `TOOL-dIndexedDesign-32` — the `feature-design` and `fork` kinds of S1 and S6, both bound here as untyped kinds, of which that unit types `fork` (report id 19, HIGH)
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 6, 31 and 47, each a scope item of that batch unit
- **hands-off** `TOOL-dIndexedDesign-40` — S12's `SPEC_FORK_RECORD_CUTOFF`, which that unit's S2 writes blank in this unit's pass commit, with the blank ledger row its S5 widens there, armed only in this unit's fixture confs (id 2)
- **hands-off** `TOOL-dIndexedDesign-42` — S6's fork home and `Fork` field, S8's `check_fork_records` and the fork plants, which that unit numbers within the build and keys by the `Fork` field (id 12)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- No feature level exists: `tools/memory-tree/gen_build_index.py#parse_spec_head` reads `tier`, `order`,
  `writes` and `consumes`, and the only unit-to-unit interface record is the §3 edge bullet
  (`tools/memory-tree/design_lib.py#read_spec_edges`).
- The fork rule is prose (`memory/guides/BUILD-METHOD.md`, M3). Two awk readers grade the mark and, from
  `FORK_RECORD_CUTOFF`, the span's fork record: check 12's arm and `plan_state`. The marker-contract
  harness, `tools/memory-tree/marker-contract.test.sh`, runs one case table through both. No Python reader
  of an F-item exists: `tools/runlog/model.py#scan_spec_marks` reads marks section-wide, in another kit.
- The span's record holds the ranking, the pick and the admitting principle. It names no level and no
  class, so no reader today can say whether a delegated mark settled a preference.
- `design.forks` has its row in `tools/policy/catalogue.toml` and no reader, and
  `tools/policy/unsummarised-keys.txt` lists it. Every preset of `tools/policy/presets.toml` sets it.
- TOOL-dDeclaredLoop-12 S2 transcribes every `design.*` item from flow-steps, owner dIndexedDesign, and
  -13 S8 holds a `[[stand-in]]` row for each while its owning build has not landed.
- TOOL-dTotalRecall-19 already states `**Edges:** implements=feature.record-door` under a heading, in its
  "The section edge line".

### A feature design record

```markdown
# Feature design — feature.record-door

**Serves:** feature-design TOOL-tFix-1 TOOL-tFix-2

- **Feature:** feature.record-door
- **Units:** TOOL-tFix-1 TOOL-tFix-2
- **Interface:** record door · producer TOOL-tFix-1 · consumers TOOL-tFix-2 · contract `open_record`
- **Boundary:** tools/fix/
```

### The registry rows

S1 and S6 write their rows through `record_kinds.py new`, whose flags cover every column below but the
id-rule, which it writes empty for an untyped kind, and `unarmed`; the build run sets those two by hand in
the same commit and re-renders the kind region. S4's row is by hand whole.

| Row | layer | home | id-rule | schema | lifecycle | readers |
|---|---|---|---|---|---|---|
| `feature-design` | `layer.memory` | `memory/builds/*/build/*-feature-*.md` | `<date>-build-<first unit id>-feature-<seg>.md` | `{ form = "fields" }`, S1's four fields | `current-state` | `[]`, `readers-none = "no work-order read key hands a feature design; read_feature_designs selects it by binding"` |
| `fork` | `layer.memory` | `memory/builds/*/build/*-fork-[0-9]*.md` | `<date>-build-<unit id>-fork-<n>.md` | `{ form = "fields" }`, S6's six fields | `current-state` | `[]`, `readers-none = "no work-order read key hands a fork record; check_fork_records joins it to its F-item"` |
| `roster` | `layer.memory` | `memory/builds/*/README.md` | `""`, keyed by the README's path | `{ form = "rows" }`, the authored Units table in its region | `current-state` | `[]`, `readers-none = "no work-order read key hands the roster; read_roster_at and the packet renderer read its region"` |

- The two `fields` rows carry `unarmed`, which S14 admits on them: no record matches either home at
  landing (§4 "Migration"), and the registry check reds a `fields` home matching no tracked file.
  The keys read `unarmed = "no feature design record yet; a build's decompose step writes the first by
  hand"` and `unarmed = "no fork record yet; a spec writer writes the first from
  SPEC_FORK_RECORD_CUTOFF"`. The commit writing a kind's first record deletes its key, since the check
  reds the key once the row grades a record. TOOL-dIndexedDesign-32, typing `fork`, re-points its row's
  `source` at the factory table and keeps the key.
- `feature-design` and `fork` are `current-state`: TOOL-dIndexedDesign-20 reads a feature design at a
  revision, and S8 joins a fork record's `Resolver` to its F-item's current mark, so each is edited
  where it stands.
- The fork home's `[0-9]` keeps out the tracked `-fork-` files no fork kind wrote:
  `git ls-files 'memory/builds/*/build/*-fork-*.md'` names four (PINNED at `04fefcde5c`), among them
  `2026-11-03-build-TOOL-dTotalRecall-2-owner-fork-returns.md`, and the `[0-9]` glob names none.

### The forks rule

| `design.forks` | `agent` mark admitted for | `owner` mark admitted for |
|---|---|---|
| `agents-feature-rich-expandable` | every class | every class |
| `preference-forks-park` | `fact` and `goal` | every class |
| `owner-decides-all` | none | every class |

A `goal` fork under the default is the agent's, through a plan revision under the mandate (P18; FR-12),
so the default admits it. A refused mark is a finding naming the unit, `F<n>`, the class and the
value; the remedy is the owner's mark or a park, which leaves the fork open.

### What it does not check

Whether an interface's contract means what both units think; whether the options are the real ones or
ranked well; a fork nobody declared; a build that writes no feature design record; and, for S13's
untyped pin, that a record's fields match its registry row, which no reader of a `feature-design`
record grades.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `read_feature_designs`, `check_feature_designs`, `read_fork_items`, `check_fork_records` | functions in `design_lib.py` | `py.function`, satisfied |
| `--decompose`, `--decompose-fixture` | flags of `design_lib.py` | none: the lexicon, asked, has no flag surface |
| `feature-design`, `fork`, `roster` | record kinds, rows of `record-kinds.toml`, the first two also tokens of `RECORD_KIND_TOKENS` | none |
| `Feature`, `Units`, `Interface`, `Boundary`, `Fork`, `Level`, `Class`, `Resolver`, `Options`, `Pick` | record fields | none |
| `SPEC_FORK_RECORD_CUTOFF` | conf key | none |
| `feature.<seg>` | id namespace, dTotalRecall's | none |
| `record-kind.feature-design` version 1 | `[[record-version]]` row of `loop.toml`, S13 | none |
| `untyped-version`, `untyped-unregistered` | `loop_items.py check --selftest` cases, S13 | none |
| `unarmed-untyped-empty` | `record_kinds.py` fixture plant, S14 | none |
| the `item.design.decompose` reader | function in `tools/loop/witness_readers.py`, S11 | `py.function`, satisfied |

### Migration

None: no feature design record exists, and the fork join is off while its cutoff is blank.

### Rollout

The verb and the decompose item's witness are live at landing, and the item's stand-in leaves in the same
commit as its witness lands. Check 12's call waits for `SPEC_FORK_RECORD_CUTOFF` to hold a date.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S2, S5, S7, S8, S9, S10
- `tools/memory-tree/record-kinds.toml`: S1, S4, S6, written by the factory and by hand; S14's header
- `tools/memory-tree/tree_lib.py`: the tokens of S1 and S6
- `tools/memory-tree/record_kinds.py`, `tools/memory-tree/README.md`: S14
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: the kind region
- `tools/memory-tree/marker-contract.test.sh`: S7's third reader of the section 8 table
- `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`: S7, S10, S12
- `tools/memory-tree/.memory-tree.conf.example`, `.memory-tree.conf`: S12
- `memory/project/date-cutoffs.txt`, and one widen record in `memory/builds/dIndexedDesign/build/`: the blank row
  of S12's key (TOOL-dIndexedDesign-40 S5)
- `tools/memory-tree/SPEC-TEMPLATE.template.md`, render `memory/TEMPLATE-SPEC.md`: S12
- `tools/memory-tree/BUILD-METHOD.template.md`, render `memory/guides/BUILD-METHOD.md`: S12
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`: S9
- `.governance/policy.json`: the mirror rendered again, its keys unchanged and its catalogue blob id moved,
  in a second commit of the pass, since it reads the committed catalogue
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S9's render and the drained row
- `help/policy.md`, `help/loop.md`, `tools/loop/README.md`: the key, the untyped kind's version and the armed
  item, stated for their readers
- `tools/loop/loop.toml`: S11, and S13's `[[record-version]]` row and comment
- `tools/loop/witness_readers.py`: S11's entry
- `tools/loop/loop_items.py`: S13's admission, its docstring and its two selftest cases
- `.claude/agents/gov-architect.md`, `.claude/agents/gov-planner.md`, `.claude/agents/gov-spec-writer.md`:
  rendered again in that second commit, since the agent render also reads a committed revision
- `memory/map/generated/symbols.json`, `memory/guides/SESSION-KICKOFF.md`, `memory/project/shell-role.txt`:
  the map, the kickoff stamp and the shell-line rows with their widen record, which follow the files above

### Alternatives rejected

- **The clause whole in one unit** — lost to M2's one-mechanism test: the re-entry classifier is a
  generated `diff` record and a different item, read at a different moment, so one pass could not be
  reviewed per mechanism · `memory/guides/BUILD-METHOD.md`, M2
- **Feature membership as a roster column** — lost to the readers of the authored roster:
  `read_roster_at` and the packet renderer parse its four columns, and a fifth would be a change in
  every chain README; the spec-site edge is one line per unit · `memory/builds/dIndexedDesign/README.md`
- **The level, class and resolver inside §8 too** — lost to the record-kind rule: §8 now carries the mark
  and a fork record two readers grade; a second grammar there would widen both, while a typed record is
  graded by its kind's row (§8 F4) · `memory/TEMPLATE-SPEC.md`, its FORK_ITEM_CUTOFF section
- **Reading `design.forks` in `plan_state`'s awk** — lost to I4: the one-token contract two harnesses
  slice stays unchanged, and the join already turns a refused mark into a fork left open ·
  `tools/unattended/unattended.sh#plan_state`

## 5. Production-readiness checklist

- security — reads tracked records and specs; the policy value comes from the policy kit's own reader
  by subprocess, never parsed here.
- perf / scale — one pass over a build's records and specs; empty at landing.
- error / empty / loading states — exit 2 naming an unreadable record or an unresolved key; a build with
  no feature record says so.
- observability — every finding names its check, path and token; the population line names what is
  not checked.
- risks — a spec writer may meet a refused mark at commit under a non-default value; the finding names
  the remedy.
- testing — each check's plant red and its clean twin green, each `design.forks` value planted, the
  F-item case table.
- migration — none.
- user docs — the spec template's §8 paragraphs and M2's sentence; `help/policy.md` states
  `design.forks` and `help/loop.md` an untyped kind's version; `help/reference/policy.md` renders the summary.

## 6. Acceptance criteria

- **AC1** — When `python design_lib.py --decompose-fixture <dir> --plant feature` runs and `python -c`
  calls `read_feature_designs` on its build `tFix`, it returns `feature.record-door` with its two units,
  its one interface `record door` with producer, consumers and contract `open_record`, and its boundary.
  Red when: a field is dropped, or a second record naming the feature is not a refusal.
- **AC2** — When `python design_lib.py --decompose tFix` runs in that fixture, it exits 0; under
  `--plant unknown-unit` it exits 1 naming the record and the unit not on the roster, and under `--plant
  undesigned` it exits 1 naming the spec whose `implements=feature.ghost` no record designs.
  Red when: either plant exits 0, or the clean fixture prints a finding.
- **AC3** — When `design_lib.py --decompose tFix` runs over `--plant undeclared-interface`, whose
  producer hands off `close_record` to its feature sibling, it exits 1 naming the bullet and
  `close_record`; over `--plant undeclared-interface-row`, whose consumer's `### Interfaces` row takes
  `close_record` from its feature sibling, it exits 1 naming the row; over `--plant boundary`, whose unit
  writes outside the feature's boundary, it exits 1 naming the path.
  Red when: an edge between two units of one feature names no declared interface and passes.
- **AC4** — When `design_lib.py --decompose tFix` runs over `--plant fork-unrecorded`, a spec dated at
  the cutoff whose `F1` carries an agent mark and no fork record, it exits 1 naming the unit and `F1`;
  over `--plant fork-recorded`, which holds that record, it exits 0; over `--plant fork-resolver`, whose
  record's `Resolver` reads `owner`, it exits 1 naming the disagreement; over `--plant fork-pick`, whose
  record's `Pick` names another option than the span's `pick:`, it exits 1 naming both.
  Red when: a resolved F-item with no record passes, or a resolver or pick mismatch passes.
- **AC5** — When `python -c` runs `read_fork_items` over each row of the marker-contract harness's section 8
  table dated at or after that table's `FORK_ITEM_CUTOFF`, every row returns the verdict the two awk readers give: the opener spellings, an option bullet inside a span, a quoted
  mark, a wrapped mark, the `FACT-QUESTION · ` prefix, and the span's fork record held, wrapped, quoted,
  absent and with a pick off its options.
  Red when: a row's Python verdict and awk verdict differ.
- **AC6** — When `design_lib.py --decompose tFix` runs over `--plant fork-classes`, a `preference` and a
  `fact` fork each resolved by an agent mark with its record, it exits 0 with no policy file; over
  `--plant fork-classes-park`, whose own `.governance/policy.toml` sets
  `design.forks = "preference-forks-park"`, it exits 1 naming only the `preference` fork; over `--plant
  fork-classes-held`, which sets `design.forks = "owner-decides-all"`, it exits 1 naming both; and over
  `--plant fork-classes-owner`, that value with both marks `owner`, it exits 0.
  Red when: a value admits a mark the forks rule refuses, or refuses one it admits.
- **AC7** — When `python policy.py get design.forks` runs with no policy file it prints
  `agents-feature-rich-expandable`, after `python policy.py lists --write` the unsummarised list no
  longer names `design.forks`, and `grep -n 'read_design_policy("design.forks"' design_lib.py` finds
  the literal reader.
  Red when: the row stays unsummarised or no literal call reads the key.
- **AC8** — When `python -c` loads `record-kinds.toml` and `loop.toml` with `tomllib`, the first holds
  rows `feature-design`, `fork` and `roster` with tags `record.feature-design`, `record.fork` and
  `record.roster`, each with writer `hand`, a `purpose` and the columns, forms and `unarmed` keys §4
  "The registry rows" states, and `python record_kinds.py --check` exits 0 over it, printing
  `feature-design: unarmed` and `fork: unarmed`; the second holds no `[[stand-in]]` row for
  `item.design.decompose` while the `by` of its item row's `witness` names `--decompose`, its `returns`
  reads `record-kind.feature-design@1` and `WITNESS_READERS` holds an entry for it. The fixture plant
  `unarmed-untyped-empty` of `record_kinds.py` prints the unarmed line and no red, and the same row with
  its key taken out reds naming its home.
  Red when: a row is missing or lacks a column the registry check requires, the key reds on an untyped
  empty home, the stand-in survives the witness or leaves with no reader, or the `returns` carries no
  `@<n>`.
- **AC9** — When `grep -n "SPEC_FORK_RECORD_CUTOFF" TEMPLATE-SPEC.md .memory-tree.conf.example` runs
  over the render and the kit's example conf, both name the key, and `grep -n "feature design"
  BUILD-METHOD.md` finds M2's clause, the render still inside the byte figure its M1 declares.
  Red when: a render or the example conf omits it.
- **AC10** — When `python tools/loop/loop_items.py check` runs at this unit's tip, it prints a
  `record-version record-kind.feature-design · 1 ·` line and no refusal naming that kind; its selftest
  case `untyped-version`, a row for an untyped registered kind whose `fields` is not its registry row's
  hash, refuses naming the kind, and `untyped-unregistered`, a row for `record-kind.no-such-kind`, refuses
  as today.
  Red when: an untyped registered kind's row is refused, its stale hash is admitted, or a kind in
  neither table is admitted.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `kit/dogfood doc parity` · `policy check` · `policy fixtures` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `branch-guard self-test` · `loop item kind` · `loop definition` · `loop transition tables` · `loop position fixtures` · `kit version markers` · `marker contracts` · `record-kinds` · `docs` · `govkit selftest` · `check-wiring self-test`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC2 AC3 AC4 AC6 · each decompose plant red under check 12 and its clean twin green, and the three `design.forks` values planted, staged by dropping the fork record · none

New arm: tools/memory-tree/marker-contract.test.sh · covers AC5 · the section 8 table's post-cutoff rows run through `read_fork_items` beside the two awk readers, staged by a reader that counts a quoted mark · none

New arm: tools/memory-tree/record_kinds.py · covers AC8 · the `unarmed-untyped-empty` plant, staged by the untyped refusal S14 lifts · none

New arm: tools/loop/loop_items.py · covers AC10 · the `untyped-version` and `untyped-unregistered` cases `check --selftest` runs, staged by an untyped registered kind's row with a stale hash · none

## 8. Open questions

- **F1 — Is cl-dClosedLoop-0390 one mechanism?** Options: (a) one unit carrying it whole; (b) two
  parts, decompose (feature designs, roster, fork records, `design.forks`) and re-entry (`design.input`,
  `design.reentry`, the `diff` and `inventory` records); (c) four parts, one per record family. (a)
  fails M2: the diff record is a generated artifact read at a different item. (c) splits
  `design.decompose`'s one witness, which flow-steps:238 states as the roster and interface schema check
  with every feature fork joined to its fork record, across units. RESOLVED (agent, 2026-10-28,
  delegated): (b), rung 3, the most feature-rich survivor of M2: this unit carries part 1/2 and owns
  `item.design.decompose`, `policy-key.design.forks` and the kinds `feature-design`, `fork` and
  `roster`; part 2/2 owns `item.design.input`, `item.design.reentry`, `item.design.inventory`,
  `policy-key.design.reentry` and the kinds `diff` and `inventory`, and carries the token
  `design.reentry`. widens: none · relaxes: none
- **F2 — How does a unit name its feature?** Options: (a) `**Edges:** implements=feature.<seg>` in the
  spec, I2's grammar; (b) a roster column; (c) the feature record alone listing units. (b) breaks the
  authored roster's readers; (c) is one fact the unit cannot see from its own spec. RESOLVED (agent,
  2026-10-28, delegated): (a) with (c)'s `Units` field joined to it both ways (S5 checks b and c), rung
  3.
  grants: PLAY-dClosedLoop-3 the `**Edges:**` line carries feature membership. widens: none · relaxes: none
- **F3 — Where does the fork join run?** Options: (a) check 12, through `design_lib.py --decompose`,
  behind its own cutoff; (b) the Design exit only, through `check_design_exit` (I5); (c) `plan_state`.
  (b) meets a refused mark only at the hand-off, after the spec run committed it; (c) breaks I4.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the format check flow-steps:243 names for
  `design.unit-spec`; `--dispatch` meets the open fork through `plan_state` as it does today.
  grants: PLAY-dClosedLoop-3 check 12 gains the decompose call. widens: none · relaxes: none
- **F4 — What does the fork record file hold, now that TOOL-dBoundRoles-11's record sits in the span?**
  Options: (a) S6's six fields, its `Options` and `Pick` joined to the span's by S8; (b) the span's record
  widened with a level and a class, and no `fork` kind; (c) S6's six fields unjoined. (b) drops the kind
  this unit carries and AC8 names; (c) is one ranking written twice with nothing comparing them. RESOLVED
  (agent, 2026-12-26, delegated): (a). options: (a) > (c) · pick: (a) · admitted-by: principle.p18 ·
  widens: none · relaxes: none
- **F5 — How is an untyped kind registered before its first record?** The registry check reds the empty
  home of an untyped `fields` row and the `unarmed` key on one. Options: (a) S14, the key admitted there;
  (b) form `header`, which the check never grades, both rows written by hand; (c) the rows land with a
  build's first record. (b) leaves a feature design's fields graded by nothing and drops the unarmed lines
  AC8 reads; (c) fails AC8, since no build writes one here. (a) moves the memory-tree kit's own gate, a
  carrier (veto 2), and is the one option that keeps AC8. RESOLVED (agent, 2026-12-26, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: `check_record_kinds`'
  refusal of `unarmed` on an untyped row, kept wherever the row grades a record
- **F6 — May the decompose item's stand-in leave with no reader entry?** TOOL-dIndexedDesign-1 S7 rules
  that a row goes only in the landing that adds its item's entry to `WITNESS_READERS`. Options: (a) land the
  entry with the deletion; (b) keep the row, as TOOL-dIndexedDesign-46 S12 keeps unit 38's. (b) fails AC8,
  which reds a surviving stand-in. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) · pick: (a) ·
  admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 8, gap-flow-01, flow FL-D2 to FL-D6,
  flow-steps:235-243, v2 P17, P18 and its `[policies]` row, scout C's row for this unit, and the parent
  rows of TOOL-dDeclaredLoop-12, -13, -24 and TOOL-dTotalRecall-1; part 1 of 2 by §8 F1.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from edges of TOOL-dIndexedDesign-32, TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-40 and TOOL-dIndexedDesign-42, promoted by the round-1 spec audit of
  units 31 to 38; nothing else moved.
- rev-4 · 2026-11-05 · §2 preamble, S1, S4, S6 · §3, its Edges · §4 "The registry rows", Files
  touched · AC8 · the three registrations carry the `--purpose` TOOL-dTotalRecall-16 S2 requires and
  the columns TOOL-dTotalRecall-18 S1 requires, set through its landed verb, `fields` for feature-design
  and fork with TOOL-dTotalRecall-42 S2's `unarmed`, `rows` for the roster; the `hand` non-goal stands
  on TOOL-dTotalRecall-1 §4's ground, no door promised; the shared-files paragraph names unit 2's
  earlier arming, rows 42 and 43 of `2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck`, by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md;
  S11 · §3 its Edges · §4 "What it does not check" · AC8 · `item.design.decompose`'s `returns` reads
  `record-kind.feature-design@1` in TOOL-dDeclaredLoop-24's versioned form, and AC8 reds a `returns`
  with no `@<n>`; its `[[record-version]]` row is placed in no unit's pass, since `feature-design` is
  untyped (TOOL-dIndexedDesign-32 S2) and has no `build_records.py` kind row to hash, the pin returned
  to the main loop, row 99's class, and by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md
- rev-5 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-6 · 2026-12-04 · §2 preamble, S11, S13 · §3 Edges · §4 What it does not check, Inventory, Files touched · §6 AC8, AC10 · §7 · the landed preconditions re-cite `tools/memory-tree/record_kinds.py#add_record_kind` and `tools/loop/loop.toml` and drop the wait, and S13 admits an untyped kind's `[[record-version]]` row in `tools/loop/loop_items.py#check_record_versions` and adds `record-kind.feature-design`'s, so S11's `@1` pin is served inside this build, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 11, 12.
- rev-7 · 2026-12-26 · §1 · §2 preamble, S1, S4, S6 to S14 · §3, its Edges · §4 Evidence, The registry rows, Inventory, Files touched, Alternatives rejected · AC4, AC5, AC8, AC9 · §7 · §8 F4, F5, F6 · §10 · a fork record now sits in the section 8 span, so S8 joins the file's ranking and pick to it; the factory takes its columns as flags and writes no `rows` row; the registry check refuses `unarmed` on an untyped row, which S14 lifts; the stand-in leaves only with a `WITNESS_READERS` entry; M2's clause is priced against the spent budget; the leg line gains `marker contracts`, `record-kinds`, `docs`, `govkit selftest`, `loop transition tables` and `loop position fixtures`; the Edges gain the consumes-from TOOL-dIndexedDesign-1 for `WITNESS_READERS`, and S12's blank key owes a ledger row and a widen record, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-8 · 2026-12-27 · §2 S1, S2, S4, S5, S6, S8, S10, S12, S13 · §3 Edges · §4 Inventory, Migration, Rollout, Files touched · §5 user docs · AC4, AC6 · §7 · §10 · folds `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-600`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-601`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-602`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-603`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-604`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-605`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-606`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-607`, `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-608` against the pass commits e08cb772ce and a6b9a37be2: both tokens join the untyped head here; the cutoff ships blank; a write is held inside its boundary; the fork join refuses a doubled record, an open fork's record and an unlisted class; each state AC2, AC3, AC4 and AC6 read is a plant of its own; Files touched gains the pages and the renders that follow, the mirror among them, and no kit version moves; §7's leg line gains `check-wiring self-test`, which the agent files trip; no lexicon surface grades a flag; the roster's purpose cites no section, by `2026-12-26-prompt-TOOL-dIndexedDesign-32-fold`.
- rev-9 · 2026-12-27 · §2 S5 · folds `2026-12-27-build-TOOL-dIndexedDesign-8-deviation-654` against the pass commit 10dfe6bade: the boundary check grades a planned root file and names each word it cannot grade, by `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.

## 10. Reuse audit

The seams extended are `read_spec_edges` and `read_spec_writes` of `tools/memory-tree/design_lib.py`,
`tree_lib.read_bindings` for the records, the record-kind factory (TOOL-dTotalRecall-1 S9), the item rows
and stand-ins (TOOL-dDeclaredLoop-12 S2, -13 S8), and check 12's F-item grammar, twinned through the
marker-contract table rather than imported; each verified at `04fefcde5c`. Scout C's citations held at
`4bf0f400d`. `python tools/codebase-map/reuse_lookup.py "declare a feature's interfaces between its units
and join each resolved fork to a record"` (retired since by TOOL-dLinkedLibrary-3) ranked name stems
(`resolve`, `records`, `units`, `resolve_kit_dir`, `declares`); none declares an interface or joins a fork,
and scout C's second probe found only `govkit` `classify_row` and `census.classify`, which classify
unrelated rows, so no existing seam fits the feature record or the fork join and S2, S5, S7 and S8 add them
beside the readers they call. PLAY-dOrderedCharter-36 S5's widening classifier is part 2's seam, not this unit's.

Recall terms used: `python tools/memory-recall/query.py "how does design decompose a build into features with declared interfaces and resolve forks by policy" --terms "feature level feature design interfaces producer consumers contract decompose fork record design.forks roster"`
