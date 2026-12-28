# TOOL-dIndexedDesign-13 — the reuse scout's return under M1c's contract: the `seams` record, its caps and MUST definition, read once and its seams handed on as rows

**Status:** CLOSED · rev-7 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams tooling · order 9 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0395@07a81090 whole
**Carries:** node:item.design.seams
**Carries:** node:record-kind.seams

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-b.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-b.md) | research | TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-1 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-13-deviation-131.md](../build/2026-11-05-build-TOOL-dIndexedDesign-13-deviation-131.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-13-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-deviation-558.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-deviation-558.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-deviation-559.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-deviation-559.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-deviation-560.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-deviation-560.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-deviation-562.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-deviation-562.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-deviation-563.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-deviation-563.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-13-widen-13.md](../build/2026-12-26-build-TOOL-dIndexedDesign-13-widen-13.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-13-deviation-710.md](../build/2026-12-27-build-TOOL-dIndexedDesign-13-deviation-710.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-13-widen-43.md](../build/2026-12-27-build-TOOL-dIndexedDesign-13-widen-43.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md) | research | TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-37 |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-13-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-13-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-13-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-13-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-13-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-13-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-13-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-13-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

gap-design-11 (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`, Register):
the reuse scout's return is unspecified: no cap, no MUST definition, no census and no unmet needs.
TOOL-dLinkedLibrary-2 has landed the scout's house index and a record with a `## Matches` section, which
`tools/roles/agents/gov-reuse-scout.agent.md` now returns, one free line per match and nothing more.
This unit widens that record to the contract aScoutedSeam measured and the owner adopted as NT-10
(`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-night-pass-two.md`,
"Point 2"): needs and a concrete sketch before the search, the anchors resolved, a convention census, at
most twelve seams and five MUSTs, a MUST defined as an existing implementation that new code would
duplicate, the unmet needs, and the MUST and SHOULD seams handed on as rows.

## 2. Scope (IN)

Build-run precondition this unit calls and does not build: the tag bundle as TOOL-dIndexedDesign-12 routes
it (`bundle`).
Landed, and called here, not built: `tools/codebase-map/house_index.py`, its `STEPS` text and its record
grade `derive_scout_grade`; the scout's record with its one reader
`tools/memory-tree/tree_lib.py#read_reuse_scouts` and `python gen_build_index.py --reuse-scouts <slug>`
(TOOL-dLinkedLibrary-2 S2, S3, S5, S6, S7); the record-kind factory
`tools/memory-tree/record_kinds.py#add_record_kind`; the `[[item]]` rows of `tools/loop/loop.toml` and
their loader `loop_lib.py --check`; and the `upstream` field of `tools/loop/item-schema.toml` with its
`## Establishes` rows (`tools/loop/README.md`) and its `finding` rule
(`tools/loop/upstream.py#check_upstream_rows`, which `loop_items.py check` calls).

Shared file the build run sequences: `tools/loop/loop.toml`. S6 below is built on `item.design.decompose`'s
row as it stands, its `probe` stand-in route kept: TOOL-dIndexedDesign-8, whose S11 arms that row, is held
for the owner, and the two edits touch different fields of it. TOOL-dIndexedDesign-20 S10, at this unit's
order 9, arms the `input`, `reentry` and `inventory` rows.

- **S1** — The record kind `seams`, tag `record.seams`, registered by `python record_kinds.py new seams
  --tag record.seams --writer hand --check "memory hygiene" --field Index --purpose "a reuse scout's
  return: needs, sketch, anchors, census, up to twelve seams and five MUSTs, unmet needs, seams as
  rows"` (I15), within `PURPOSE_BYTES`, 120 bytes (PINNED there), with the flags `new` requires beside it:
  `--layer layer.memory --home "memory/builds/*/build/*-reuse-scout*.md" --lifecycle append-only --reader
  task:reuse`, the key whose block TOOL-dLinkedLibrary-2 S7's slot renders from the record. Its schema is
  the `fields` form `--field` writes, and its id-rule, which `new` leaves empty for an untyped kind, is set
  by hand to the landed name `<date>-build-<unit id>-reuse-scout[-<x>].md`. `new` re-renders the kind region
  of `tools/memory-tree/HYGIENE.template.md`, and `memory/HYGIENE.md` follows. Each record is now bound
  `**Serves:** seams <ids>` with its `**Index:** <sha8>` line. A `-reuse-scout` record bound `research`,
  every one in the tree but an unbound one, matches the home and is read as TOOL-dLinkedLibrary-2 reads
  it; the registry check counts it `other-kind`, by its Serves kind, so the home reads neither empty nor
  graded by it, and the row needs no `unarmed` key. The unbound one,
  `2026-12-22-build-TOOL-aCountedHours-3-reuse-scout.md`, is graded for its `**Index:**` line, which it
  holds. `writer` stays `hand`. Observed by AC6.
- **S2** — The return grammar, sections in M1c's order (I10, refined in §4 "The return"): `## Needs`,
  `## Sketch`, `## Anchors`, `## Census`, `## Matches`, `## Unmet`, `## Bug classes`, `## Establishes`.
  `## Matches` keeps TOOL-dLinkedLibrary-2's heading and takes TOOL-aScoutedSeam-1 §4's line spelling,
  with one field added, the sketched component a MUST would duplicate. `## Bug classes` is a slot this
  unit places and does not grade: its lines, cap and arming are TOOL-dIndexedDesign-14's. Observed by AC1.
- **S3** — The one reader. `tools/memory-tree/tree_lib.py#read_reuse_scouts` today returns
  `(path, ids, index sha8)` for a record bound `research` alone, and passes over one bound any other kind. It
  admits `seams` beside `research` and returns a fourth member, the sections parsed, `{"needs", "sketch",
  "anchors", "census", "matches", "unmet", "bug_classes", "establishes"}`, a match as `{binding, path,
  symbol, how, duplicates, not}`, or None for a `research` record. Its one importer,
  `tools/memory-tree/gen_build_index.py`'s `--reuse-scouts` branch, unpacks three members and takes the
  first three, so the CLI's printed lines, which `house_index.py` parses for the slot and for
  `--graded-scouts`, are unchanged. A MUST or SHOULD line opens `- `, as `derive_scout_grade` reads a match
  line, so the slot and the driver's `reuse-probed` item grade a `seams` record with no edit. Units 4 and
  14 read the sections here and nowhere else. Observed by AC1.
- **S4** — The caps. `MATCH_CAP = 12` and `MUST_CAP = 5` beside the reader in `tree_lib.py`, PINNED from
  M1c's return cap
  (`memory/builds/aScoutedSeam/build/2026-10-11-build-TOOL-aScoutedSeam-1-6-m1c-sketch-scout.js`) and `MUST_CAP`, 5, of
  TOOL-aScoutedSeam-1 §4 "The return contract", a WONTDO spec whose header names this unit its
  successor for the contract.
  Observed by AC2.
- **S5** — The grader, `check_reuse_scout(rec, root)` in `tree_lib.py`, each finding naming the record
  and the line: a section missing, repeated or out of order; `## Needs` outside 3 to 10 lines or `## Sketch`
  outside 6 to 15, M1c's step-2 ranges; an `## Anchors` path absent at the record's `**Index:**` sha;
  in every section but `## Bug classes`, a line outside its grammar, or an empty section with no `none`;
  more than `MATCH_CAP` matches, more than `MUST_CAP` MUSTs, or a SHOULD before a MUST; a MUST that
  duplicates nothing, by either test of §4 "A MUST"; and a MUST or SHOULD with no `## Establishes` row,
  a row with no match, or a row whose text is not its match's. CLI `python gen_build_index.py
  --reuse-scouts <slug> --check`, exit 1 on a finding, 0 on none, 2 on a record it could not read, its last
  line counting graded and `research` records. Observed by AC2, AC3, AC4 and AC5.
- **S6** — The rows. Each MUST and SHOULD match has one row under `## Establishes`, `- seam-<n> · seam ·
  <path> :: <symbol>`, `<n>` its match's position, in TOOL-dDeclaredLoop-29 S3's grammar and closed
  kind set. `item.design.decompose`'s row in `tools/loop/loop.toml` gains `upstream = [{ item =
  "item.design.seams" }]`, gate `record`, so `derive_upstream_rows` hands each row to the decompose
  item; no entry is `measured` (TOOL-dDeclaredLoop-29 S2). Since its `upstream` is now non-empty, the
  same row gains the outcome `finding` in its closed `outcomes`, or `loop_items.py check` refuses the row,
  and a route for it in its inline `routes` table, or `loop_lib.py --check` refuses the unrouted outcome.
  The file's `upstream` comment, "No gov row carries it", goes. The route is the item its
  decomposed outcome takes, `finding = "item.design.overlaps"`: on a `record` edge a finding is recorded
  and the return stands (TOOL-dDeclaredLoop-29 S6, S8), so a bypassed seam moves the build on as a
  decomposition does, and gates nothing (§4 "Rollout"). Its other outcomes and routes stay as
  TOOL-dDeclaredLoop-12 transcribed them. Observed by AC4 and AC7.
- **S7** — The item names its program. The `by` of `item.design.seams`'s `witness` in
  `tools/loop/loop.toml` names `--reuse-scouts --check` and its row gains `returns = "record-kind.seams"`;
  its other fields stay as TOOL-dDeclaredLoop-12 transcribed them. It holds no `[[stand-in]]` row and never
  did, since those rows stand for the transition tables' items alone. Observed by AC7.
- **S8** — The bar grades it. A new hygiene check 32 (§8 F4), "a seams record conforms to the scout's
  return", delegated to `gen_build_index.py --reuse-scouts --check` over every build, printed and verdicted
  as check 31 delegates its join: each line under a `memory-hygiene: check 32:` prefix on exit 0, `fail 32`
  on 1 and on any other exit. It is written into the check catalogue of
  `tools/memory-tree/HYGIENE.template.md`, rendered to `memory/HYGIENE.md`, and into the check count and
  list of `tools/memory-tree/README.md`; under `--staged` it grades the staged `seams` records alone, since
  each is graded by its own text and the tree at its sha. Observed by AC5.
- **S9** — The scout is told. The `STEPS` text of `tools/codebase-map/house_index.py`
  (TOOL-dLinkedLibrary-2 S3) gains a fourth, final Return step: the eight sections in order, the two caps as numbers, the MUST and SHOULD definitions of
  §4, one `## Establishes` row per MUST and SHOULD, and, for each anchor the request names as a tag,
  the anchors step reading its bundle as `bundle` arrives from TOOL-dIndexedDesign-12, by
  `derive_tag_bundles(tags, root)` in `design_lib.py`.
  `gov-reuse-scout.agent.md`'s closing paragraph, which today asks for a `## Matches` section and the index
  line, names the `seams` record's eight sections in place of that line shape; its `return:` keys,
  `outcome`, `matches`, `index`, `seam` and `evidence`, stay. Its static block, the role file's render,
  stays inside its front matter's `budget`, 19 bytes away today (PINNED at `04fefcde5c`), or the edit
  raises that key, since the roles check reds a role over its budget whose source grew. `.claude/agents/gov-reuse-scout.md`, `.claude/roles.json` and
  `tools/roles/README.md` re-render. The `reuse` entry's `enforced-by` in `tools/roles/workflows.toml`,
  "none" today, names check 32. `help/reuse.md`, TOOL-dLinkedLibrary-2's page, restates "What the scout
  returns" with the eight sections and the caps. Observed by AC8.
- **S10** — The ask, so no third grammar lands: served. The main loop filed it as TOOL-dIndexedDesign-24,
  and it is CLOSED: TOOL-aScoutedSeam-1 was retired WONTDO unbuilt, superseded by TOOL-dLinkedLibrary-2 and
  this unit, so nothing is left to file (§8 F5). NOT OBSERVED by a criterion: this unit builds nothing for
  it.

## 3. Non-goals (OUT)

- The house index, its sections, its slot, its record grade and the scout's record name:
  TOOL-dLinkedLibrary-2, landed.
- The bug classes: what `## Bug classes` lists, `BUG_CLASS_CAP`, the replay that arms it and its
  retirement are TOOL-dIndexedDesign-14's; this unit only places the section.
- The §10 check that a spec's reuse audit cites a recorded probe: TOOL-dIndexedDesign-4, which reads S3.
- The diff-time reuse check and its rows (`build.reuse-check`): dScopedBuild.
- The tag bundle's reader and its stand-in: TOOL-dIndexedDesign-12; S9 only tells the scout to read it.
- Demoting a sixth MUST to SHOULD as TOOL-aScoutedSeam-1's harness does: no harness runs this scout's
  return, so a return past a cap is refused and the scout re-returns.
- Re-shaping the existing `research`-bound scout records: they stay as written.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-12` — `bundle`, `derive_tag_bundles`, the tag bundle the anchors step reads for a tag the request names; without it the step reads paths only and says so
- **hands-off** `TOOL-dIndexedDesign-4` — `read_reuse_scouts`, the widened reader whose parsed `seams` record the §10 arm checks a spec's outcome against
- **hands-off** `TOOL-dIndexedDesign-14` — `read_reuse_scouts`, the widened reader, and the `## Bug classes` slot S2 places, whose lines, cap and arming are that unit's
- **hands-off** `TOOL-dIndexedDesign-33` — the `seams` kind of S1, bound: this unit adds it to `RECORD_KIND_TOKENS` as an untyped kind and names it in the hygiene guide's kind list, since `read_bindings` reads a record under a token outside that tuple as malformed, so that unit's S1 is served here (report id 20, HIGH)
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 10 and 45, each a scope item of that batch unit

## 4. Design

### Evidence

Read at `04fefcde5c`.

- The role returns a `## Matches` section, one `- <seam path or entry tag> — <need> — <how>` line per match
  or `none`, then the index's `**Index:**` line (`tools/roles/agents/gov-reuse-scout.agent.md`);
  `reuse-lookup.agent.md` is deleted (TOOL-dLinkedLibrary-3 S1).
- The `reuse` workflow runs no harness and is enforced by nothing (`tools/roles/workflows.toml`, its
  `reuse` entry).
- Hygiene checks run to 31, "a red fix has its record", which TOOL-aNimbleMend-9 landed after this spec
  minted that number.
- M1c's schema asks for `needs`, `sketch`, `census`, `seams` and `unmet`, each seam with `binding` MUST
  or SHOULD and `not`, and caps seams at 12 (PINNED in
  `memory/builds/aScoutedSeam/build/2026-10-11-build-TOOL-aScoutedSeam-1-6-m1c-sketch-scout.js`).
- TOOL-aScoutedSeam-1 §4 spells `- MUST <repo>:<path> :: <symbol> — <how>[; not <stale copy>]` ("Data
  model") and defines a MUST as an implementation the build would duplicate or bypass, its `how` naming
  the duplicate ("The return contract").
- TOOL-dDeclaredLoop-29 S3 closes the row kinds at `seam`, `criterion`, `interface`, `fork`, `finding`,
  `repair`, a row id one tag segment.

### The return

```markdown
**Serves:** seams TOOL-tFix-1
**Index:** 1a2b3c4d

## Needs
- <need>
## Sketch
- c1 — <component a builder would write>
## Anchors
- <named thing> — <path>[ :: <symbol>]
## Census
- <choice>: <majority> (<n> of <m>)
## Matches
- MUST <path> :: <symbol> — <how> · duplicates c<n>[; not <stale copy>]
- SHOULD <path> :: <symbol> — <how>[; not <stale copy>]
## Unmet
- <need> — searched <what>
## Bug classes
## Establishes
- seam-1 · seam · <path> :: <symbol>
```

Two refinements of I10's proposed spelling, both this unit's as its owner: sketch lines carry an id
`c<n>`, and a MUST carries `· duplicates c<n>`. `<repo>:` is dropped from TOOL-aScoutedSeam-1's
spelling because the scout searches one tree. A section with nothing to say holds the single line
`none`, so an empty section and a forgotten one differ.

### A MUST

A MUST duplicates nothing, and is a finding, when either test holds: its `duplicates c<n>` names no
`## Sketch` line, so no component a builder would write is shown to duplicate it; or its `<path>` is
absent at the record's `**Index:**` sha, or present without `<symbol>` in it, so no existing
implementation stands behind it. The first is the clause's definition made checkable; the second is
"existing". What neither test sees: whether the sketched component really is what the implementation
does, which the closing review and dScopedBuild's reuse check read.

### What it does not check

A seam the scout missed; whether a SHOULD fits its need; whether the census counted real siblings; and
a `research`-bound scout record.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_reuse_scout`, `MATCH_CAP`, `MUST_CAP` | function, constants in `tree_lib.py` | `py.function`, `py.constant`, asked at the pass |
| `--check` on `--reuse-scouts` | flag of `gen_build_index.py` | `cli.flag`, asked at the pass |
| `seams` | record kind, a row of `record-kinds.toml` | none |
| `## Needs`, `## Sketch`, `## Anchors`, `## Census`, `## Unmet`, `## Bug classes`, `## Establishes` | return sections | none |
| `c<n>`, `seam-<n>`, `duplicates` | sketch ids, row ids, the MUST field | none |
| check 32 | hygiene check | none |

### Migration

None: the `research`-bound scout records of every build stay ungraded, and the first `seams` record is the
first graded one.

### Rollout

Live at landing. The decompose item's `upstream` entry sits at `record`, so rows are handed on and
answered and gate nothing until a measurement moves the edge.

### Files touched (estimate)

- `tools/memory-tree/tree_lib.py`, `tools/memory-tree/gen_build_index.py`: S3, S4, S5
- `tools/memory-tree/record-kinds.toml`: S1, written by the factory, its id-rule by hand
- `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`: S8; and in the
  suite, the repair of the legs TOOL-dIndexedDesign-6 left red: its agreement arm asserts the whole signature of
  check 12's agreement branch, and that arm's loop matches each text with a pattern test, not a here-string
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: S1's kind region, S8
- `tools/memory-tree/README.md`: S3, S8
- `tools/codebase-map/house_index.py`, `tools/codebase-map/selftest.py`: S9
- `tools/roles/agents/gov-reuse-scout.agent.md`, renders `.claude/agents/gov-reuse-scout.md`,
  `.claude/roles.json` and `tools/roles/README.md`: S9
- `tools/roles/workflows.toml`, `help/reuse.md`: S9
- `tools/loop/loop.toml`: S6, S7
- `tools/loop/README.md`, and the comment of `tools/loop/item-schema.toml`: S6, each ceasing to say that no gov
  row carries `upstream`
- `.claude/agents/gov-spec-writer.md`: rendered over the spec format earlier units moved, since the agents
  render writes every stale file
- `memory/project/shell-role.txt`, and its widen record in `memory/builds/dIndexedDesign/build/`: the row of each
  shell file grown here
- `memory/guides/SESSION-KICKOFF.md`: its audit stamp alone, since the kickoff manifest watches the hygiene
  engine; its body stands

### Alternatives rejected

- **TOOL-aScoutedSeam-1's `## reuse` section as the grammar** — lost to the parent rule: a parent's
  `## Matches` and its reader exist in TOOL-dLinkedLibrary-2, and a second heading is a second grammar
  for one return · `memory/builds/dIndexedDesign/build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-b.md`
- **The caps in `house_index.py`, as I10 proposed** — lost to the kit boundary: the grader sits beside
  the one reader in the memory-tree kit, which may not import the codebase-map kit; the index's Return
  step spells the numbers and the hygiene suite holds them equal to the constants · `tools/memory-tree/kit.toml`, its `requires`
- **Grading by the presence of `## Needs`** — lost to the vacuous selector: a return omitting the
  section escapes the grader; the kind token selects the population instead · BUILD-METHOD M3's
  counter-rule
- **Demoting past the cap, as aScoutedSeam's harness does** — lost to the clause: "at most five MUSTs"
  is a property of the return, and no harness stands between this scout and its record ·
  TOOL-aScoutedSeam-1 §2

## 5. Production-readiness checklist

- security — reads tracked records and runs `git cat-file` and `git show` with argv lists at a sha the
  grader validates as hex; the record's text is data, never a command.
- perf / scale — one pass per `seams` record, one batched `cat-file` per record for its paths.
- error / empty / loading states — exit 2 naming an unreadable record or an unresolvable `**Index:**`
  sha; `none` lines; the population line counts `research` records passed over.
- observability — each finding names its record, section and line.
- risks — a scout re-returns when it overruns a cap; the Return step states the caps it is graded on.
- testing — each grader case planted red and its twin green; the parse; the caps' parity with the
  index's Return step.
- migration — none.
- user docs — `help/reuse.md`, TOOL-dLinkedLibrary-2's page, gains the return's sections (S9); check
  32's catalogue entry (S8).

## 6. Acceptance criteria

- **AC1** — When `python -c` calls `tree_lib.read_reuse_scouts` on a scratch build holding one
  conforming `seams` record, it returns each of the eight sections, a MUST match as `binding`, `path`,
  `symbol`, `how`, `duplicates` and `not`, and the record's `**Index:**` sha; and `python
  gen_build_index.py --reuse-scouts` over the same build prints the record's three TAB fields as it does
  for a `research` one.
  Red when: a section or a match field is dropped, or the CLI's line gains a field.
- **AC2** — When `python gen_build_index.py --reuse-scouts tFix --check` runs over a record with 13
  matches, it exits 1 naming `MATCH_CAP`; over one with 6 MUSTs, it exits 1 naming `MUST_CAP`; over one
  with 12 matches of which 5 are MUST, it exits 0.
  Red when: either cap is passed, or the record at both caps is a finding.
- **AC3** — When the same command runs over a record whose MUST reads `· duplicates c9` with no `c9`
  sketch line, it exits 1 naming the MUST; over one whose MUST's `<symbol>` is absent from its path at
  the record's `**Index:**` sha, it exits 1 naming the path and symbol; over the conforming record, 0.
  fixture: the scratch build commits the MUST's file and passes that commit as the sha.
  Red when: a MUST that duplicates nothing passes either test.
- **AC4** — When the same command runs over a record whose second MUST has no `## Establishes` row, it
  exits 1 naming `seam-2`; over one with a row of kind `finding`, it exits 1 naming the kind.
  Red when: a match leaves no row, or a row outside the `seam` kind passes.
- **AC5** — When `bash check-memory-hygiene.sh --only 32` runs over a scratch tree holding a `seams`
  record with sections out of order, it fails check 32 naming the record; over this tree at landing it
  passes and prints the count of `research` scout records it passed over.
  Red when: the misordered record passes, or a `research` record is graded.
- **AC6** — When `python record_kinds.py --check` runs at the pass tip, it lists `seams` with tag
  `record.seams`, form `fields` with field `Index`, home `memory/builds/*/build/*-reuse-scout*.md`,
  writer `hand`, check `memory hygiene` and its purpose, and exits 0; and `python gen_build_index.py
  --reuse-scouts dIndexedDesign` still prints the four scout records of this build.
  Red when: the row is missing or lacks a column the registry check requires, or a `research` record
  leaves the reader's list.
- **AC7** — When `python tools/loop/loop_lib.py --check` runs at the pass tip, it exits 0 having loaded
  every item, and `loop_items.py check` prints `loop: upstream edges · 1 record · 0 measured`; a `python
  -c` `tomllib` read of `loop.toml` finds no `[[stand-in]]` row naming `item.design.seams`, as at base, the
  `by` of that item's `witness` naming `--reuse-scouts`, and `item.design.decompose`'s
  `upstream` holding `item.design.seams` at gate `record`, its `outcomes` holding `finding` routed to
  `item.design.overlaps`; and in a copy of `tools/loop/` whose `loop.toml` drops that route,
  `loop_lib.py --check` exits 1 naming `item.design.decompose`.
  Red when: the witness names no scout check, the upstream entry is absent or `measured`, or the row
  carries `upstream` with no `finding` route and the loader reads it green.
  fixture: the copy under `%TEMP%`, written by the pass, beside a copy of the kits the loader resolves.
  figure: one upstream edge is DERIVED from gov's rows, none of which carries the field at base.
- **AC8** — When `python house_index.py --out <scratch>/hi.md` runs, its `## Steps` holds a Return step
  naming the eight sections, `12` and `5`, which equal `tree_lib.MATCH_CAP` and `tree_lib.MUST_CAP` read
  by `python -c`; `grep -n "## Needs" gov-reuse-scout.agent.md` finds the body's return paragraph, and the
  static block `roles_lib.render_static_block` composes for the role, CR stripped, is at most the `budget`
  its front matter declares; `grep -n "MUST_CAP" reuse.md` finds the help page's section.
  Red when: a number disagrees with its constant, the block overruns its budget, or the page is silent.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `build-index selftest` · `kit/dogfood doc parity` · `policy fixtures` · `tier2-review self-test` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `check-wiring self-test` · `roles catalogue` · `roles render wiring` · `roles render selftest` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `branch-guard self-test` · `drift-audit selftest` · `scratch-guard self-test` · `govkit selftest` · `answered-calls self-test` · `spawn-guard self-test` · `record-kinds` · `loop definition` · `loop item kind` · `loop upstream fixtures`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC2 AC3 AC4 AC5 · check 32 over scratch builds holding each grader plant and its conforming twin, staged by dropping the MUST's sketch line · none
New arm: tools/codebase-map/selftest.py · covers AC8 · the Return step's caps against the grader's constants, staged by changing one number · none

## 8. Open questions

- **F1 — Where does the return contract live, and which grammar?** Options: (a) widen
  TOOL-dLinkedLibrary-2's record and `## Matches` with TOOL-aScoutedSeam-1's line spelling, the grader
  beside the one reader; (b) adopt TOOL-aScoutedSeam-1's `## reuse` section whole; (c) a new record
  beside the scout's. (b) is not a parent's and puts a second grammar beside a parent's; (c) is a third.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the most feature-rich survivor and the reuse of
  the parent's reader.
  grants: PLAY-dClosedLoop-3 the scout's return contract and its role body. widens: none · relaxes: none
- **F2 — Does the bar grade the return?** Options: (a) a hygiene check, delegated to the generator as
  check 29 is; (b) the CLI only, as the item's witness; (c) inside TOOL-dIndexedDesign-4's §10 arm. (b)
  leaves the record kind's `check` column naming a leg that grades nothing; (c) grades only a record a
  spec cites. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, check 31, the number minted here;
  grants: PLAY-dClosedLoop-3 the hygiene gate gains check 31. widens: none · relaxes: none
- **F3 — The third grammar.** TOOL-aScoutedSeam-1 (SPECCED, not an ancestor) would land `## reuse`
  beside this record. Options: (a) an ask in aScoutedSeam's `BACKLOG.md`; (b) an edit of its spec,
  which the brief forbids; (c) nothing. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3. Ask for
  the main loop to file, target build aScoutedSeam: "TOOL-aScoutedSeam-1 S5's `## reuse` section would
  be a third grammar for the scout's return, which TOOL-dIndexedDesign-13 lands as the `seams` record's
  `## Matches` in TOOL-aScoutedSeam-1 §4's line spelling" · accept TOOL-aScoutedSeam-1 S5 re-pointed to
  render from the `seams` record through `read_reuse_scouts`, or retired, before aScoutedSeam builds.
  widens: none · relaxes: none
- **F4 — Which number does the check take, now that 31 is the red-fix join?** Options: (a) 32, the next
  free one; (b) an arm of check 21, which grades recordings' bindings; (c) renumber the red-fix join. (b)
  puts a content grade under a binding check and gives the kind no check of its own; (c) moves a landed
  number other records cite. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — What is left of F3's ask?** TOOL-aScoutedSeam-1 is WONTDO, superseded by TOOL-dLinkedLibrary-2 and
  this unit, and the ask, TOOL-dIndexedDesign-24, is CLOSED on that. Options: (a) nothing, S10 kept as
  served; (b) a second ask against another build. (b) has no target: no other spec lands a grammar for the
  scout's return. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) · pick: (a) · admitted-by:
  principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 13, gap-design-11, night pass two point
  2, M1c's scout schema and checklist, TOOL-aScoutedSeam-1 §4, TOOL-dLinkedLibrary-2 S3, S5 and S6,
  TOOL-dDeclaredLoop-29 S1 to S4, and scout B's row for this unit.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from edges of TOOL-dIndexedDesign-33, TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-11-05 · §2 preconditions, S1, S6 · AC6, AC7 · S1's `new seams` gains the `--purpose`
  TOOL-dTotalRecall-16 S2 requires, a glob home and the columns TOOL-dTotalRecall-18 S1 requires, and
  AC6 reds a missing column; S6 gives `item.design.decompose` the `finding` outcome and its route that
  TOOL-dDeclaredLoop-29 S7 requires of a row with `upstream`, and AC7 runs the loop loader over the
  row, by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md; S1 · S1's
  `--purpose` falls from 137 bytes to 117, under TOOL-dTotalRecall-16 S1's 120-byte cap, keeping every
  section of the return and its caps, no AC quoting it, and by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md
- rev-4 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, `drift-audit selftest`, `scratch-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-04 · §2 preamble · §6 AC6, AC7 · the landed preconditions, dTotalRecall's and dDeclaredLoop's, and the two fixture lines re-cite `tools/memory-tree/record_kinds.py#add_record_kind`, `tools/loop/loop.toml`, `tools/loop/item-schema.toml` and `tools/loop/upstream.py` and drop the wait; dLinkedLibrary's stay preconditions, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 22.
- rev-6 · 2026-12-26 · §1 · §2 preamble, S1, S3, S4, S6 to S10 · §3 · §4 Evidence, Inventory, Migration, Files touched, Alternatives rejected · §5 · AC1, AC5, AC6, AC7, AC8 · §7 · §8 F4, F5 · §10 · TOOL-dLinkedLibrary-2 and -3 landed, so the scout's record, reader, index and role are read as code; check 31 is taken, so this one is 32; the factory takes its columns as flags; `item.design.seams` holds no stand-in row; the role's ceiling is its `budget` key; TOOL-aScoutedSeam-1 is WONTDO and S10 is served; the leg line gains `govkit selftest`, `answered-calls self-test`, `record-kinds` and three loop legs, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-7 · 2026-12-26 · §2 preamble, S5 · §3 Edges · §4 Files touched · folds
  `2026-12-26-build-TOOL-dIndexedDesign-13-deviation-558`,
  `2026-12-26-build-TOOL-dIndexedDesign-13-deviation-559`,
  `2026-12-26-build-TOOL-dIndexedDesign-13-deviation-560`,
  `2026-12-26-build-TOOL-dIndexedDesign-13-deviation-562` and
  `2026-12-26-build-TOOL-dIndexedDesign-13-deviation-563`: the `seams` token and its line in the guide's kind
  list are added here; the grader holds every section's lines but the bug classes' to their grammar, and
  refuses a repeated section and a row whose text is not its match's; the pass repairs the agreement arm of the
  memory-hygiene suite; S6 is built on the decompose row before TOOL-dIndexedDesign-8 arms it; Files touched
  names the loop kit's README and item schema, the spec writer's agent file, the shell-role ledger with its
  widen record and the kickoff manifest's audit stamp.

## 10. Reuse audit

The seams extended are TOOL-dLinkedLibrary-2's record and its reader,
`tools/memory-tree/tree_lib.py#read_reuse_scouts` over `read_bindings`, its `STEPS` in
`tools/codebase-map/house_index.py`, the record-kind factory (TOOL-dTotalRecall-1 S9), and
TOOL-dDeclaredLoop-29's `## Establishes` rows and `upstream` field; each verified in landed code at
`04fefcde5c`. Scout B's row held at `4bf0f400d`, before the role's return moved.
`python tools/codebase-map/reuse_lookup.py "grade a reuse scout's return sections against caps and parse
them for later readers"` (retired since by TOOL-dLinkedLibrary-3) ranked name stems (`read`, `read_text`, `parse`, `parse_conf`,
`resolve_caps`); `resolve_caps` caps size budgets, not a return, so no existing seam fits the grader and
S5 adds it beside the parent's reader.

Recall terms used: `python tools/memory-recall/query.py "what must the reuse scout return under the M1c contract and how are its seams handed on" --terms "reuse scout return M1c needs sketch anchors census MUST SHOULD unmet establishes rows"`
