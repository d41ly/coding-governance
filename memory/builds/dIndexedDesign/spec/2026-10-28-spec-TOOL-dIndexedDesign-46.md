# TOOL-dIndexedDesign-46 — the round-1 audit of units 31 to 38: its 27 minors batched, one writer and one allocator per typed name, one predicate per question, and every vacuous criterion made to observe

**Status:** CLOSED · rev-9 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 19 · advances TOOL-dIndexedDesign-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-41-promoted-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-41-promoted-fix-return.md) | research | TOOL-dIndexedDesign-41 |
| [2026-10-28-build-TOOL-dIndexedDesign-46-deviation-461.md](../build/2026-10-28-build-TOOL-dIndexedDesign-46-deviation-461.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-46-deviation-462.md](../build/2026-11-05-build-TOOL-dIndexedDesign-46-deviation-462.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-46-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-635.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-635.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-636.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-636.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-637.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-637.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-638.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-638.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-639.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-639.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-650.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-650.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-651.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-651.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-652.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-652.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-662.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-662.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-663.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-663.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-deviation-724.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-724.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-fix-round1-2.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-fix-round1-2.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-fix-round1.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-fix-round1.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-red-fix-7.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-red-fix-7.md) | red-fix | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-37 |
| [2026-12-27-build-TOOL-dIndexedDesign-46-widen-36.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-widen-36.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-widen-39.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-widen-39.md) | widen | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-41-promoted-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-41-promoted-fix-brief.md) | research | TOOL-dIndexedDesign-41 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-46-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-46-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-52 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-46-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-46-build-brief.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-2-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-2-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-3-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-3-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-4-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-4-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-5-reuse-scout.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-5-reuse-scout.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-6-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-6-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-7-builder.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-7-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-close-reds.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-close-reds.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-fix-round1-2.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-fix-round1-2.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-fix-round1.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-fix-round1.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-fold.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-fold.md) | research | — |
| [2026-12-27-prompt-TOOL-dIndexedDesign-46-seams-brief.md](../prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-seams-brief.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of units 31 to 38
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md`)
exited CONVERGED with 34 confirmed findings. BUILD-METHOD M4 promotes every MEDIUM and LOW into one batch
unit, or two only where they split into disjoint write sets by M6. They do not split:
`tools/memory-tree/design_lib.py` is written by the overlap writer (S2, S4), the diff number (S6 to S8),
the meet predicate (S10) and the fork join's closed sets (S19), which span every candidate half. This is
that one unit. Each finding is named by report id and is its own scope item, including where the report
merged ids into one item. The minors land on eight units, so this unit repairs no one unit and takes
order 19, above every unit of the build.

| Item | Sev | Id | Lands on | S |
|---|---|---|---|---|
| M1 | MED | 4 | unit 38 S2, AC2 | S1 |
| M2 | MED | 5 | unit 38 S10 | S2 |
| M2 | MED | 15 | unit 38 S10 | S3 |
| M2 | MED | 23 | unit 38 S10 | S4 |
| M3 | MED | 6 | unit 38 S36, AC27 | S5 |
| M4 | MED | 14 | unit 34 S2 | S6 |
| M4 | MED | 35 | unit 34 S2, AC3 | S7 |
| M5 | MED | 34 | unit 34 S2, AC3 | S8 |
| M6 | MED | 18 | unit 38 AC24 | S9 |
| M7 | MED | 21 | unit 37 S1, §10 | S10 |
| M8 | MED | 22 | unit 38 S3 | S11 |
| M9 | MED | 24 | unit 38 S4, AC4 | S12 |
| M10 | MED | 28 | unit 38 S18 | S13 |
| M11 | MED | 33 | unit 35 §5, S4 | S14 |
| M12 | MED | 38 | unit 38 S27, AC21 | S15 |
| M13 | MED | 39 | unit 31 S1, AC3 | S16 |
| L1 | LOW | 7 | unit 35 S5, AC1 | S17 |
| L1 | LOW | 20 | unit 35 S5, §7 | S18 |
| L2 | LOW | 8 | unit 38 S29, unit 32 S1 | S19 |
| L3 | LOW | 9 | unit 38 S22, S26 | S20 |
| L4 | LOW | 10 | unit 38 S38, AC15 | S21 |
| L5 | LOW | 16 | unit 38 S25 | S22 |
| L6 | LOW | 19 | unit 38 §1, §4 | S23 |
| L7 | LOW | 25 | unit 38 S42 | S24 |
| L8 | LOW | 29 | unit 35 §3, unit 38 S14 | S25 |
| L9 | LOW | 30 | units 35 and 38 §4, §7 | S26 |
| L10 | LOW | 40 | unit 36 AC1, AC2 | S27 |

That is 16 MEDIUM and 11 LOW findings by raw id. Ids 5, 15 and 23 share item M2, ids 14 and 35 share
M4, and ids 7 and 20 share L1. Id 33 is the lens-yield part of id 26, whose bookkeeping
`TOOL-dIndexedDesign-44` lands, and ids 14 and 35 are the `diff` side of id 12, whose `fork` side
`TOOL-dIndexedDesign-42` lands.

## 2. Scope (IN)

Every item builds at this unit's pass, on the code its unit built, unless it names an earlier act or says
what an earlier pass landed. A "ledger note" is §4's rule.

- **S1** — id 4. One population. The one reading unit 38 S2 makes, by `tier2-review.js` with
  `coverage: 'only'`, takes every roster spec that no `coverage-lens` reading pins at its header revision,
  CLOSED included. It runs after the build's landing, since the spawn guard refuses an edited harness until
  its blob is landed (unit 38 §8 F5), and the main loop commits the record. Unit 38 S2 and AC2 then name one
  population, every roster unit. Ledger note under unit 38 AC2. Observed by AC1.
- **S2** — id 5. One writer of the overlap name. `design_lib.py --overlaps --record` derives no `<n>` of
  its own. It writes the record through the factory's one writer, `tools/memory-tree/build_records.py#write_record`,
  which names the file and takes `<n>` (S8). That writer heads a record with a `**Serves:**` line of one unit,
  so the call's `place` hook widens it to every unit unit 2 S6 names. Observed by AC2.
- **S3** — id 15. The overlap record's keyed fields. Unit 38 S10's per-kind row for `overlap` requires
  `Policy`, the `design.overlap` value read, and `Read at`, the commit it read, and the `overlap` row's
  `schema` in `tools/memory-tree/record-kinds.toml` lists the two. Unit 38's pass landed both, so this pass
  leaves that file as it stood and adds the one writer behind them, S4's: the per-pair rows stay unkeyed bullets
  that the factory's `FIELD` regex does not read, passed as `write_record`'s `lines`. Ledger note under unit 38
  AC7. Observed by AC3.
- **S4** — id 23. One call for both typed writers. The overlap writer and `--reentry --write` both name
  their file through the same factory call, `write_record`, which unit 34 S2 already gives the diff writer.
  `design_lib.py` makes that call in one place, `write_typed_record`, and holds no `-<kind>-<n>.md` name pattern
  of its own. Observed by AC2.
- **S5** — id 6. The step-9 order, held without an edge. The act was the build run's, at its M2 cross-read
  ahead of this unit's order, and it did not run: neither unit 20's §3 Edges nor unit 13's names the other, at
  the commit before unit 13's pass or since. Both units are CLOSED and frozen, so this pass adds no edge, no
  `--dispatch` refusal ever bound the pair, and unit 38 AC27 stays a record. Unit 13's pass precedes unit 20's.
  Observed by AC4.
- **S6** — id 14. The diff number's scope. A diff record's `<n>` is the next number free within the
  build, the factory's collision scope (`tools/memory-tree/build_records.py#read_records`). That supersedes unit 20 S4's "the next number free for that
  unit" and unit 34 S2's sentence equating the two. Ledger notes under unit 20 AC5 and unit 34 AC3.
  Observed by AC5.
- **S7** — id 35. A fixture that tells the two scopes apart. Take a build holding
  `TOOL-tFix-1-diff-1.md`. A `--reentry --write` for a feature whose first unit is `TOOL-tFix-2` writes
  `-diff-2.md`, and neither record reads malformed. Unit 34 AC3's import grep is dropped, as a ledger
  note under it.
  **Readers:** by name: `grep -n "build_records" design_lib.py`, unit 34 AC3's observation;
  READER NOT IN TREE, because `git grep` finds it spelled only in the AC3 of
  `memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-34.md`, a record, and no
  tool, gate or guide runs it · by value: NO VALUE READERS — its output is read only by the pass that
  observes unit 34 AC3, and AC5's two-scope fixture observes unit 34 S2 in its place. Observed by AC5.
- **S8** — id 34. The allocator. Landed code serves it: `tools/memory-tree/build_records.py#write_record`
  takes `<n>` as one more than the highest `-<kind>-<n>.md` number among the files of the build's `build/`
  folder on disk, tracked or not, creates the file with exclusive create, `open(path, "x")`, and on a
  clash tries the next number, up to `MINT_RETRIES` times before it refuses. What is left here is its two
  callers, S2 and S4, so no `derive_next_record_path` is minted. Observed by AC6.
- **S9** — id 18. Unit 38 AC24's `extract_section_ref` half is observed by behaviour. Unit 7's
  instrument's M1 runs over a scratch Tier-1 spec whose `## 5. Acceptance criteria` maps to
  `section.acceptance` through `extract_section_ref`, while a Tier-2 ordinal map would give
  `section.readiness`. M1 must print the first. Ledger note under unit 38 AC24. Observed by AC7.
- **S10** — id 21. One write-set path predicate. Unit 37's `check_meet_path(tok, files=None)` takes an
  optional tracked-file set. Given one, it answers as `check_path_shaped(tok, files) or check_dir_shaped(tok)`
  answers today (`tools/check-spec-tokens.py#check_path_shaped`). Given none, it keeps unit 37 S1's shape rule,
  which keeps planned root files. `tools/check-spec-tokens.py#extract_files_touched` calls it with `git ls-files`, so
  one function answers both joins. Observed by AC8.
- **S11** — id 22. The opt-in read once, the driver's way. `check_spec_audit_declared` derives from
  TOOL-dDeclaredLoop-19 S8's table (its §4 "The opt-in") in that table's order. `review.design` is read
  first, through `breakpoints.py stage --stage=design`, the loop kit's landed reader
  (`tools/loop/breakpoints.py#read_stage_review`) that `tools/unattended/unattended.sh#read_design_review`
  calls: `owed` declares the audit, a Tier-2 unit under `owed-above-tier` included, and `not-owed` declares
  none, whatever the README or the default carries. A loop kit that does not resolve, or its `unarmed` line,
  reads `opt-in`, as the driver reads it. Only under `opt-in`, the default, does the dated rule
  `tools/unattended/unattended.sh#check_authorization` applies decide: a dated README `spec-audit:` key,
  else a dated `SPEC_AUDIT_DEFAULT` on the default branch. Last, where neither that rule nor the policy
  owes the audit, the owner's placed `spec audit`, a disposition record in the build's `build/` folder whose
  Item is `item.entry.place`, declares it, the driver's fourth source. There is no fifth: the `spec-audit`
  fact of the build's `RUN.md`, which the reader took since TOOL-dIndexedDesign-16, stood in for the project
  default now read itself, and its selftest arm gives way to one arm per input class. An undated value reads absent.
  Observed by AC9.
- **S12** — id 24. An act ahead of this unit's order, at unit 38's pass. Of unit 38 S4's four items only
  `item.design.ready` holds a `[[stand-in]]` row in `tools/loop/loop.toml`, and that row stays, the ruling
  unit 1 §8 F5 made for `item.design.exit`: a row goes only in the landing that adds its item's entry to the
  witness-reader table TOOL-dIndexedDesign-1 S7 builds, and unit 38's pass adds none, so it deletes no row.
  `item.design.overlaps`, `item.design.unit-spec` and `item.design.streams` hold none to delete.
  Ledger note under unit 38 AC4 citing F5 and TOOL-dIndexedDesign-1 S7.
  **Readers:** by name: `tools/loop/loop.toml` and its `[[stand-in]]` rows, which
  `tools/loop/loop_table.py` reads, tracked at 04fefcde5c
  · by value: NO VALUE READERS — this item deletes no row, so no reader loses one. Observed by AC10.
- **S13** — id 28. The roles carriers. `python tools/roles/check_roles.py --write` re-renders the
  `gen:roles-catalogue` region of `tools/roles/README.md` after unit 38 S18's `plan` change.
  The `/build` bullet of `tools/roles/README.md` says "the harnesses `workflows.toml` names", never a count. In
  `tools/roles/kit.toml` the comment over `requires_if` and that key's `why` text already say so, by an earlier
  pass, so this pass leaves the descriptor as it stood. Observed by AC11.
- **S14** — id 33. The lens-yield row. `tools/workflows/tier2-review.template.js#deriveLensYield` maps
  `runningLensKeys`, which never holds `coverage`, so it takes the coverage slot unit 44 S1 adds to
  `FINDER_SLOTS` as an extra row when that stage dispatched. The row credits its confirmed findings, so a
  run's confirmed total equals the sum of its rows. `renderStageShape` needs nothing here: unit 44's
  `findersRunning` carries its agent count. Observed by AC12.
- **S15** — id 38. Unit 13's definitions, read by `tools/memory-tree/tree_lib.py#check_symbol_defined`. A Python
  file is parsed by the `ast` module, and each function, class, type alias and assigned name of any scope is a
  definition; one that does not parse is read by its lines. A shell or a script file is read line by line in the
  shapes of its `DEFINITION_SHAPES` row: for sh a function in either form, an assignment and a declaration; for
  js and ts a function, a class, an interface, an enum, a type or a namespace, a `const`, `let` or `var`, a
  method and a property. `<symbol>` is `re.escape`d before it is spliced. The first shapes landed with unit 38
  S27 and denied ordinary definitions, which the closing review found as M4, so its fix pass rewrote the function
  and widened them, beside the arms this unit adds. Observed by AC13.
- **S16** — id 39. Unit 31's required keys are typed. `prompt`, `repo` and `sha_before` must each be
  present and hold a non-empty string, else `--blind` exits 2 naming the case id and the key. Observed
  by AC14.
- **S17** — id 7. No arm repeats the `verifier fan-out` leg. Served: the rule lives in
  `tools/workflows/check-verifier-fanout.js`, which that leg runs over every committed harness, and unit
  35 S5 adds no arm beside it, so this unit edits no suite for it. Observed by AC15.
- **S18** — id 20. The leg's own self-test holds the denied half. Served:
  `tools/workflows/check-verifier-fanout.test.sh` plants a sixth slot in the shipped harness's `unit-spec`
  literal and requires exit 1 with a `SLOTS` line, so this unit writes no fixture. Observed by AC15.
- **S19** — id 8. One home per closed set. Unit 8's fork join (unit 38 S29) reads `Class`, `Level` and
  `Resolver` from `build_records.py`'s per-kind table, `KINDS`, whose `closed` entries are `(field, values)`
  pairs, and so does any `diff` `Level` test in `design_lib.py`. Neither spells the values. The import sits
  inside the function, since `build_records.py` imports `design_lib` at its top. Observed by AC16.
- **S20** — id 9. The verbs guide lists unit 38's two refusals: S22's refusal of a `--design-exit` exit
  other than 0 or 1, and S26's `blocked` under `ready-plus-audit`. They go in
  `tools/unattended/VERBS.template.md` and its render. Observed by AC17.
- **S21** — id 10. Unit 38 AC15's `COVERAGE_BRIEF` clause is superseded, being green before order 17.
  S38 is observed by unit 16's ledger note naming the edge, as a ledger note under unit 38 AC15.
  Observed by AC10.
- **S22** — id 16. `PROBE_TIMEOUT_SECONDS = 30` moves from `gen_build_index.py` to `design_lib.py`.
  `gen_build_index.py` reads `design_lib.PROBE_TIMEOUT_SECONDS`, since it imports `design_lib` already, so no dependency reverses.
  The bundle wrapper, `tools/memory-tree/design_lib.py#derive_tag_bundles`, is bounded by a constant of its own,
  `BUNDLE_TIMEOUT_SECONDS`, wide enough for a cold tag index: under the shared bound such a clone was refused
  every time, since a build cut short leaves no index for the retry. Observed by AC18.
- **S23** — id 19. The write-set claim corrected. S5 to S7 write `tools/unattended/unattended.sh` and
  only read `REFUSAL_CEILINGS`, and S15 to S17 write `.memory-tree.conf`. Recorded as a ledger note under
  unit 38 AC5, since unit 38 is CLOSED and its §1 and §4 are frozen. Observed by AC10.
- **S24** — id 25. One slug guard for a build that exists. `check_build_slug(slug)` in
  `tools/memory-tree/backlog.py` returns `SLUG_RE.fullmatch(slug)`'s verdict: that pattern is the slug
  grammar's `BUILD_SLUG_RE`, every grammar a build was minted under, and it holds the lower-case initial, so
  no second test is left; `fullmatch` because a `match` against its `$` admits a trailing newline.
  `design_lib.py --overlaps --record`, `plan_streams.py write` and `--doctor`'s
  `tools/memory-tree/gen_build_index.py#read_doctor_args`, which tests `SLUG_RE` inline, call it.
  `--new-build` keeps `tools/memory-tree/gen_build_index.py#check_slug_minted`, since a new slug answers to
  the grammar in force. Observed by AC19.
- **S25** — id 29. The catalogue sentences. BUILD-METHOD M4's "The catalogue is `SPEC_LENSES`" sentence
  (template and render) and the paragraph under "M4 — the spec-audit lens catalogue" of
  `tools/memory-tree/README.md` name `COVERAGE_BRIEF` beside `SPEC_LENSES`. The M4 sentence gains
  " and `COVERAGE_BRIEF`" and nothing else, 21 bytes (PINNED by count), because units 36 and 8 spend from the
  same 132 bytes the render leaves under M1's 31744 (both PINNED at `04fefcde5c`). Observed by AC20.
- **S26** — id 30. The render step named. This unit's own template edits name
  `check-protocol-parity.test.sh --render` beside each render line, and §7 lists the parity leg. Units 35
  and 38 get a ledger note under AC2 and AC15 respectively, naming that render command as the step their
  passes used. Observed by AC10.
- **S27** — id 40. Unit 36 AC1 and AC2 are re-observed over the joined paragraph, by `tr '\n' ' '`,
  never one physical line. Ledger note under unit 36 AC1. Observed by AC10.

## 3. Non-goals (OUT)

- Any HIGH of the audit: `TOOL-dIndexedDesign-39` to `-45`.
- Raising `LENS_SLOTS`, `REFUSAL_CEILINGS`, `cutoff_keys_armed` or BUILD-METHOD's budget: no clause of this
  build asks for one.
- Rewriting a CLOSED spec's text. Each repaired unit is answered in its ledger, and S5 writes no edge.
- The report's left-shift gates and checklist entries. No clause of this build names them.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-31` — S16: `derive_scouted_seam_input`'s required keys
- **consumes-from** `TOOL-dIndexedDesign-32` — S19: the `fork` row's closed sets in the per-kind table
- **consumes-from** `TOOL-dIndexedDesign-34` — S6 to S8: the `diff` writer and its typed row
- **consumes-from** `TOOL-dIndexedDesign-35` — S14, S17, S25, S26: the coverage stage, its S5, which adds no arm, and its renders
- **consumes-from** `TOOL-dIndexedDesign-36` — S27: its AC1 and AC2
- **consumes-from** `TOOL-dIndexedDesign-37` — S10: `check_meet_path`
- **consumes-from** `TOOL-dIndexedDesign-38` — S1 to S5, S9, S11 to S13, S15, S19 to S24, S26: its items, criteria and ledger
- **consumes-from** `TOOL-dIndexedDesign-44` — S14: the coverage stage's finder bookkeeping, beside which the yield row is counted
- **consumes-from** `TOOL-dIndexedDesign-1` — S12: S7's witness-reader contract, its table `WITNESS_READERS`, whose entry for an item is the only landing that deletes its `[[stand-in]]` row
- **consumes-from** external — the opt-in table, whose order S11 reads, landed as `tools/loop/breakpoints.py#read_stage_review` and `tools/unattended/unattended.sh#read_design_review`
- **hands-off** `TOOL-dIndexedDesign-52` — S11's opt-in reader and AC9, which that unit restates in this unit's pass commit: a present undated value and a cut-short conf refuse (id 26)
- **hands-off** `TOOL-dIndexedDesign-53` — S8, S10, S22, §8 F1 and the criteria that unit restates, several at this unit's pass: the pure number derivation, the moved `check_path_shaped`, the `PROBE_TIMEOUT_SECONDS` readers and `tree_lib.py` declared for S15 (ids 5, 6, 7, 8, 15, 16, 23, 24 and 25)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/memory-tree/build_records.py#derive_record_name` captures the build slug and `<n>`, and
  `read_records` keys the collision on (build, n) over TRACKED paths, so the factory's number is per build.
  `write_record` is the one allocator, over the folder on disk.
- `tools/check-spec-tokens.py#check_path_shaped` keeps a slash-free token only when tracked, and
  `extract_files_touched` classifies Files touched tokens through it and `check_dir_shaped`. The file loads
  `design_lib.py` by path, through `load_design_lib`.
- `tools/unattended/unattended.sh#verb_dispatch` refuses a unit whose `consumes-from` producer of this build
  is not CLOSED or WONTDO.
- `tools/roles/README.md` and `tools/roles/kit.toml` say "three harnesses", the descriptor in a comment and
  in `requires_if`.
- `tools/memory-tree/gen_build_index.py` holds `PROBE_TIMEOUT_SECONDS = 30` beside `run_probe` and imports
  `design_lib`; `tools/memory-tree/backlog.py` holds `SLUG_RE`.
- `memory/guides/BUILD-METHOD.md` M4 names `SPEC_LENSES` in the harness as the catalogue, and
  `tools/memory-tree/README.md` names `tools/workflows/lenses.toml` as its one source, `SPEC_LENSES` its render.

### Ledger notes

Where an item supersedes a criterion or a sentence of a CLOSED unit, that unit's acceptance ledger
carries, at this pass, a continuation line under the named criterion's answer, two spaces in. It holds
the label `TOOL-dIndexedDesign-46 S<n>` and, on that one physical line, a backticked token of the item.
A note is never its own `- AC` line.

### Bounded reads

The bounded child reads that finding M1 of the closing review,
`2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1`, names all run through
`tools/memory-tree/design_lib.py#run_bounded`: `gen_build_index.py`'s `run_audit_read`, `design_lib.py`'s
`derive_tag_bundles`, `plan_streams.py`'s `run_harness_stub` and `read_decompose_witness` of
`tools/loop/witness_readers.py`. Its output goes to files, so a descendant that holds it never holds the read past
its bound. `design_lib.py` carries that function as the canonical `run_bounded_py` block and, beside it, the
`run_tree_kill_py` block it calls, each byte-identical to its source in `tools/lib/` and held by the parity table of
`tools/lib/resolve-python.test.sh`. `tools/memory-tree/gotchas.py#run_bounded` keeps its own form, which discards the output.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_build_slug` | Python function, `backlog.py` | `py.function`, answered OK by `lexicon.py --suggest` |
| `derive_next_record_number`, `render_record_name` | Python functions, `build_records.py` | `py.function`, each answered OK by `lexicon.py --suggest` |
| `write_typed_record` | Python function, `design_lib.py` | `py.function`, answered OK by `lexicon.py --suggest` |
| `read_audit_default`, `check_placed_audit`, `run_audit_read` | Python functions, `gen_build_index.py` | `py.function`, each answered OK by `lexicon.py --suggest` |
| `Policy`, `Read at` | `overlap` record fields, landed by unit 38's pass | none |

### Migration

No record is rewritten. `PROBE_TIMEOUT_SECONDS` moves module and keeps its value.

### Rollout

The pass lands every item at order 19 except S5 and S12. S5's act was the build run's M2 cross-read, which did
not make it, and S12 is unit 38's pass. Unit 38's Edges block names S12, and its builder reads it
there. S1's reading runs last, after the landing.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S2, S4, S9, S10, S19, S22
- `tools/memory-tree/build_records.py`: S2 to S4 and S8, the shared name and number and the overlap plant
- `tools/memory-tree/tree_lib.py`: S15's `check_symbol_defined`, rewritten in the fix pass
- `tools/memory-tree/check-memory-hygiene.test.sh`: S15's arms
- `tools/memory-tree/gen_build_index.py`: S11, S22, S24
- `tools/memory-tree/backlog.py`, `tools/memory-tree/plan_streams.py`: S24
- `tools/check-spec-tokens.py`: S10
- `tools/check-spec-tokens.test.sh`: the arms of the closing review's M8 and M9, and its tally probe, which takes the
  store's key from `tools/memory-tree/design_lib.py#derive_tally_code`
- `tools/workflows/tier2-review.template.js`, its render `tools/workflows/tier2-review.js` by
  `check-protocol-parity.test.sh --render`, and `tools/workflows/tier2-review.test.sh`: S14
- `tools/workflows/replay_scorer.py`: S16
- `tools/workflows/README.md`: S14, the `lensYield` paragraph, which states the rows
- `tools/roles/README.md`: S13
- `tools/unattended/VERBS.template.md`, and `memory/guides/UNATTENDED-VERBS.md` its render: S20
- `tools/memory-tree/BUILD-METHOD.template.md`, `memory/guides/BUILD-METHOD.md` its render, and
  `tools/memory-tree/README.md`: S25
- `memory/builds/dIndexedDesign/build/`: the ledger notes and unit 7's instrument fixture (S9)
- `memory/project/shell-role.txt`, the shell-role ledger, with its widen record in the build's `build/` folder
- `memory/builds/dIndexedDesign/reviews/`: S1's record

### Alternatives rejected

- **Two batches.** Lost to M6 clause 1: `design_lib.py` sits in every candidate split.
- **Fold each fix into its unit's spec.** Lost to the owner's 2026-10-05 ruling M4 records: none is
  folded.
- **Distinct orders for units 13 and 20 (S5).** Lost to the edge: an order change re-sequences the whole
  step, while the edge binds only the pair that needs it. The edge was never written either, and the order held.

## 5. Production-readiness checklist

- security — S2 and S4 write through a factory that never overwrites a record; S24 validates a slug at two write boundaries.
- perf / scale — S1 is one review over the specs no reading pins.
- error / empty / loading states — S16 turns a silent miss into a named refusal.
- observability — S14 makes the yield table sum to the confirmed total.
- risks — S12 acts before this unit's order, and AC10 reads what shows it did. S5's act did not run, so no
  refusal held unit 20 behind unit 13, and AC4 reads the history that shows the order held.
- testing — AC1 to AC20 by probe, fixture or ledger grep; the arms §7 declares.
- migration — §4 Migration.
- user docs — none under `help/`; the guides are S20's and S25's.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gen_build_index.py --design-exit dIndexedDesign` runs after
  S1's record is committed, it prints no `· none` lens line.
  Red when: a roster unit has no reading at its header revision.
  cost: one coverage-only review, minutes of agent time. permission: the main loop's act, after the landing.
- **AC2** — When `design_lib.py --overlaps --record tFix` runs twice over a scratch build that already
  tracks another unit's `-overlap-1.md`, it writes `-overlap-2.md` and then `-overlap-3.md`.
  `grep -nE "overlap-\\{|-overlap-%" design_lib.py` prints nothing.
  Red when: the writer derives its own number, or reuses one.
- **AC3** — When `build_records.py`'s reader reads a scratch `-overlap-1.md` with `Policy`, `Read at` and
  two pair rows, it reads `bound`. Without `Read at`, it refuses naming the field.
  Red when: the pair rows are refused, or a missing keyed field passes.
- **AC4** — When `git log --format=%s` lists the pass commits at the close, unit 13's precedes unit 20's. When
  `read_consumes_from` from `tools/unattended/lib-unattended.sh` reads unit 20's spec at the commit before unit
  13's pass, it prints no `TOOL-dIndexedDesign-13`, since S5's act did not run.
  Red when: the order is reversed.
- **AC5** — When `design_lib.py --reentry tFix --base <rev> --write` runs over a scratch build tracking
  `2026-10-28-build-TOOL-tFix-1-diff-1.md`, for a feature whose first unit is `TOOL-tFix-2`, it writes
  `2026-10-28-build-TOOL-tFix-2-diff-2.md`, and both read `bound`.
  Red when: it writes `-diff-1.md`, the per-unit number.
- **AC6** — When an untracked `-diff-1.md` sits in the scratch build's `build/` folder and `--write`
  runs, it writes `-diff-2.md`, and `sha256sum` of the first file is unchanged.
  Red when: the untracked record is overwritten.
- **AC7** — When unit 7's instrument runs M1 over the S9 fixture, it prints `section.acceptance` for the
  Tier-1 heading. With `extract_section_ref` stubbed to return `section.SENTINEL`, it prints the sentinel.
  Red when: M1 maps the ordinal itself.
- **AC8** — When a `python -c` calls `check_meet_path` with the `git ls-files` set over `.memory-tree.conf`,
  `README.md`, `.gitattributes`, `design.forks`, `Makefile`, `tools/x/`, `tools/` and `NEWFILE.md`, it
  returns True, True, True, False, False, True, False and False, the verdicts of base
  `check_path_shaped or check_dir_shaped`. With no set it returns unit 37 S1's verdicts, `design.forks`
  and `NEWFILE.md` True. `grep -c "check_path_shaped(word, files) or"` over `check-spec-tokens.py` prints 0.
  Red when: the spec-token join's verdicts move, or a second rule classifies Files touched.
- **AC9** — When `--design-exit` runs under `with-spec-audit` over a fixture opted in only by a dated
  `SPEC_AUDIT_DEFAULT`, it prints a lens line. Over one whose README carries `spec-audit: yes`, it prints none.
  Over one whose `.governance/policy.toml` sets `review.design = "off"` and whose README carries
  `spec-audit: 2026-10-01`, it prints none. Over one opted in only by a committed disposition record of the
  owner's placed `spec audit`, it prints one.
  Red when: the default or the placed record is ignored, an undated key reads as declared, or a README key
  declares an audit under `off`.
- **AC10** — When `grep -n "TOOL-dIndexedDesign-46 S"` runs over the acceptance ledgers of units 20, 34,
  35, 36 and 38 at this pass, it prints the notes of S1, S3, S6, S7, S9, S12, S21, S23, S26 and S27, each
  under its criterion. A `tomllib` read of `loop.toml` still lists the `[[stand-in]]` row of
  `item.design.ready` while TOOL-dIndexedDesign-1 S7's `WITNESS_READERS` holds no entry for that item, and
  none of `item.design.overlaps`, `item.design.unit-spec` and `item.design.streams`, as at base.
  Red when: a note is missing or is its own `- AC` line, or that stand-in row was deleted.
- **AC11** — When `python tools/roles/check_roles.py` runs, it exits 0. When `grep -c "three harnesses"`
  runs over `tools/roles/README.md` and `tools/roles/kit.toml`, it prints 0 for each.
  Red when: the catalogue region is stale, or a count survives.
- **AC12** — When a `node -e` stub run of `tier2-review.js` with `coverage: 'with'` confirms one coverage
  finding, its `lensYield` holds a `coverage` row crediting it, and the rows' confirmed counts sum to the
  run's total. Under `'only'` it holds one row.
  Red when: the coverage finding falls into no row.
- **AC13** — When unit 13's grader reads MUSTs naming a class, a module constant, a shell function and a
  JS `const`, each defined on a non-comment line, each exits 0. A MUST whose symbol holds `(` matches
  only its literal text.
  Red when: a valid definition shape is refused, or a symbol is spliced unescaped.
- **AC14** — When `python replay_scorer.py --blind` reads three planted cases with
  `"prompt": ""`, `"repo": null` and no `sha_before`, it exits 2 for each, naming the case id and the key.
  Red when: an empty or non-string value is dispatched.
- **AC15** — When `git show <p> -- tools/workflows/tier2-review.test.sh` runs, `<p>` being the pass commit of
  unit 16, it adds no line naming the slot count: unit 35 closed with nothing left to build and has no pass
  commit of its own, its scope landing in that one. When `bash tools/workflows/check-verifier-fanout.sh` runs on a scratch copy of the rendered
  `tier2-review.js` with a sixth `SPEC_LENSES` entry, it exits 1 with a `SLOTS` line naming the `unit-spec`
  literal, and over the render itself it exits 0.
  Red when: that commit adds a redundant arm, or the six-entry copy is admitted.
- **AC16** — When `grep -nE "\"(preference|goal)\"" design_lib.py` runs in the memory-tree kit, it prints
  no line of the fork join. When a scratch copy of the per-kind table gains a `Class` value, the join
  admits a record using it.
  Red when: the join keeps its own copy of the set.
- **AC17** — When `grep -n "blocked"` and `grep -n "design-exit"` run over
  `memory/guides/UNATTENDED-VERBS.md`, each names its refusal, and the render matches its template.
  Red when: either refusal is unlisted.
- **AC18** — When `grep -rn "PROBE_TIMEOUT_SECONDS = "` runs over `tools/memory-tree/`, it prints one line,
  in `design_lib.py`.
  Red when: a second literal exists, or `design_lib.py` imports `gen_build_index`.
- **AC19** — When `grep -c "check_build_slug("` runs over `gen_build_index.py`, `design_lib.py` and
  `plan_streams.py`, each counts its call, and `grep -n "backlog.SLUG_RE.match(slug)"` over `gen_build_index.py`
  prints nothing. When `design_lib.py --overlaps --record ../x` runs, it exits 2
  writing nothing.
  Red when: a writer keeps an inline copy of the test.
- **AC20** — When `grep -c "COVERAGE_BRIEF"` runs over `memory/guides/BUILD-METHOD.md` and
  `tools/memory-tree/README.md`, each prints at least 1. When `wc -c memory/guides/BUILD-METHOD.md` runs,
  it prints at most 31744, the row of `tools/template-size-limits.txt`, PINNED there at `04fefcde5c`.
  Red when: a carrier omits the brief, or the budget breaks.

## 7. Gates

`tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `verifier fan-out` · `review-join self-test` · `spawn-guard self-test` · `scratch-guard self-test` · `hook destinations self-test` · `review-protocol parity (kit vs dogfood)` · `policy fixtures` · `memory-hygiene self-test` · `build-index selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `roles catalogue` · `roles render selftest` · `roles adopter self-test` · `unattended kit gate` · `kit/dogfood doc parity` · `build-method size` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `branch-guard self-test` · `govkit selftest` · `manifest-check self-test` · `measure-legs selftest` · `spec-tokens self-test` · `marker contracts`

New arm: tools/workflows/tier2-review.test.sh · covers AC12 · the `coverage` row of `lensYield` under `with` and `only`, staged by mapping `runningLensKeys` alone · none
New arm: tools/memory-tree/build_records.py · covers AC3 AC6 · the `typed-kinds` plant's overlap record with two pair rows, and an untracked record before a write, staged by a tracked-only count · none
New arm: tools/check-spec-tokens.test.sh · covers none · the closing review's M8 and M9, a tally stored with no playbook kit read again once it resolves, and `--bundle` over a cold tag index, staged by the kit's mark left out of the store's key and by `derive_tag_bundles` returning no lines · its `FLOOR_ASSERTIONS`
New arm: tools/memory-tree/marker-contract.test.sh · covers none · the closing review's M3, contract 4 handing the Python and the shell readers a fenced `## ` line above a section's body and the bare title `## 3. Non-goals`, staged by dropping the fence test and by reading that prefix as the whole title; the edges-agreement case of `tools/unattended/unattended.test.sh` is unchanged · none

## 8. Open questions

- **F1 — The opt-in's reader (id 22): consume the driver's pinned value, or apply its dated rule?**
  Options: (a) `--design-exit` takes the run's pinned `spec-audit:` fact; (b) `check_spec_audit_declared`
  applies the same three-source dated rule. (a) leaves a standalone `--design-exit`, run outside an
  unattended run, with no value to read. RESOLVED (agent, 2026-10-28, delegated): (b), rung 3, the most
  feature-rich survivor; AC9 holds it to the driver's verdicts. widens: none · relaxes: none
- **F2 — The stand-in rows (id 24): keep, gate on the ask, or reconcile?** Options: (a) keep the four
  rows until an entry for their items lands in the witness-reader table; (b) gate their deletion at
  the build run on that table; (c) record why they differ from `item.design.exit`. (c) has no
  ground, since unit 38 S4 itself records the loop kit's reader as not in tree. (b) leaves unit 38 unable
  to close while no entry has landed. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the one
  survivor, matching unit 1 §8 F5. Ask TOOL-dIndexedDesign-23 is withdrawn: TOOL-dIndexedDesign-1 S7, at
  order 4, builds the witness-reader contract this unit reads. widens: none · relaxes: none
- **F3 — BUILD-METHOD and the verbs guide are governance carriers (S20, S25).** Options: (a) edit them
  under the README's `may: PLAY-dClosedLoop-3` grant, the sentences naming the refusals and the coverage
  stage the build's own clauses add; (b) leave them stale. (b) fails AC17 and AC20. RESOLVED (agent,
  2026-10-28, delegated): (a), rung 3 with veto 2 lifted by the grant. grants: PLAY-dClosedLoop-3
  BUILD-METHOD M4's catalogue sentence and the verbs guide's two refusals. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, the minors batch of the round-1 spec audit of units 31 to 38: 16
  MEDIUM and 11 LOW findings by raw id, each its own scope item.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-52 and TOOL-dIndexedDesign-53, promoted by the round-1 spec audit of
  units 39 to 46; nothing else moved.
- rev-3 · 2026-11-05 · §2 S11 · §3 Edges · §6 AC9 · §10 · S11 derives the opt-in from
  TOOL-dDeclaredLoop-19 S8's table in its order, `review.design` first and the README key and
  `SPEC_AUDIT_DEFAULT` only under `opt-in`, and cites it; AC9 plants `off` with a present README key,
  by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-4 · 2026-12-03 · §7 · the leg line spells the retired agent-cap self-test leg by the name `tools/gate-legs.json` holds for it, `spawn-guard self-test` and gains `codebase-map gate coverage`, `codebase-map kit selftest`, `drift-audit selftest`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-04 · §2 S12 · §3 Edges · §6 AC10 · §8 F2 · S12, AC10 and F2 read TOOL-dIndexedDesign-1 S7's witness-reader table in place of ask TOOL-dIndexedDesign-23, which is withdrawn, through a new consumes-from edge, and the opt-in edge re-cites `tools/loop/breakpoints.py#read_stage_review`, dropping the wait, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 37, 38.
- rev-6 · 2026-12-26 · §2 S1 to S8, S10 to S14, S17 to S19, S22, S24, S25 · §3, its Edges · §4 Evidence, Inventory, Migration, Files touched · §5 · AC1, AC9, AC10, AC15, AC19, AC20 · §7 · §10 · the factory's `write_record` is landed and serves S8, so S2 and S4 call it; the agent-cap suite is gone and the sixth-slot fixture exists, so S17 and S18 are served and their files and arm go; one of S12's four items holds a stand-in row; the opt-in reads the loop kit's landed reader and a fourth source, the placed `spec audit`; the slug grammar replaced the two-part test; BUILD-METHOD's row is 31744; S1's reading follows the landing, as unit 38 §8 F5 rules; line citations became symbols; the leg line gains `branch-guard self-test`, `govkit selftest`, `manifest-check self-test` and `measure-legs selftest`, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-7 · 2026-12-27 · §2 preamble, S3 to S5, S11, S13, S15 · §3 Non-goals · §4 Inventory, Rollout, Files touched, Alternatives rejected · §5 risks · AC4, AC15 · folds `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-635`, `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-636`, `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-637`, `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-638`, `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-639` against the pass commit a24caeb505: the edge from unit 20 to unit 13 was never written and the order held without it; the opt-in reader takes no value from `RUN.md`; the overlap fields, the kit descriptor's words and the symbol shapes were in place, so the pass adds the one writer, the roles README's bullet and the arms; AC15 reads unit 16's commit, which carries unit 35's scope; the workflows README, the hygiene suite that holds S15's arms and the shell-role ledger join Files touched, and the Inventory names each function minted, by `2026-12-26-prompt-TOOL-dIndexedDesign-53-fold`.
- rev-8 · 2026-12-27 · §4 Bounded reads, Files touched · §7 · folds `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-650`, `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-651` and `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-652` against the pass commit 10dfe6bade, the fix pass over the closing review: the bounded reads share the one runner's inline block, the spec-token suite joins Files touched with its arms, and contract 4 alone holds the fenced heading and the bare title; the leg line gains the legs of the two suites, by `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.
- rev-9 · 2026-12-27 · §2 S15, S22 · §4 Files touched · folds `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-662` and `2026-12-27-build-TOOL-dIndexedDesign-46-deviation-663` against the pass commit 10dfe6bade: a Python definition is read by its parser and the shell and script shapes are widened, so the tree library joins Files touched, and the bundle read has a bound of its own, by the main loop's follow-up to the fold `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.

## 10. Reuse audit

Each item extends the seam its finding names. S2 and S4 call the factory's one writer,
`tools/memory-tree/build_records.py#write_record`, which serves S8. S10 extends unit 37's `check_meet_path`
with `tools/check-spec-tokens.py#check_path_shaped`'s rule. S11 follows TOOL-dDeclaredLoop-19 S8's order over
`check_authorization`'s dated rule. S19 reads the
per-kind table. S22 moves `PROBE_TIMEOUT_SECONDS` to a module both readers import. S24 wraps
`backlog.SLUG_RE`. S17 and S18 are served by the `verifier fan-out` leg and its self-test. The probe
`python tools/codebase-map/reuse_lookup.py "allocate the next free record number from the working tree with exclusive create"`
(retired since by TOOL-dLinkedLibrary-3) ranked `tree`, `records`, `load_map_tree`, `extract_records` and
`read_records`, none an allocator then; `write_record`'s count and exclusive create landed since, read at
`04fefcde5c`, so S8 builds none beside it. No item builds a seam that exists.

Recall terms used: `python tools/memory-recall/query.py "how were minor spec audit findings batched into one unit" --terms "minors batch MEDIUM LOW promoted one unit disjoint write sets ledger note spec audit round"`
