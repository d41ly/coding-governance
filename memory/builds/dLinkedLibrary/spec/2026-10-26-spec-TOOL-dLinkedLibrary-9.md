# TOOL-dLinkedLibrary-9 — the origin check: each record's `origin` re-derived from history, shown in every slice and ranked in the reuse digest

**Status:** CLOSED · rev-6 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 21 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0246@96afa172 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-build-TOOL-dLinkedLibrary-9-deviation-91.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-9-deviation-91.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-9-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-9-acceptance-ledger.md) | log | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-9-red-fix-48.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-9-red-fix-48.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-3-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-3-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-4-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-4-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-build-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

A reconstructed record reads as written today, because no record carried an origin (gap-mem-25, the
"Register" section of `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md`).
TOOL-dLinkedLibrary-8, CLOSED at `507f1fa94`, gives every record the record door writes an origin,
derived by `tools/memory-tree/build_records.py#derive_record_origin` and never typed (I20). This unit
makes that field trustworthy and visible: a check re-derives each record's origin from history,
independently of the write path, and reds a stored value that disagrees; `record find` and `record
show` render the origin in every row and slice; and one ranking function orders `written` above
`imported` above `reconstructed`, which the reuse digest of TOOL-dLinkedLibrary-2 sorts by (the
`[origin]` section of `memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md`,
"Origin on every record").

## 2. Scope (IN)

Preconditions this unit calls and does not build, each CLOSED at the head `507f1fa94`: the record door
`gov_record.py new <kind>` and `tools/memory-tree/build_records.py#write_new_record` (TOOL-dTotalRecall-2);
the one header reader `tools/memory-tree/tree_lib.py#read_header_edges` (TOOL-dTotalRecall-19 S1,
TOOL-dTotalRecall-51 S1); `record find` and `record show`, `tools/memory-tree/record_find.py#run_find` and
`tools/memory-tree/record_find.py#read_section`, printed by `tools/memory-tree/gov_record.py#run_read_verb`
(TOOL-dTotalRecall-9 S3, S5); and the origin the door writes (TOOL-dLinkedLibrary-8 S2, I20):
`write_new_record` takes `reconstructed_from` and `imported_from` after `edges`, derives the value
through `derive_record_origin`, refuses a caller's `Origin` field, and writes a typed kind's
`- **Origin:** <value>` field after its `- **Made-by:**` and an untyped kind's column-0
`**Origin:** <value>` line after its last header line (`**Made-by:**`, then `**Caused-by:**` where
given). Its three values are `written`, `reconstructed@<sha8> <sources>` (sources space-separated, none
holding whitespace) and `imported:<path>`.

- **S1** — The reader, `read_header_origin(text, path)` in `tools/memory-tree/tree_lib.py`, beside
  `tools/memory-tree/tree_lib.py#read_header_edges` (section 8 F4, resolved (b)). It answers the stored
  value of the record's origin, or `None` where the record carries none, read where
  `read_header_edges` reads `Made-by`: for a record whose name a typed kind's grammar matches
  (`tools/memory-tree/build_records.py#derive_record_name` over
  `tools/memory-tree/tree_lib.py#TYPED_RECORD_KINDS`), its `- **Origin:**` field wherever it sits, read
  with `tools/memory-tree/build_records.py#FIELD`; for any other record, an `**Origin:**` line in its
  first `tools/memory-tree/tree_lib.py#BIND_HEAD_LINES` unfenced lines
  (`tools/memory-tree/tree_lib.py#unfenced_lines`), read by a pattern `ORIGIN_RE` built on
  `tools/memory-tree/tree_lib.py#BIND_PREFIX` beside `tools/memory-tree/tree_lib.py#HEAD_EDGE_RE`, behind
  the comment prefix the record's first `tools/memory-tree/tree_lib.py#BIND_RE` Serves line wears.
  ValueError naming both lines where the origin is given twice, or where its prefix differs from the
  Serves line's, as `read_header_edges` refuses a second or mis-prefixed `Made-by`. The edge list
  `read_header_edges` returns is unchanged: `HEAD_EDGE_RE` matches `Made-by` and `Caused-by` alone, so
  the door's read-back of its render is untouched. Observed by AC1 and AC5.
- **S2** — The derivation, `derive_origin(root, record, landing, history)` in a new
  `tools/memory-tree/record_origin.py`, per section 4 "The derivation": from the record's landing commit
  and its subject's last-changing commit before it, it answers `written` or `not-written`; for a stored
  `reconstructed@<sha8> <sources>` it checks that `<sha8>` names an ancestor of the landing commit
  holding each source; for a stored `imported:<path>` it checks that `<path>` was a blob at the landing
  commit's first parent and lies outside the memory root, the root read as
  `tools/memory-tree/build_records.py#derive_record_origin` reads it, `MEMORY_ROOT` of
  `tools/memory-tree/design_lib.py#read_design_conf`. It reads history and never calls the door's
  write path. Observed by AC1, AC2 and AC3.
- **S3** — The check, `check_origin(root)` and `python record_origin.py --check`. Its population is the
  tracked records `tools/memory-tree/tree_lib.py#read_bindings` binds; over each one whose S1 reader
  returns an origin it reds (exit 1) a stored value S2 does not derive, one line per record naming the
  path, the stored value, the derived answer and the commit and build that decided it. Records with no
  origin are counted and named as `unrecorded`, never red and never green: with none graded the check
  prints `origin — unarmed: 0 of <n> records carry an origin line` and exits 0. Exit 2 on a refusal (a
  shallow clone, a failed git call, an S1 ValueError). Observed by AC1 to AC5.
- **S4** — The legs. `record origin (stored origin against history)`, argv
  `python {prefix}/memory-tree/record_origin.py --check`, subject `repo`, `enforces`
  `["practice.derive"]`; and `record origin selftest`, argv
  `python {prefix}/memory-tree/record_origin.py --selftest`, guard `{prefix}/memory-tree/`, chunk
  `selftests`, subject `kit`, `enforces` `["practice.gate"]`, which runs every `--fixture --plant` case of
  section 4 red and green. Each is declared once by `python tools/run-gates/leg_factory.py new <name>
  --kit memory-tree` (`tools/run-gates/leg_factory.py#run_new`) as a `[[gate_leg]]` row of
  `tools/memory-tree/kit.toml`, the kit that ships `record_origin.py`, with a `purpose` of at most
  `tools/run-gates/leg_factory.py#PURPOSE_MAX_CHARS` characters and a `ceiling` measured at its first
  clean run; the check leg's `reads = { history = "<why>" }` is added to its `[gate_leg.gov]` sub-table
  by hand, as the `verdict epoch (kit version dates the engine)` row of that file carries one, since
  `run_new` takes no reads flag. Both are rendered into `tools/gate-legs.json` by `leg_factory.py
  --write` (TOOL-dWitnessedBar-11 S1 to S3). The tags come from step 2 of TOOL-dWitnessedBar-11's
  enforces rule, the practice whose rule a red reports broken: the check reds a stored value that
  disagrees with the history it describes (`practice.derive`); the selftest reds a planted case the
  check failed to observe (`practice.gate`, the tag the self-test legs of `tools/gate-legs.json` carry,
  `annotations selftest` among them, DERIVED from that manifest's `enforces` at `507f1fa94`).
  `tools/run-gates/leg_factory.py#check_enforces` reds a leg with no `enforces` that no `leg` row of
  `tools/playbook/core-pending.txt` excuses. The check leg is declared with `--chunk records`, the chunk
  of `record causes (causes and orphans over the legacy population)`, the leg of the
  `tools/memory-tree/record_causes.py` shape section 10 follows (DERIVED from `tools/govkit/subject-pins.tsv`
  at `3998d5c99`). Each leg lands with its own rows (section 8 F5): its claim, both names appended to
  the `gate-legs` list of `memory/map/features/memory-tree-hygiene.md`, the dossier that claims the
  kit's legs, since the hook's coverage step
  `tools/codebase-map/test_codebase_map.py#test_every_inventory_key_is_claimed_or_baselined` refuses a
  commit adding a leg no dossier claims; its `<name> TAB <subject> TAB <chunk>` row in the generated
  `tools/govkit/subject-pins.tsv`, rendered by `python tools/govkit/govkit.py selfcheck --write`; its
  row in `tools/run-gates/ceiling-evidence.txt`, written by `python tools/run-gates/derive-ceilings.py
  --write` from the clean run that measures its ceiling; and, for `record origin selftest` alone, a row
  in `tools/run-gates/selftest-budgets.txt`, which declares one for every leg the runner holds
  (`tools/run-gates/leg_factory.py#derive_held`), sized by the rule that file's header states; the
  check leg, subject `repo` and chunk `records`, is not held and takes none. `python
  tools/run-gates/owed_rows.py --base <the pass base>` names any of these rows the pass still owes,
  the ceiling row as `deferred` until a measured run writes it. Observed by AC1 to AC6 and AC10.
- **S5** — The slices. `tools/memory-tree/record_find.py#run_find` rows, `key · kind · build · bytes ·
  path:line` as built, become `key · kind · build · origin · bytes · path:line`, the origin read by S1
  from the text `tools/memory-tree/record_find.py#read_view_texts` already holds for the row, or
  `unrecorded`. `tools/memory-tree/record_find.py#read_section` returns an `origin` key read the same way
  from the whole record's text, and `tools/memory-tree/gov_record.py#run_read_verb` prints
  `origin <value>` before the slice `show` prints, so every slice, a `#<tag>` section included, opens
  with that line. The slice text is unchanged, so `budget`
  (`tools/memory-tree/record_find.py#check_read_set`) sums the bytes it summed. A record anchored in a
  file whose head carries no origin, a spec's id among them, reads `unrecorded`. The docstrings of
  `record_find.py` and the "Finding and reading records" section of `tools/memory-tree/README.md` state
  the new row. Observed by AC7 and AC8.
- **S6** — The ranking, `derive_origin_rank(value)` in `record_origin.py`, the one ordering of the
  three values, spelled with the `derive` verb since `python tools/lexicon/lexicon.py --suggest
  origin_rank --as py.function` refuses `origin` as a verb: `written` and `unrecorded` rank 0, `imported:<path>` 1, `reconstructed@<sha8> …` 2, any
  other value refused. The CLI `python record_origin.py --rank <value>…` prints the values in rank
  order, and `python record_origin.py --of <path>…` prints one `<path> TAB <origin> TAB <rank>` line
  per path, the origin read by S1 or `unrecorded`, so a caller in another kit ranks records with one
  subprocess call. TOOL-dLinkedLibrary-2's digest sorts by it and never re-spells the order.
  Observed by AC6.
- **S7** — The docs. A new page `help/record-origin.md` saying where a row and a slice show the origin,
  how the check derives it, the two legs, the rank, and what the check does not check; for what each
  value means it links the section "What `origin` means on a record" of `help/adopt.md`
  (TOOL-dLinkedLibrary-8), which owns that table, and restates none of it. Its line in
  `help/README.md`. One `[[usage]]` row in `tools/govkit/usage.toml`, id
  `script:{prefix}/memory-tree/record_origin.py`, shape `verb`, flags `--check`, `--rank` and `--of`,
  anchored once on the page with the fingerprint `python tools/govkit/docs_leg.py --fingerprints`
  prints, so the commands the page shows are declared (`tools/govkit/docs_leg.py#check_page_command`
  answers `unrowed` for a tracked entrypoint with no row). A section of `tools/memory-tree/README.md`
  naming the module, the legs and the rank. Observed by AC9.

## 3. Non-goals (OUT)

- Writing the field. The door derives and writes `origin` at write time (TOOL-dLinkedLibrary-8, through
  TOOL-dTotalRecall-2); this unit only reads and checks it.
- A backfill of `origin` over the records landed before the door: a typed value over every one of them
  is exactly what "derived once, never typed" forbids, and `unrecorded` says what is true of them
  (section 8 F3).
- Records outside the population `read_bindings` binds: a dossier `adopt reconstruct --land` lands
  under the codebase map's `features/` carries an `**Origin:**` line under its H1 and no Serves line
  (`tools/memory-tree/adopt_program.py#write_landed_dossier`), so the check does not read it.
- The reuse digest itself and where it sorts: TOOL-dLinkedLibrary-2's; S6 is the order it calls.
- The work-order render: dBoundRoles shows a slice's lines, so S5's head line needs no change there
  (the bullet "Where those are built" of the retrofit record's `[origin]` section).
- Judging whether a `reconstructed` record's sources actually support its text: the check reads
  provenance, never content. Grading `reconstructed` and `imported` in the landing build's own folder
  is TOOL-dLinkedLibrary-37's repair.
- `memory/map/generated/` outputs, which the pass re-renders by running their generator, and every
  `KIT_*_VERSION` constant and `gov:kit` marker, which the lander moves.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-8` — `origin`, the field and its three values (I20) that `tools/memory-tree/build_records.py#write_new_record` writes through `derive_record_origin`, a typed kind's `- **Origin:**` field and an untyped kind's column-0 `**Origin:**` line; without it the check has no stored value to compare and stays unarmed
- **hands-off** `TOOL-dLinkedLibrary-2` — `reconstructed`, ranked last by `derive_origin_rank`, the order the reuse digest sorts its records and entries by
- **consumes-from** external — dTotalRecall, built before this build run: `read_header_edges` (TOOL-dTotalRecall-19 S1), the record door (TOOL-dTotalRecall-2 S1 to S5), and `record find` and `record show` (TOOL-dTotalRecall-9 S3, S5)
- **hands-off** `TOOL-dLinkedLibrary-37` — `derive_origin` and its table, whose provenance rows unit 37 rewrites, and the `reconstructed-but-written` plant it renames (id 58)
- **hands-off** `TOOL-dLinkedLibrary-52` — the two legs, which this unit's S4 lands with the check leg's chunk, their dossier claim and their rows in `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt` and `tools/run-gates/ceiling-evidence.txt` (section 8 F5), and which unit 52's S32 re-reads and its S33 completes with the selftest leg's `WHOLE_RUN` row in `tools/run-gates/foreign-prefix.gov.test.sh` (ids 37, 45)

## 4. Design

### Evidence

- At the head the door writes an origin and nothing reads one back: `git grep -n "Origin"` over
  `tools/` finds the writers `tools/memory-tree/build_records.py#write_new_record`,
  `tools/memory-tree/adopt_program.py#write_routing_record` and
  `tools/memory-tree/adopt_program.py#write_landed_dossier`, and the door's content key, which drops the
  field (`read_ordered_fields` inside `write_new_record`); no tracked file under `memory/` carries an
  `**Origin:**` line yet (DERIVED, `git grep -l` at `507f1fa94`).
- `tools/memory-tree/tree_lib.py#read_adding_commits` is the one reader of the commit that added each
  record, oldest add kept, from ONE `git log` call over one glob.
- `tools/memory-tree/tree_lib.py#read_blobs_at` reads `<rev>:<path>` bytes in one `git cat-file --batch`.
- `tools/memory-tree/routed_commits.py#read_routed_commits` reads, in one log pass, each commit's sha,
  parents, subject, `Pass:` trailer and paths; `tools/memory-tree/routed_commits.py#build_id_re` and
  `tools/memory-tree/routed_commits.py#extract_unit_ids` give the unit ids a subject names. Attribution
  is the union of the subject's ids and the trailer's (that module's docstring, "ATTRIBUTION").
- A unit id carries its build's slug, `<FAMILY>-<slug>-<n>` (`tools/roles/handoff.py#UNIT_RE`).
- `tools/memory-tree/record_find.py#build_fixture` lays out a scratch repository with the kits `find`
  and `show` read, and its plants run through `check-memory-hygiene.test.sh`'s `run_find_plant`.

### The derivation

For a record `R` at path `P` carrying stored origin `o`:

1. `L`, the landing commit: `read_adding_commits(root, <records glob>, {P})[P]`, one call for every
   graded record.
2. The landing build: the build folder `P` sits in (`<memory root>/builds/<slug>/…`); for a record
   outside any build folder, the slugs of the unit ids `L` attributes.
3. The subject: `R`'s served unit ids, read by `tools/memory-tree/tree_lib.py#read_bindings`.
4. The subject's last change: the newest commit strictly before `L` on `L`'s first-parent line whose
   attribution names one of the served ids, from one `read_routed_commits` pass over `L^`. Its build
   is that id's slug.
5. The answer: `written` when step 4 finds no commit (the record is its subject's first change) or
   when step 4's build is a landing build; `not-written` otherwise.

| Stored `o` | Green when |
|---|---|
| `written` | step 5 answers `written` |
| `reconstructed@<sha8> <sources>` | step 5 answers `not-written`, `<sha8>` resolves to an ancestor of `L` or `L` itself, and each source path is a blob at `<sha8>` (`read_blobs_at`) |
| `imported:<path>` | step 5 answers `not-written`, `<path>` is a blob at `L^`, and `<path>` is outside the memory root |
| anything else | never: refused as a value I20 does not define |

A record whose served ids are none and whose stored value is `written` is red, `written with no
subject to derive from`, since nothing could make it so.

### The fixture plants

`python record_origin.py --fixture --plant <case>` builds a scratch repository under
`%TEMP%/ro-<case>`, a short path outside the worktree (a clone path under the session scratchpad is
too long on Windows), runs `--check` in it, or `--of` for the `of` case, and prints its output and
exit. `--selftest` runs every case and compares each exit with the table.

| Case | Planted | Expected |
|---|---|---|
| `written-predates` | unit `TOOL-dOld-1` changed in a commit naming it; later a record under `memory/builds/dNew/build/` serving `TOOL-dOld-1`, stored `written`, landed by a commit naming `TOOL-dNew-1` | exit 1 naming the record, `stored written`, `derived not-written`, the dOld commit |
| `written-same-build` | the same record serving `TOOL-dNew-1`, last changed by a dNew commit | exit 0 |
| `reconstructed-ok` | stored `reconstructed@<sha8> notes.md`, `<sha8>` an ancestor holding `notes.md` | exit 0 |
| `reconstructed-unresolved` | `<sha8>` naming no commit | exit 1 |
| `imported-ok` | stored `imported:adr-1.md`, present at `L^` | exit 0 |
| `imported-memory` | stored `imported:memory/DECISIONS.md` | exit 1, a gov record is never an import |
| `reconstructed-but-written` | stored `reconstructed@…` on a record whose subject's last change is its own build | exit 1, stored differs |
| `unarmed` | no record carries an origin line | exit 0 and the `unarmed` line |
| `of` | two records, one `reconstructed@<sha8> notes.md`, one with no line, then `--of` over both | rank `2` with the stored value, rank `0` with `unrecorded` |

`python record_find.py --fixture --plant origin` (a case added to `tools/memory-tree/record_find.py#PLANTS`,
built by `build_fixture`) plants two records in the fixture build, one carrying `**Origin:**
reconstructed@0123abcd notes.md` under its Serves line and one with no line, then runs `gov_record.py
find --build <fixture build>` and `gov_record.py show <key>` for each; its rows carry the origin field
and each slice opens `origin <value>`.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `record_origin.py` | file, `tools/memory-tree/` | none |
| `read_header_origin`, `derive_origin`, `check_origin`, `derive_origin_rank` | functions | `py.function`, asked at the pass |
| `ORIGIN_RE` | constant, `tree_lib.py` | none |
| `--check`, `--rank`, `--of`, `--fixture --plant`, `--selftest` | flags of `record_origin.py` | `cli.flag`, asked at the pass |
| `origin` | a plant of `record_find.py --fixture` | none |
| `record origin (stored origin against history)`, `record origin selftest` | legs | none |
| `script:{prefix}/memory-tree/record_origin.py` | usage row | none |
| `help/record-origin.md` | help page | none |

### Migration

None. Records landed before the door carry no line and render `unrecorded`; the first record the
door writes with a line arms the check.

### Rollout

Live at landing. The `record origin` leg prints `unarmed` until the first record carrying an origin
lands, and the selftest leg holds the red cases meanwhile.

### Files touched (estimate)

- `tools/memory-tree/record_origin.py` (new): S2, S3, S6, the plants
- `tools/memory-tree/tree_lib.py`: S1's `read_header_origin` and `ORIGIN_RE`, beside `read_header_edges`
- `tools/memory-tree/record_find.py`: S5's row field, `read_section`'s `origin` key, the docstring and the `origin` plant
- `tools/memory-tree/gov_record.py`: S5's `origin <value>` line in `run_read_verb`'s `show`
- `tools/memory-tree/check-memory-hygiene.test.sh`: the `run_find_plant origin` line
- `tools/memory-tree/kit.toml`: S4's two `[[gate_leg]]` declarations, the check leg's chunk `records`
- `memory/map/features/memory-tree-hygiene.md`: S4's claim, both leg names appended to its `gate-legs` list
- `tools/govkit/subject-pins.tsv`: S4's two rows, rendered by `govkit.py selfcheck --write`
- `tools/run-gates/selftest-budgets.txt`: S4's row for `record origin selftest`
- `tools/run-gates/ceiling-evidence.txt`: S4's two rows, written by `derive-ceilings.py --write`
- `tools/gate-legs.json`: rendered by `leg_factory.py --write`
- `memory/guides/SESSION-KICKOFF.md`: the manifest's `last-audit` re-stamp, since its `watch:` line lists `tools/gate-legs.json`
- `tools/memory-tree/README.md`: S5's find row and S7's section
- `tools/govkit/usage.toml`: S7's `[[usage]]` row
- `help/record-origin.md` (new) and `help/README.md`: S7

### Alternatives rejected

- **Derive the origin and never store it.** The clause keeps a stored value and a check against it;
  a derived-only origin has nothing to disagree with, so a write path that types a wrong value would
  pass unseen.
- **A hygiene-check arm.** `check-memory-hygiene.sh` grades one tree; this check walks the commit
  graph, which is why it is a leg with `reads.history`, as `routed commits name a specced unit` is.
- **Ranking inside the digest.** A second spelling of the order would drift; S6 is the one order.
- **A slices plant in `record_origin.py`'s own fixture.** `find` and `show` need the kits
  `record_find.py#build_fixture` already lays out; a second layout would copy it.
- **The value table on `help/record-origin.md`.** `help/adopt.md` owns it since TOOL-dLinkedLibrary-8;
  the page links it.

## 5. Production-readiness checklist

- security — read-only: git reads with argv lists, paths from `git ls-files` and record lines only;
  an `imported:` or source path is read as a blob name, never opened from the working tree.
- perf / scale — one `read_adding_commits` call, one `read_routed_commits` pass and one
  `read_blobs_at` batch per run, whatever the record count.
- error / empty / loading states — `unarmed` with its counts when no record is graded; exit 2 on a
  shallow clone, a failed git call or a header S1 refuses, naming it; `unrecorded` in a row and a slice
  for a record with no line.
- observability — one line per red record naming the deciding commit and build.
- risks — a records commit naming no unit id leaves the landing build to the record's folder; a
  record outside every build folder whose landing commit names no id is red as `no landing build`.
- testing — every plant of section 4's table, red and green, in the selftest leg, and the `origin`
  plant of `record_find.py` in the memory-hygiene self-test.
- migration — none.
- user docs — `help/record-origin.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `python record_origin.py --fixture --plant written-predates` runs from `tools/memory-tree/`,
  it prints one line naming the planted record with `stored written` and `derived not-written` and exits
  1; with `--plant written-same-build` it exits 0.
  Red when: a record typed `written` whose subject last changed in an earlier build passes.
- **AC2** — When `--plant reconstructed-ok` runs it exits 0, and `--plant reconstructed-unresolved`
  exits 1 naming the unresolved `<sha8>`.
  Red when: a `reconstructed@` value whose commit names nothing passes.
- **AC3** — When `--plant imported-ok` runs it exits 0, and `--plant imported-memory` exits 1 naming
  `memory/DECISIONS.md`.
  Red when: a path under the memory root is accepted as an import.
- **AC4** — When `--plant reconstructed-but-written` runs, it exits 1 naming the stored value.
  Red when: the check reads only the `written` direction.
- **AC5** — When `python record_origin.py --check` runs in this repository before a
  record carrying an origin lands, it prints `origin — unarmed: 0 of <n> records carry an origin line`
  and exits 0, and `--plant unarmed` prints the same shape.
  Red when: an empty population prints a green line.
  figure: `<n>` is DERIVED at the run from the tracked records.
- **AC6** — When `python record_origin.py --rank reconstructed@abcdef12 notes.md imported:adr-1.md written`
  runs, it prints `written`, then `imported:adr-1.md`, then the
  `reconstructed@` value; an unknown value exits 2 naming it; and `--plant of` prints rank `2` for the
  `reconstructed@` record and `0` with `unrecorded` for the other.
  Red when: a `reconstructed` value ranks above a `written` one.
- **AC7** — When `python tools/memory-tree/record_find.py --fixture --plant origin` runs, each `find` row
  it prints carries six fields, the fourth `reconstructed@0123abcd notes.md` or `unrecorded`.
  Red when: a row omits the origin field.
- **AC8** — When the same plant runs `show <key>` for each record, the first line each prints reads
  `origin <value>`, and the plant ends `record-find: fixture origin · exit 0`.
  Red when: a slice renders without its origin.
- **AC9** — When `grep -n "unrecorded" record-origin.md` runs over the help page, it finds the section naming the
  legs and linking `adopt.md#what-origin-means-on-a-record`; and `python tools/govkit/docs_leg.py
  --fingerprints` prints the row `script:{prefix}/memory-tree/record_origin.py` with
  the new help page among its pages.
  Red when: the page is absent or restates the value table, or the usage row is unanchored.
- **AC10** — When a probe reads `tools/gate-legs.json` at the pass tip, the row named `record origin
  (stored origin against history)` carries `enforces` holding `practice.derive` and the row `record
  origin selftest` holds `practice.gate`, and `python tools/run-gates/leg_factory.py --list` names both
  declared in `tools/memory-tree/kit.toml`.
  Red when: a leg is hand-written into the manifest or carries no `enforces`, which
  the factory's `enforces` arm reds with no pending row to excuse it.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `routed-commits selftest` · `policy fixtures` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `docs`

The two legs S4 adds are not on the line above, since the leg join resolves a name against the
manifest at base, where neither exists yet; the arm lines below declare them. `run-gates gov canary`
and `govkit selftest` grade the rows S4 lands beside the two legs, the subject pins and the budget
row, which this unit owns (section 8 F5), so both are this unit's to green at VERIFYING and owe
nothing to TOOL-dLinkedLibrary-52.

New arm: tools/memory-tree/record_origin.py --selftest (the `record origin selftest` leg) · covers AC1 AC2 AC3 AC4 AC5 AC6 · every plant of section 4's table, the failing case a `written-predates` record the check passes, staged by making `derive_origin` answer `written` always · none

New arm: tools/memory-tree/check-memory-hygiene.test.sh (the `memory-hygiene self-test` leg) · covers AC7 AC8 · a `run_find_plant origin` line hitting the `unrecorded` row and the `origin reconstructed@` head line, the failing case staged by dropping the origin field from `run_find`'s row · none

## 8. Open questions

- **F1 — What is a record's subject, whose last change the derivation reads?** Options: (a) the
  record's served unit ids, whose last attributed commit gives the build; (b) every product path the
  record cites; (c) a typed `Subject` field. (b) reads prose for paths and cannot tell a subject from
  a mention; (c) is a typed field beside a derived one, which the retrofit record's `[origin]` bullet
  "Derived once, never typed" refuses. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most
  feature-rich survivor: it derives from the binding every record already carries and the attribution
  `routed_commits.py` already reads, and it decides the clause's planted case. widens: none · relaxes:
  none
- **F2 — Where does the check run?** Options: (a) its own leg with `reads.history`; (b) an arm of
  hygiene check 21 or another record check; (c) inside `record causes` (TOOL-dTotalRecall-19 S12).
  (b) grades the tree, not the graph; (c) puts two mechanisms behind one verdict. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3, by the tie-break: one mechanism per leg, shaped as the
  `routed commits name a specced unit` row is. widens: none · relaxes: none
- **F3 — What does a record with no origin line read as?** Options: (a) `unrecorded`, counted and
  shown, never red and ranked with `written`; (b) a dated backfill writing `written` on every landed
  record; (c) red. (b) types a value the clause derives; (c) reds every record landed before the
  door. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3: it leaves no reconstructed record able
  to read as written, since the door writes every reconstructed record's line, and it never prints
  an empty population as green. widens: none · relaxes: none
- **F4 — Is S1's origin reader an `origin` edge in `read_header_edges`' list, or a reader of its
  own?** As built the function returns a list of edge dicts and has no keys. Its readers grade that
  list: `tools/playbook/edge_grammar.py#check_header_edges` runs every edge's targets through
  `tools/playbook/edge_grammar.py#derive_target_fault`, which refuses a target holding a space or
  matching no address form, so `written` and `reconstructed@<sha8> <sources>` as targets would refuse
  every header that carries one; `tools/memory-tree/record_causes.py#derive_record_cause` and
  `tools/memory-tree/build_records.py` filter by type. Options: (a) an `origin` edge type in the list,
  with `edge_grammar.py` taught to skip its targets; (b) a reader of its own, `read_header_origin(text,
  path)` in `tree_lib.py`, walking the same head with `BIND_PREFIX` and `BIND_HEAD_LINES` and the typed
  kinds' `build_records.FIELD`, the edge list unchanged; (c) the same reader in `record_origin.py`.
  Recommendation: (b): an origin is a value, not an edge to a target, so it stays out of the graded
  edge list, and it sits beside the head walk it shares, where `record_find.py` reads it for S5 too.
  RESOLVED (agent, 2026-12-04, delegated): (b). options: (b) > (c) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — Who lands the two legs' chunk and meta rows: this unit, or TOOL-dLinkedLibrary-52 S33?**
  Rev-5 left the check leg's chunk and both legs' rows in `tools/govkit/subject-pins.tsv`,
  `tools/run-gates/selftest-budgets.txt` and `tools/run-gates/ceiling-evidence.txt` to unit 52's S33,
  and `run-gates gov canary` and `govkit selftest`, both on section 7's line, red without them.
  Options: (a) they move into this unit's S4 and Files touched; (b) they stay with unit 52, whose
  landing would then have to precede this unit's bar at VERIFYING. (b) cannot hold: unit 52 is
  DEFERRED at order 27 and this unit is order 21 (DERIVED from each spec's status header), so this unit's bar runs
  first and reds. (a) is how `TOOL-dLinkedLibrary-7` landed `annotations selftest`, with its own rows
  in `tools/govkit/subject-pins.tsv` and `tools/run-gates/selftest-budgets.txt`, and is what
  `tools/run-gates/owed_rows.py` derives, a pin row and a dossier claim owed by the diff that adds
  the leg. The selftest leg's `WHOLE_RUN` row in `tools/run-gates/foreign-prefix.gov.test.sh` stays
  with unit 52's S33: `foreign-prefix parity (every self-test at three prefixes)` is held (chunk
  `selftests`, `tools/govkit/subject-pins.tsv`) and is not on section 7's line.
  RESOLVED (agent, 2026-12-08, delegated): options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 9, the retrofit record's `[origin]`
  section, TOOL-dTotalRecall-2, -9 and -19, I20 and scout D's row for this unit.
- rev-2 · 2026-10-26 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-37, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · section 2 S4 · section 3 Edges · section 4 Files touched · section 6 AC10 ·
  re-grounded by the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`,
  row 33: both `record origin` legs are declared through `leg_factory.py new` in
  `tools/memory-tree/kit.toml`, each with its subject, ceiling and `enforces`, and
  `tools/gate-legs.json` is their render.
- rev-4 · 2026-12-03 · section 2 S1 · section 4 Inventory, Files touched · section 7 · section 8 F4 added, open · section 10 · the leg line gains `codebase-map gate coverage`, `codebase-map kit selftest`, `drift-audit selftest` and `scratch-guard self-test`, whose guards `tools/memory-tree/tree_lib.py` trips; S1 states `read_header_edges(text, path, binding=None)` as built, an edge list with no keys, and cites `BIND_HEAD_LINES` and `HEAD_EDGE_RE` by symbol; whether the origin reader is an edge or a reader of its own is the open fork F4, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 15.
- rev-5 · 2026-12-08 · section 1 · section 2 preamble, S1 to S7 · section 3 Non-goals, Edges · section 4 Evidence, The derivation, The fixture plants, Inventory, Rollout, Files touched, Alternatives rejected · section 5 · section 6 AC1 to AC10 · section 7 · section 8 F1, F4 · section 9 · section 10 · by the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-9-alignment-brief, its items R1 to R3 and its re-verification, against the run branch's head `507f1fa94`: R1, the preconditions TOOL-dTotalRecall-2, -9, -19 and -51 and TOOL-dLinkedLibrary-8 are CLOSED at the head, every symbol re-read there and cited by full path and symbol; one precondition no longer held: TOOL-dWitnessedBar-51 S12 gives no self-test tag (it leaves `leg sources` to TOOL-dWitnessedBar-28), so the selftest leg's `enforces` is re-derived by step 2 of TOOL-dWitnessedBar-11's rule as `practice.gate`, the tag the manifest's self-test legs carry; S1 is restated to F4's resolution (b), `read_header_origin` and `ORIGIN_RE`, no fork left open; R2, `record_find.py`'s fixture already lays out the kits `find` and `show` read, so the slices plant moves there as the `origin` plant, run by `check-memory-hygiene.test.sh`, and `record_origin.py`'s ninth plant is `of`; `show`'s head line is printed by `tools/memory-tree/gov_record.py#run_read_verb`, so `gov_record.py` joins Files touched, the slice and `budget` unchanged; `help/adopt.md` owns the value table since unit 8, so S7's page links it, and a page command needs a `[[usage]]` row, so `tools/govkit/usage.toml` joins Files touched; the leg's `reads.history` sits in its `[gate_leg.gov]` sub-table, added by hand since `leg_factory.py new` takes no reads flag; R3, the origin S1 reads is what unit 8 landed: `write_new_record`'s `reconstructed_from` and `imported_from`, `derive_record_origin`'s three values, a typed kind's `- **Origin:**` field after `- **Made-by:**` and an untyped kind's column-0 `**Origin:**` line after its last header line; a dossier landed under the map's `features/` carries the line with no Serves line, outside the population. Every bare line cite is re-spelled as a path with a symbol or a section, every section sign before a digit by name, and no version constant or `gov:kit` marker is touched. `tools/gate-legs.json` is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`, whose re-stamp joins Files touched. The leg line, re-derived by `check-spec-tokens.py --legs-for` over the paths left, gains `recall floor`, `recall floor arms`, `govkit selftest`, `govkit refusal join`, `govkit acceptance matrix` and `docs`. Hand-offs: TOOL-dLinkedLibrary-52's S32 names `practice.verify` for `record origin selftest`, which now carries `practice.gate`, left to that spec's next revision, its Edges bullet unmoved; TOOL-dLinkedLibrary-2's `origin_rank` and `--of` and TOOL-dLinkedLibrary-37's `derive_origin`, table, plant name and page are unchanged.
- rev-6 · 2026-12-08 · section 2 S4, S6 · section 3 Edges · section 4 Inventory, Files touched · section 7 · section 8 F5 added, resolved · section 9 · section 10 · by the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-9-revision-brief, for the DIVERGENCE the build pass of run `wf_b74b1be7-3a5` returned at the run branch's head `3998d5c99`, the status left INPROGRESS: D1, the hook's coverage step `tools/codebase-map/test_codebase_map.py#test_every_inventory_key_is_claimed_or_baselined` refused the pass's commit with both legs unclaimed, so S4 appends both names to the `gate-legs` list of `memory/map/features/memory-tree-hygiene.md`, which joins Files touched, and the claim comes back from TOOL-dLinkedLibrary-52, whose S33 and Edges bullet from this unit move to match; D2, `python tools/lexicon/lexicon.py --suggest origin_rank --as py.function` refuses `origin` as a verb and the verb-offender pin of `.lexicon.conf` stays, so S6, the Inventory, the Edges bullet to TOOL-dLinkedLibrary-2 and section 10 spell the rank `derive_origin_rank`, and the mirrors move in TOOL-dLinkedLibrary-2 (its preconditions, S4 and Edges bullet from this unit) and TOOL-dLinkedLibrary-37 (its Non-goals bullet on an under-claiming writer); D3, the new fork F5, resolved (a): the check leg's chunk `records` and the legs' rows in `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt` (the held selftest leg's alone) and `tools/run-gates/ceiling-evidence.txt` move into S4 and Files touched, section 7 states that `run-gates gov canary` and `govkit selftest` are this unit's to green, and the Edges bullet to TOOL-dLinkedLibrary-52 leaves it the `WHOLE_RUN` row alone; D4, no plant, flag, leg, criterion or other function is renamed.

## 10. Reuse audit

The seams extended are the one header reader `tools/memory-tree/tree_lib.py#read_header_edges`
(TOOL-dTotalRecall-19 S1), whose head walk `read_header_origin` reuses through `unfenced_lines`,
`BIND_RE`, `BIND_PREFIX`, `BIND_HEAD_LINES` and `build_records.FIELD`, rather than a second spelling of
a record's head; the history readers `tools/memory-tree/tree_lib.py#read_adding_commits` and
`tools/memory-tree/tree_lib.py#read_blobs_at` and the one log pass
`tools/memory-tree/routed_commits.py#read_routed_commits` with `build_id_re` and `extract_unit_ids`,
each re-read at `507f1fa94`; `record find` and `record show`
(`tools/memory-tree/record_find.py#run_find`, `tools/memory-tree/record_find.py#read_section`,
`tools/memory-tree/gov_record.py#run_read_verb`), whose row and slice gain the field; their fixture
`tools/memory-tree/record_find.py#build_fixture`, which the `origin` plant extends; and the memory root
read `tools/memory-tree/design_lib.py#read_design_conf`, as the door's
`tools/memory-tree/build_records.py#derive_record_origin` reads it. `derive_record_origin` checks the
caller's flags against the tree at write time; `derive_origin` re-derives from history at the landing
commit, independently of it, which is the clause, so it calls none of the door's checks.
`python tools/codebase-map/reuse_lookup.py "re-derive a record's origin from the commit history that
added it and compare with its stored field"` ranked name stems (`records`, `field`, `build_commit`,
`resolve_compare_base`, `read_records`); none derives a record's provenance, so no existing seam fits
the derivation and S2 adds it beside the readers it calls. Scout D's row named `Caused-by`
(TOOL-dTotalRecall-19) as the nearest precedent of a door-written field checked against history;
`record_origin.py` follows that unit's `tools/memory-tree/record_causes.py` shape. The rank is
`derive_origin_rank`, the one ordering of the three values: `git grep -n "origin" tools/` at
`3998d5c99` finds no ranker of them, so S6 adds it beside `derive_origin`, and TOOL-dLinkedLibrary-2
calls it through `--of` rather than spelling a second order.

Recall terms used: `python tools/memory-recall/query.py "how is a record's origin derived from history and checked against its stored value" --terms "origin written reconstructed imported derived history landing build subject last-changing commit record door"`
