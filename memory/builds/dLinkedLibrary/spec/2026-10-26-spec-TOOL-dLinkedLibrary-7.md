# TOOL-dLinkedLibrary-7 — the `annotations` leg, the lookup under `annotations.lookup`, the read hook on shell reads, and the follow-through test

**Status:** CLOSED · rev-8 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 15 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0244@e14fc5fd whole
**Carries:** node:policy-key.annotations.lookup
**Carries:** node:system.annotations

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-7-deviation-71.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-7-deviation-71.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-7-deviation-72.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-7-deviation-72.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-7-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-7-acceptance-ledger.md) | journal | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-7-widen-17.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-7-widen-17.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-28.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-28.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-39.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-39.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-51.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-51.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-52.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-52.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-53.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-53.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-54.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-54.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-55.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-7-red-fix-55.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-7-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-7-1-spec-writer.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-7-fix-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-fix-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The annotation checks need one leg that runs them, a lookup that finds notes by tag or path, and a
push that reaches the reads agents actually make. `pushed-at-read` reaches 3 to 5% of code reads
(gap-mem-19), since a Read hook misses reads made through the shell. The follow-through test that is
to choose that hook decides nothing: it has no threshold, sample size or window, and its measure
cannot separate following a pointer from working on the same build (gap-mem-12).

This unit adds the `annotations` leg over the arms TOOL-dLinkedLibrary-4, TOOL-dLinkedLibrary-11,
TOOL-dLinkedLibrary-12 and TOOL-dLinkedLibrary-17 built. It adds the lookup, which answers from the
marker query, from the map's index rows where the map is installed, or from both, as
`annotations.lookup` says (AN-1). It adds the read hook on Read, Grep and shell reads (AN-2). It adds the
follow-through test, its threshold, sample size and window fixed here and its measure counting a
follow only across builds. The design is the systems record
`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md`, its sections
`[design-annotations]` and `[answers]`.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at the run branch's head `305dfeee9`:

| Precondition | Where | Built by | The shape this unit relies on |
|---|---|---|---|
| the arm table | `tools/memory-tree/annotations.py#ARMS` | TOOL-dLinkedLibrary-4, TOOL-dLinkedLibrary-11, TOOL-dLinkedLibrary-12, TOOL-dLinkedLibrary-17 | keys in order `markers`, `grammar`, `resolve`, `feature`, `span`, `budget`; each value called as `arm(root, conf)`, returning `(exit, lines)` |
| the markers arm | `tools/memory-tree/annotations.py#check_marker_words` | TOOL-dLinkedLibrary-12 | `(root, conf, registry=None)`; each line opens `annotations: markers: ` |
| the grammar arm | `tools/memory-tree/annotations.py#check_grammar` | TOOL-dLinkedLibrary-4 | `pushed-at-read` grades as `voluntary` |
| the resolve arm | `tools/memory-tree/annotations.py#check_resolve` | TOOL-dLinkedLibrary-4; its population TOOL-dLinkedLibrary-44's | compared with the `annotation-resolve-legacy` rows |
| the feature arm | `tools/memory-tree/annotations.py#check_feature_anchors` | TOOL-dLinkedLibrary-4 | held whatever `annotations.grammar` says |
| the span arm | `tools/memory-tree/annotations.py#check_note_spans` | TOOL-dLinkedLibrary-17 | run alone by `annotations.py check --only span` |
| the budget arm | `tools/memory-tree/annotations.py#check_block_budget` | TOOL-dLinkedLibrary-11 | compared with the `untouched-long-blocks` rows; no compare base refuses, exit 2 |
| the scan | `tools/memory-tree/annotations.py#scan_annotations` | TOOL-dLinkedLibrary-4 | `(root, rev=None)`, rows `{path, line, word, tags, definition, target, refs, block_end, rule}` |
| the index | `memory/map/generated/annotations.json`, written by `tools/codebase-map/gen_map.py#_render_annotation_index` from `annotations.py index` | TOOL-dLinkedLibrary-4 | a JSON list of the scan's rows, `[]` where the tree holds none |
| the verbs | `tools/memory-tree/annotations.py#main` | TOOL-dLinkedLibrary-4, TOOL-dLinkedLibrary-11, TOOL-dLinkedLibrary-17 | `check [--only <arm>] [--base <rev>] [--measure]`, `index`, `spans`, `span-share`, `--fixture --plant <case>`, `--selftest`; `check` runs the arms in table order and exits the highest arm exit |
| the plants | `tools/memory-tree/annotations.py#derive_plants`, `tools/memory-tree/annotations.py#run_plant` | TOOL-dLinkedLibrary-4 | each variant `(label, files, policy, then, arm, exit, wants)`, `arm` an `ARMS` key, `scan`, `carry`, `spans` or `span-share`; `tools/memory-tree/annotations.py#run_selftest` runs every plant |
| the policy read | `tools/memory-tree/annotations.py#read_arm_policy` over `tools/memory-tree/tree_lib.py#read_policy_value` | TOOL-dLinkedLibrary-4; TOOL-aNimbleMend-8 S7 | `read_arm_policy(root, key, values)`: the key at the landed revision, the first of `values` where no policy kit resolves, ValueError outside them |
| the hook's readers | `tools/hooks/scratch-guard.js#scanCommandHeads`, `tools/hooks/scratch-guard.js#buildComparablePath`, `tools/hooks/scratch-guard.js#resolveToplevel`, `tools/hooks/scratch-guard.js#resolveCommonDir`, `tools/hooks/scratch-guard.js#resolveKitDir`, `tools/hooks/scratch-guard.js#readPolicyValue` | the hooks kit; the policy read KICK-dKeptSession-8 S5 | each a member of its `module.exports`; `readPolicyValue(key, top)` answers `{ value }`, `{ absent: true }` or `{ refused }` and never throws |
| the bash rule | the `resolve_bash_js` block, canonical `tools/lib/resolve_bash.js#scanBash` | TOOL-dWitnessedBar-26 | carried inline between its `// >>> resolve_bash_js` markers, as `tools/policy/policy-mirror.js` and `tools/unattended/stop-guard.js` carry it |
| the leg factory | `tools/run-gates/leg_factory.py#run_new` | TOOL-dWitnessedBar-11 | `new <name>` with `--kit <id>` or `--exempt <why>`, then `--argv`, `--subject`, `--purpose`, `--enforces`, and optionally `--tests`, `--guard`, `--stage`, `--chunk`, `--ceiling`; it appends the declaration and renders the manifest through `tools/run-gates/leg_factory.py#run_write` |
| the transcripts | `tools/runlog/extract.py#resolve_session_tree`, `tools/runlog/extract.py#read_records`, `tools/runlog/extract.py#extract_segments` | the runlog kit | one session's records, and a shell command's segments |

- **S1** — The leg `annotations`, declared once by `python tools/run-gates/leg_factory.py new
  annotations --kit memory-tree --argv '["python3", "{kit}/annotations.py", "check", "--only",
  "markers,grammar,resolve,feature,span"]' --subject repo --chunk declarations --stage step.test
  --tests feature.annotation-style --enforces practice.one-fact --purpose "runs the annotation checks
  over the tracked tree"`. That call appends a `[[gate_leg]]`
  row and its `[gate_leg.gov]` sub-table to `tools/memory-tree/kit.toml` and renders
  `tools/gate-legs.json`. It takes no `--guard`, so the leg runs on every bar as `drift-audit records`
  does. Its `ceiling` is measured at its first clean run and written into the `[gate_leg.gov]`
  sub-table, and `leg_factory.py --write` renders it. `annotations.py check` with no `--only` runs
  every entry of `tools/memory-tree/annotations.py#ARMS` in one process and exits the highest arm
  exit: 1 where an arm finds, 2 where an arm refuses.
  - The arm set (section 8 F6): `tools/memory-tree/annotations.py#main` takes `--only` as one
    `ARMS` key or a comma-separated set of them, and runs the named arms in table order in one
    process, exiting the highest arm exit. A member outside `ARMS`, an empty member or a repeated
    `--only` prints the usage line and exits 2, and `--measure` still takes exactly one arm, `resolve`
    or `budget`. The leg's set names every arm but `budget`, which is held dark: the leg does not run
    it, and the repair unit section 8 F6 recommends turns it on by re-declaring the leg's argv as
    `check` with no `--only`. Until then the bar grades no touched block's length, no note head's
    bytes and no `untouched-long-blocks` row; the arm's plants still run red and green under
    `annotations selftest`.
  - The leg's name is the `leg` value of TOOL-dLinkedLibrary-11's two `[[ledger]]` rows in
    `tools/memory-tree/kit.toml`, `annotation-resolve-legacy` and `untouched-long-blocks`, which key
    both populations to this leg. Both homes are seeded at the head,
    `memory/project/annotation-resolve-legacy.txt` and `memory/project/untouched-long-blocks.txt`; the
    second is compared on the bar once `budget` is on.
  - The precondition, at the run branch's head: the leg's own argv, `annotations.py check --only
    markers,grammar,resolve,feature,span`, exits 0. The rev-5 pass observed those five arms print no
    finding at `4a4a53563` (DERIVED, the divergence brief
    2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief), and this spec pass runs no arm. So the
    pass runs the leg's argv before it declares the leg. Where an arm of the set finds there, the pass
    declares nothing and returns a divergence naming the arm and its findings, since each arm's unit
    is CLOSED and a leg landed red holds every bar. A `budget` finding is no divergence, since the leg
    does not run that arm.

  Beside it, the module's own suite gets its leg, `annotations selftest`, declared the same way:
  `--kit memory-tree --argv '["python3", "{kit}/annotations.py", "--selftest"]' --subject kit --chunk
  selftests --guard '["{kit}/", "{prefix}/playbook/", "{prefix}/policy/"]' --stage step.test --tests
  feature.annotation-style --enforces practice.gate --purpose "arms the annotation checks over
  scratch trees"`. The guard is the memory-tree kit and the two sibling kits the plants reach at call
  time, the playbook kit's `record_extract.py` and `code_record.py` and the policy kit's reader
  (`tools/memory-tree/kit.toml`, its `requires_if` rows naming TOOL-dLinkedLibrary-12 and
  TOOL-dLinkedLibrary-17). Each declaration carries `enforces`, since
  `tools/run-gates/leg_factory.py#check_enforces` reds a leg with none that `core-pending.txt` does not
  excuse, and `new` refuses one without it. The tags come by step 2 of TOOL-dWitnessedBar-11's enforces
  rule, the practice whose line states the rule a red of the leg reports broken. A red of `annotations`
  is a code note that points at no record or holds what a record owns, so `practice.one-fact`. A red of
  a self-test is a check whose failing case no longer reds, so `practice.gate`, as
  `format-guard self-test` and `spawn-guard self-test` carry it in `tools/gate-legs.json`. Both legs'
  meta rows land with them: `tools/govkit/subject-pins.tsv` regenerated by `python
  tools/govkit/govkit.py selfcheck --write`, the self-test's row in
  `tools/run-gates/selftest-budgets.txt`, and both leg names in the `gate-legs` list of
  `memory/map/features/annotation-style.md`. Observed by AC1, AC2 and AC10.
- **S2** — The lookup, `lookup_annotations(root, value, tags=(), paths=())` in
  `tools/memory-tree/annotations.py`, behind a `lookup` verb of `tools/memory-tree/annotations.py#main`:
  `annotations.py lookup (--tag <tag> | --path <path>)... [--json]`. Its value is read once per run by
  `read_arm_policy(root, LOOKUP_KEY, LOOKUP_VALUES)`, the two constants declared beside
  `GRAMMAR_KEY` as `"annotations.lookup"` and `("query-and-map", "query", "map-index")`, the first the
  catalogue's default. The marker query is `scan_annotations(root)` over the working tree, always
  fresh. The map index is the rows of `<MAP_ROOT>/generated/annotations.json`, `MAP_ROOT` read from
  `.codebase-map.conf` as `tools/memory-tree/annotations.py#derive_map_files` reads it, `memory/map`
  where that file is absent; an absent index file is the map not installed. A row matches a `--tag`
  where its `tags` holds the tag, and a `--path` where its `path` is the path or lies under it.
  `query-and-map`, the default, returns the union keyed by path and line, each row marked `query`,
  `map` or `both`. `query` returns the marker query alone. `map-index` returns the index alone. Where
  the map is not installed, `map-index` and `query-and-map` print `annotations lookup · map: not
  installed — the marker query answers` on stderr and return the marker query. Each text row reads
  `<path> · line <line> · <tags> · <definition> → <target>[ · refs <refs>] · <mark>`; `--json` prints the
  rows as one JSON list, each object the scan's fields and `source`. A refused policy read exits 2
  naming the key. `tools/memory-tree/annotations.py#run_plant` gains two `arm` values, `check`, every
  `ARMS` entry run as `main`'s loop runs them, or the arms of `<set>` under `check:<set>`, the set
  `--only` takes (S1), and `lookup`. Observed by AC2 and AC3.
- **S3** — The read hook, `tools/hooks/annotations-read.js`, PostToolUse on `Read|Grep|Bash|PowerShell`
  through `tools/hooks/annotations-read.fragment.json`, whose fields are those
  `tools/hooks/format-guard.fragment.json` holds. It is merged into `.claude/settings.json` by `python
  tools/settings-merge.py --fragment tools/hooks/annotations-read.fragment.json`. The hook requires
  `scratch-guard.js` beside it, as `tools/hooks/format-guard.js` does, and takes every reader from that
  module's exports; it never `require`s a sibling kit itself (section 8 F5).
  - The value: `readPolicyValue("annotations.grammar", top)`, `top` from `resolveToplevel`. The hook
    exits 0 printing nothing unless the answer is `{ value: "pushed-at-read" }`, so an absent or
    refused read pushes nothing.
  - Its paths: a Read's `file_path` and a Grep's `path`. For a Bash or PowerShell `command`, each
    entry of `scanCommandHeads(command, 0, { tool })` whose `head` is `grep`, `rg`, `sed` given `-n`,
    `cat`, `head`, `tail`, `git grep`, `git show <rev>:<path>`, `Get-Content` or `Select-String`, its
    path words being the words after the pattern that open with no `-`. A `cd <dir>` entry re-roots the
    entries after it, and a `git -C <dir>` re-roots its own.
  - Each path is resolved against its root after `buildNativePath`, and kept where its
    `buildComparablePath` form lies under that of `top`, folded to repo-relative.
  - A path already pushed this session is skipped: the list is
    `<resolveCommonDir(top)>/annotations/pushed-<session_id>.txt`.
  - For the rest it runs the launcher, found by `resolveKitDir("memory-tree", "annotations.sh",
    __dirname)`, as `annotations.sh lookup --path <path>... --json`. Its bash is the one the inline
    `resolve_bash_js` block's `scanBash({ script: <the launcher> })` finds, never the bare name, and
    its environment omits the git location variables, as `tools/policy/policy-mirror.js` builds its `ENV`.
    The run is bounded by `ANNOTATIONS_READ_BOUND_MS = 4000` (PINNED in this spec).
  - It emits `{ hookSpecificOutput: { hookEventName: "PostToolUse", additionalContext } }`, as
    `tools/unattended/mail-notice.js#main` emits it, at most 2,048 bytes (PINNED in this spec), a
    directory argument's tracked files nearest first, then appends the emitted paths to the list.
  - It never blocks: a throw, a refusal, an absent kit, an unresolved bash or a timeout prints nothing
    and exits 0.

  Observed by AC4 and AC5.
- **S4** — The launcher, `tools/memory-tree/annotations.sh`, shaped as `tools/memory-tree/merge-rows.sh`
  is: the inline `resolve_python` and `refuse_wrong_shell` blocks, `refuse_wrong_shell || exit 2`
  before `PY=$(resolve_python) || exit 2`, then `exec "$PY" "$HERE/annotations.py" "$@"`.
  `tools/lib/resolve-python.test.sh` derives each block's copy population by scanning the tracked
  `*.sh`, `*.py` and `*.js` files for the block's `>>> <stem>` marker. So the launcher's two copies join
  their `PARITY_ROWS` rows and the wrong-shell coverage arm, and the hook's `resolve_bash_js` copy
  joins its row, with no edit to that suite. The exports of `tools/hooks/scratch-guard.js` gain
  `buildNativePath`, the one reader the hook needs that its `module.exports` does not hold. Observed by
  AC4.
- **S5** — The hook's own suite, `tools/hooks/annotations-read.test.sh`, and its leg
  `annotations-read self-test`. It is declared by `python tools/run-gates/leg_factory.py new
  "annotations-read self-test" --exempt "<why>" --argv '["bash", "{prefix}/hooks/annotations-read.test.sh"]'
  --subject kit --chunk selftests --stage step.test --tests feature.annotation-style --enforces
  practice.gate --purpose "tests the hook pushing notes at a code read"`, with the guard
  `{prefix}/hooks/annotations-read.js`, `{prefix}/hooks/annotations-read.test.sh`,
  `{prefix}/hooks/scratch-guard.js`, `{prefix}/memory-tree/annotations.py`,
  `{prefix}/memory-tree/annotations.sh` and `{prefix}/lib/`. That writes an `[[exempt_leg]]` row of
  `tools/govkit/registry.toml`, as `format-guard self-test` is one: the suite is withheld from an
  adopter, and that row's `why` records that a descriptor row naming a leg the target cannot carry
  reds the deployer. The `why` says the same of this suite. The `[[files]]` rows go in
  `tools/hooks/kit.toml`: the hook and its fragment `engine`, each `to` its `{prefix}/hooks/` path, and
  the suite `project-owned`, as format-guard's three are. Its row goes in
  `tools/run-gates/selftest-budgets.txt`, and the hook's name in the dossier's `harness-hooks` list.
  Observed by AC4, AC5 and AC10.
- **S6** — The follow-through test, `tools/runlog/follow_through.py`, over the transcripts the runlog
  kit already reads, through `tools/runlog/extract.py#resolve_session_tree`,
  `tools/runlog/extract.py#read_records` and `tools/runlog/extract.py#extract_segments`. A qualifying
  read is a Read or shell read of a tracked code file whose read region, taken from the file at the
  last commit before the read's timestamp, holds a comment citing an id or a `memory/` path. A follow
  is a read, within the next 10 tool calls of that session (PINNED, section 8 F2), of the cited path or
  of a `memory/` record whose file name holds the cited id. The measure that separates following a
  pointer from working on the same build: a follow counts only when the cited record's build is none of
  the builds whose `memory/builds/<slug>/` paths the session read or wrote before the code read. The
  rest are printed as `same-build`, never counted. The control is the same count for the ids of the
  next qualifying file in path order that the session did not read. It prints `follow-through ·
  <window> · <n> reads · cross-build <k> (<p>%) · control <c>% · same-build <s>` and, given
  `--baseline <since>..<until> --after <since>..<until>`, one verdict. Observed by AC6 and AC7.
- **S7** — The test's parameters, fixed here before it runs (section 8 F2), each PINNED in this spec:
  - the after window is the 30 days starting 7 days after the `annotations` leg's landing commit
    (PINNED), and the baseline window the 30 days before that commit (PINNED);
  - each window needs at least 200 qualifying reads across at least 10 sessions (PINNED), else the
    verdict is `insufficient`;
  - the follow window is 10 tool calls (PINNED), and the 3-call exact rate is printed beside it
    (PINNED);
  - the verdict is `keep voluntary` when the after window's cross-build rate is at least the
    baseline's plus 2 percentage points and at least the after control's plus 2 points (PINNED), and
    `choose pushed-at-read` otherwise.

  At the pass the baseline is measured on the 30 days before the pass (PINNED), its line recorded in
  the acceptance ledger. The after run is an ask the pass files in
  `memory/builds/dLinkedLibrary/BACKLOG.md` (section 8 F3). Observed by AC7.
- **S8** — The `[[key]]` row `annotations.lookup` of `tools/policy/catalogue.toml` gains a `summary`
  and the `usage` `annotations.lookup = "query"`. The name leaves `tools/policy/unsummarised-keys.txt`
  through `python tools/policy/policy.py lists --write`. `help/reference/policy.md` gains the key's
  section and its `policy:annotations.lookup` anchor through `python tools/playbook/render_playbook.py
  --reference`. `.governance/policy.json` is re-rendered by `python tools/policy/policy.py mirror
  --write` in a second commit, as TOOL-dLinkedLibrary-1's `5e2aa6764` did. Observed by AC8.
- **S9** — `help/annotations.md`, as it stands with TOOL-dLinkedLibrary-11's `## The comment budget`
  section and its two `legacy_ledger.py` usage anchors, is extended:
  - `## What the checks refuse` says the bar runs every arm but `budget` as the `annotations` leg,
    that `budget` runs by hand through `check --only budget` until the repair unit section 8 F6
    recommends turns it on, and spells the verb's line as `check [--only <arm>[,<arm>]...] [--base
    <rev>]`.
  - `## The two keys` is retitled `## The three keys`, and its table gains `annotations.lookup` with
    its three values and default.
  - A lookup section shows `python tools/memory-tree/annotations.py lookup --tag <tag>`, `--path` and
    `--json`, under one `script:tools/memory-tree/annotations.py#lookup` anchor. Its `[[usage]]` row,
    verb `lookup` and flags `--tag=`, `--path=` and `--json`, is added to `tools/govkit/usage.toml`.
  - A read-hook section says when the hook fires and what it pushes, under one `hook:annotations-read`
    anchor, the row `tools/govkit/docs_leg.py#read_hook_usage` reads from the fragment.
  - A follow-through section says how to read the verdict, under one
    `script:tools/runlog/follow_through.py` anchor, its `[[usage]]` row's flags `--baseline=` and
    `--after=`.

  The page anchors no member another page under `help/` anchors: `help/tags.md` holds
  `script:tools/memory-tree/annotations.py#check` and `script:tools/memory-tree/annotations.py`, and
  `help/reference/policy.md` holds `policy:annotations.lookup` (S8). Each fingerprint is the one
  `python tools/govkit/docs_leg.py --fingerprints` prints. A fenced block the docs leg's `--run` arm
  cannot run in a scratch adopter carries its `run: no` line with the reason. Observed by AC9.

## 3. Non-goals (OUT)

- The arms the leg runs: their units' (the precondition table). This unit adds no rule to any arm.
- Redefining which comment blocks the `budget` arm counts as touched, and turning that arm on in the
  leg: the repair unit section 8 F6 recommends.
- The work order's code-notes slot and `annotations.delivery`: dFurnishedOrders', which reads S2's
  lookup.
- Widening `tools/memory-recall/recall-opened.js`. It observes which recall hit was read and pushes
  nothing; the push is a different mechanism with a different kit's policy, so it is its own hook
  (section 8 F1).
- Switching any repository's `annotations.grammar`. The verdict recommends; the owner's policy file
  sets the value.
- Reading a shell command's output. The hook reads its path arguments only, as AN-2 designs it.
- Moving a `KIT_*_VERSION` constant or a `gov:kit` marker: the lander mints them at landing.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-12` — `marker`, the registry `check_marker_words` grades as the leg's `markers` arm, and `annotations.py`'s `ARMS` table and `annotations.py --selftest`, which the two legs run
- **consumes-from** `TOOL-dLinkedLibrary-4` — `parse_note_line`, with `scan_annotations`, `annotations.json` and the `grammar`, `resolve` and `feature` arms behind `annotations.py check`; and `pushed-at-read`, the value whose hook this unit builds
- **consumes-from** `TOOL-dLinkedLibrary-17` — `check_note_spans`, the leg's `span` arm, run alone by `annotations.py check --only span`
- **consumes-from** `TOOL-dLinkedLibrary-11` — `annotation-resolve-legacy`, with `untouched-long-blocks` and `check_block_budget`, the populations whose `[[ledger]]` rows name this unit's leg as their `leg`, and the `budget` arm, which the leg holds dark (section 8 F6)
- **consumes-from** external — the memory-tree policy read `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8), the hooks kit's exported readers `tools/hooks/scratch-guard.js#readPolicyValue` and `tools/hooks/scratch-guard.js#scanCommandHeads`, the `resolve_bash_js` block, TOOL-dWitnessedBar-11's leg factory, `settings-merge.py --fragment` and the runlog kit's transcript readers
- **hands-off** `TOOL-dLinkedLibrary-52` — the `annotations selftest` and read-hook legs and the read hook's bounds, which unit 52 completes (ids 37, 48, 73)
- **hands-off** `TOOL-dLinkedLibrary-107` — the `annotations` leg's `--only` arm set, which unit 107, the repair unit section 8 F6 recommends, re-declares as plain `check` with no `--only`, turning the `budget` arm on once it redefines a touched comment block and observes the predicate over the real tree

## 4. Design

### Evidence

- `tools/memory-recall/recall-opened.js` is the only hook on Read at the head: PostToolUse, matcher
  `Read` (`tools/memory-recall/recall-opened.fragment.json`), telemetry only, and it fails open, its
  stdin handler exiting 0 on any throw. The other PostToolUse hooks read no path:
  `tools/process-monitor/procmon-hook.fragment.json` on `Bash|PowerShell` and
  `tools/unattended/mail-notice.fragment.json` on `*`.
- `tools/unattended/mail-notice.js#main` already emits PostToolUse
  `hookSpecificOutput.additionalContext`, the channel section 8 F4 found in the harness's schema.
- scratch-guard's `module.exports` holds `scanCommandHeads`, which returns each command segment as
  `{ text, head, argv }` for Bash and for PowerShell, and `buildComparablePath`, `resolveToplevel`,
  `resolveCommonDir`, `resolveKitDir`, `resolvePolicyHelper` and `readPolicyValue`. It defines and does
  not export `tools/hooks/scratch-guard.js#buildNativePath`. `tools/unattended/gate-guard.js#readTokenAt`
  is a diverged copy of `tools/hooks/scratch-guard.js#readTokenAt`, taking a third `stop` argument, so
  a further copy is refused and the hook requires the original.
- `tools/hooks/format-guard.js` already requires `scratch-guard.js` beside it, and
  `tools/hooks/kit.toml` ships the two to one directory.
- `tools/hooks/scratch-guard.js#readPolicyValue` is the hooks kit's one in-process policy read
  (KICK-dKeptSession-8 S5): it requires the file `tools/hooks/scratch-guard.js#resolvePolicyHelper`
  names, the policy kit's `policy-mirror.js` located by `resolveKitDir`, and maps every failure to
  `{ absent }` or `{ refused }`. `tools/policy/policy-mirror.js` exports `readPolicy`, `PolicyRefusal`,
  `readLandedRevision` and `POLICY_REL`, and carries the `resolve_bash_js` block inline.
- `tools/hooks/agent-cap.js` is no longer in the tree; its spawn check is
  `tools/roles/spawn-guard.js`'s since TOOL-dBoundRoles-25.
- `format-guard self-test` is an `[[exempt_leg]]` of `tools/govkit/registry.toml`, and
  `tools/hooks/kit.toml` declares no `[[gate_leg]]`.
- The research's measure, in
  `memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-annotations.md`,
  its section `Q2, whether agents use annotations` (the figures PINNED there, 2026-10-15): 2,866 code
  reads, 1,870 holding an id or pointer, 205 followed within 10 calls (11.0%), control 6.1%, exact
  within 3 calls 2.5%, and "the hits are mostly sessions already working on that build". Its B4 rule,
  in its `Candidates` section: "If follow-through stays at or below the 11% baseline, B loses to C".

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `annotations` | gate leg | none |
| `annotations selftest`, `annotations-read self-test` | gate legs | none |
| `lookup_annotations` | function, `annotations.py` | `py.function`, asked at the pass |
| `LOOKUP_KEY`, `LOOKUP_VALUES` | constants, `annotations.py` | none declared |
| `lookup`, `--tag`, `--path`, `--json` | verb and flags of `annotations.py` | none |
| `leg-all-arms`, its `leg-set` variant, `lookup-values` | plants of `annotations.py` | none |
| `check:<set>` | a plant `arm` value of `annotations.py` | none |
| `tools/memory-tree/annotations.sh` | launcher | none |
| `tools/hooks/annotations-read.js`, its fragment and suite | hook | none |
| `ANNOTATIONS_READ_BOUND_MS` | constant, the hook | none declared |
| `tools/runlog/follow_through.py`, `derive_follow_through` | module and function | `py.function`, asked at the pass |
| `--baseline`, `--after` | flags of `follow_through.py` | none |
| `keep voluntary`, `choose pushed-at-read`, `insufficient` | verdict words | none |

### Rollout

The leg is live at landing and grades the tree under the defaults with every arm but `budget`, which
stays dark until the repair unit section 8 F6 recommends re-declares the leg's argv. The hook is wired at landing and
silent under every value but `pushed-at-read`; an adopter receives it with the hooks kit and its
fragment, merged by `settings-merge.py --fragment`.

`memory/map/generated/symbols.json` and `memory/map/generated/annotations.json` are left out: a pass
may rewrite them undeclared, so the pass runs their generator, `python tools/codebase-map/gen_map.py
--write`, and stages what it rewrites. This unit edits no generator of an index `.unattended.conf`
declares under `GENERATED_INDEXES`.

### Migration

None. No repository's policy value changes, and the leg's first run reads the populations
TOOL-dLinkedLibrary-11 seeded.

### Files touched (estimate)

- `tools/gate-legs.json`: rendered by `leg_factory.py new` and `--write` from the three declarations
- `memory/guides/SESSION-KICKOFF.md`: its `last-audit:` re-stamp and nothing else, since its `watch:`
  line lists `tools/gate-legs.json`, as TOOL-dLinkedLibrary-1 (`97e6a26f2`) and TOOL-dLinkedLibrary-6
  (`68bc8e3d5`) re-stamped it; no other path here is on that list
- `tools/memory-tree/annotations.py`: S2 and its two plants; `tools/memory-tree/annotations.sh` (new): S4
- `tools/memory-tree/kit.toml`: S1's two `[[gate_leg]]` declarations
- `tools/govkit/registry.toml`: S5's `[[exempt_leg]]` row
- `tools/hooks/annotations-read.js`, `tools/hooks/annotations-read.fragment.json`,
  `tools/hooks/annotations-read.test.sh` (new): S3, S5
- `tools/hooks/kit.toml`: S5's `[[files]]` rows; `tools/hooks/scratch-guard.js`: the `buildNativePath`
  export
- `.claude/settings.json`: the hook's entry, merged by `settings-merge.py --fragment`
- `tools/govkit/subject-pins.tsv`, regenerated by `govkit.py selfcheck --write`, and
  `tools/run-gates/selftest-budgets.txt`: the legs' meta rows
- `memory/map/features/annotation-style.md`: its `gate-legs` and `harness-hooks` lists
- `tools/runlog/follow_through.py` (new), `tools/runlog/selftest.py`: S6, its plants
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `help/reference/policy.md`,
  `.governance/policy.json`: S8
- `memory/builds/dLinkedLibrary/BACKLOG.md`: S7's ask
- `help/annotations.md`, `tools/govkit/usage.toml`: S9

### Alternatives rejected

- **Six legs, one per arm.** Each leg trips the growing set of meta-gates the bug class
  `a-new-leg-trips-a-growing-set-of-meta-gates` records; one leg running one process holds the arms.
- **A `[[gate_leg]]` in `tools/hooks/kit.toml` for the hook's suite.** The suite is withheld from an
  adopter, so the descriptor would name a leg the target cannot carry, which reds the deployer.
- **The hook parsing commands with `buildCommandView` and `readTokenAt`.** `scanCommandHeads`, already
  exported, returns each segment's head and words for Bash and PowerShell; the pair would need a second
  export and re-implement its segmenting.
- **Parsing a shell command's output for paths.** AN-2 reads arguments only, and output is the bytes
  a push would then repeat.
- **A follow counted whenever the cited record is read.** That is the research's measure, which cannot
  tell a pointer from a session already on that build.

## 5. Production-readiness checklist

- security — the hook writes only its per-session list under the git common dir, interpolates no path
  into a command line, passes paths to the launcher as arguments, and runs no bare `bash`; a refusal
  never blocks a read.
- perf / scale — under every value but `pushed-at-read` the hook costs one in-process
  `readPolicyValue` per matched call, the read scratch-guard's own arms make. Under it, one `scanBash`
  resolution and one bounded launcher run per call with an unpushed code path.
- error / empty / loading states — the lookup prints `not installed` for an absent map and answers from
  the marker query; the test prints `insufficient` under its floor and chooses nothing.
- observability — the leg prints each arm's summary line; the test prints its counts and windows.
- risks — a same-build session that never reads its build folder before the code read counts as
  cross-build; the control is measured the same way, so the bias falls on both sides of the lift. The
  leg does not run `budget` until the repair unit turns it on, so a long touched block lands
  ungraded until then (section 8 F6).
- testing — the plants of section 6 and the hook's suite.
- migration — none.
- user docs — `help/annotations.md` and `help/reference/policy.md`, S8 and S9.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/annotations.py check --only
  markers,grammar,resolve,feature,span`, the leg's argv, runs over the tree after the pass, it prints
  one `annotations: <arm>:` summary line for each of those five, no `annotations: budget:` line, and
  exits 0; `check` with no `--only` prints a sixth summary line, `budget`'s. Given `--only
  markers,nope`, it prints the usage line and exits 2.
  Red when: an arm of the set is missing from the run, `budget` runs under the set, or a member
  outside `ARMS` is admitted.
- **AC2** — When `python tools/memory-tree/annotations.py --fixture --plant leg-all-arms` runs, its
  `all` variant plants one finding per arm and runs `check`, exiting 1 and naming six findings, one per
  arm; each of its six `less-<arm>` variants leaves one plant out and names five. Its `leg-set` variant
  plants the same six and runs `check:markers,grammar,resolve,feature,span`, exiting 1 and naming the
  five findings of the set and none of `budget`'s.
  Red when: an arm's finding is lost from the full run, or the set runs an arm it does not name.
- **AC3** — When `python tools/memory-tree/annotations.py --fixture --plant lookup-values` runs `lookup
  --tag feature.alpha` under a planted `annotations.lookup` of `query-and-map`, `query` and
  `map-index`, the first prints the scan's rows and the index's, marking a row added since the last
  render `query`, the second prints the scan's alone, and the third the index's alone. With the index
  file removed, `map-index` prints `map: not installed — the marker query answers` and the scan's rows.
  Red when: a value returns another's rows, or an absent map returns nothing.
- **AC4** — When `node annotations-read.js` reads a PostToolUse payload in a fixture
  repository whose planted policy sets `pushed-at-read`, a Bash `sed -n 1,40p` call on a planted code
  file, a PowerShell `Get-Content` call naming the same file by its drive-letter path, and a Read of it
  each emit the file's note row as `additionalContext` the first time and nothing the second.
  Red when: a shell read pushes nothing, or a path is pushed twice in one session.
  fixture: the hook's suite builds the repository under `%TEMP%`.
- **AC5** — When the same payloads run under a planted `voluntary`, under a launcher that sleeps past
  `ANNOTATIONS_READ_BOUND_MS`, and with the policy kit absent, the hook prints nothing and exits 0 each
  time.
  Red when: the hook pushes under another value, or delays or blocks the call past its bound.
- **AC6** — When `python follow_through.py --fixture --plant same-build` runs over a
  planted transcript that reads `memory/builds/dX/` and then a code region citing `TOOL-dX-3` and then
  that spec, the follow prints as `same-build` and is not counted. Under `--plant cross-build`, the
  same read sequence with no earlier `dX` read counts one cross-build follow. Under `--plant
  beyond-window` the record read 11 calls later counts none.
  Red when: a same-build read counts as a follow, or a read past the follow window counts.
- **AC7** — When `python follow_through.py --fixture --plant verdicts` runs `--baseline`
  and `--after` over planted windows, it prints `keep voluntary` for after 9% against baseline 6% and
  control 5%, `choose pushed-at-read` for after 7% against baseline 6%, and `insufficient` for 199
  qualifying reads.
  Red when: a rise under the margin keeps voluntary, or a short sample yields a choice.
  figure: PINNED in this spec, 2026-10-26: the 2-point margins, 200 reads, 10 sessions, 10 calls and the
  two 30-day windows.
- **AC8** — When `python tools/policy/policy.py get annotations.lookup` runs in a repository whose
  policy file sets no value, it prints `query-and-map`, and after `policy.py lists --write` the summary
  list does not name the key.
  Red when: the row is unsummarised, or its default differs from `query-and-map`.
- **AC9** — When `grep -n "annotations.lookup\|pushed-at-read" help/annotations.md` runs, it finds the
  lookup's three values and the hook's firing rule, and `python tools/govkit/docs_leg.py --fingerprints`
  names `help/annotations.md` as the one page anchoring the `lookup` verb's member and the hook's.
  Red when: the page does not describe the lookup or the hook, or a member is anchored on two pages.
- **AC10** — When a probe reads `tools/gate-legs.json` at the pass tip, the row named `annotations`
  carries `enforces` holding `practice.one-fact`, and the rows `annotations selftest` and
  `annotations-read self-test` each hold `practice.gate`. `python tools/run-gates/leg_factory.py --list`
  names the first two declared in `tools/memory-tree/kit.toml` and the third in
  `tools/govkit/registry.toml`.
  Red when: a leg is hand-written into the manifest or carries no `enforces`, which the factory's
  `enforces` arm reds with no pending row to excuse it.

## 7. Gates

`run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `scratch-guard self-test` · `spawn-guard self-test` · `format-guard self-test` · `annotations-read self-test` · `verifier fan-out self-test` · `review-join self-test` · `hook destinations self-test` · `check-wiring self-test` · `unattended-build self-test` · `runlog selftest` · `policy fixtures` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `codebase-map gate coverage` · `python resolver (behaviour + inline parity + idiom ban)` · `docs` · `help page commands` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The new copies of the `resolve_python`, `refuse_wrong_shell` and `resolve_bash_js` blocks join their
`tools/lib/resolve-python.test.sh` populations by that suite's own scan, so no arm of it moves.

New arm: tools/hooks/annotations-read.test.sh · covers AC4 AC5 · the hook over a fixture repository, staged by a shell read that pushes nothing and a second read that pushes again · none
New arm: tools/memory-tree/annotations.py · covers AC2 AC3 · the `leg-all-arms` plant with its `leg-set` variant and the `lookup-values` plant, staged by an arm left out of `check`, the `budget` arm run under the leg's set, and a value returning another's rows · none
New arm: tools/runlog/selftest.py · covers AC6 AC7 · `follow_through.py`'s plants, staged by counting a same-build follow · none

## 8. Open questions

- **F1 — Which hook carries the push?** Options: (a) a new hook in the hooks kit,
  `annotations-read.js`, requiring scratch-guard's parsers; (b) `recall-opened.js` widened, as the
  brief's I11 proposed; (c) a Python hook. (b) puts a core value's mechanism in the optional
  memory-recall kit, which TOOL-dLinkedLibrary-3 narrows, and joins a telemetry observer to a push; (c)
  pays an interpreter start on every matched call under every value. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, the most feature-rich survivor, firing under every install that carries the
  hooks kit; the brief's I11 spelling departs here, and the return names it. widens: none · relaxes:
  none
- **F2 — What threshold, sample and window decide the test?** Options: (a) a relative rise, the after
  window's cross-build rate at least the baseline's plus 2 points and the control's plus 2, over at least
  200 reads in 10 sessions per window, 30 days each, a 10-call follow window (each PINNED in this spec);
  (b) the research's absolute 11% (PINNED there); (c) a rise of any size. (b) compares a cross-build
  rate with a figure that counted same-build sessions, so it would choose the hook on a measure the
  clause says cannot decide; (c) chooses on noise. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3,
  the only option comparing like with like, keeping B4's "rise over the baseline" rule with a margin
  and a floor fixed before any run. widens: none · relaxes: none
- **F3 — Who runs the after window?** It closes 37 days after landing (PINNED, S7's two windows), past
  this build run. Options: (a) the pass files an ask in this build's `BACKLOG.md`, accept the verdict
  line recorded and the owner ruling on it; (b) a scheduled run. (b) needs a schedule surface no clause
  of this row names. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. widens: none · relaxes: none
- **FACT-QUESTION · F4 — Does a PostToolUse hook's `additionalContext` reach the model?** Probe:
  `grep -a -o 'u({hookEventName:A("[A-Za-z]*")[^}]*})'` over the `claude` on PATH (`claude --version`
  2.1.292, PINNED 2026-10-26). Observation: the `PostToolUse` schema carries `additionalContext`.
  Liveness: the same probe reads `CwdChanged` and `PermissionDenied` without it. At the head,
  `tools/unattended/mail-notice.js#main` emits that channel. RESOLVED (agent, 2026-10-26, delegated):
  PostToolUse `hookSpecificOutput.additionalContext`, the channel S3 emits. widens: none · relaxes: none
- **F5 — How does the hook read its value and find a bash, when it may not load a sibling kit itself?**
  TOOL-dGroundRules-1 section 4 forbids a kit importing a sibling kit. At the head
  KICK-dKeptSession-8 S5 landed as `tools/hooks/scratch-guard.js#readPolicyValue`, an in-process read
  the hooks kit exports, which locates the policy kit's reader through `resolveKitDir` at call time
  and answers `{ absent }` where it does not resolve. Rev-4's premise, that S5 spawns the `get` CLI,
  no longer holds, and `tools/hooks/agent-cap.js`, whose `POLICY_HELPER` rev-4 re-pointed, is gone.
  Options: (a) call scratch-guard's exported `readPolicyValue` in process, and carry the
  `resolve_bash_js` block inline for the launcher's bash; (b) spawn `node policy-mirror.js get` per
  call, as rev-4 did, with the same block; (c) ask the policy kit for a verb printing the bash. (b)
  adds a node start per matched call and a second reader of one key beside the one the hooks kit
  exports; (c) is an ask outside this build's parents.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 2, the reader the hooks kit already exports, the
  hook requiring only `scratch-guard.js` beside it as `format-guard.js` does, and the bash rule the
  block every gov JavaScript launcher of bash carries.
  options: (a) in-process readPolicyValue > (b) a spawned get CLI > (c) a new policy-mirror verb · pick: (a) in-process readPolicyValue · admitted-by: principle.p18
  widens: none · relaxes: none
- **F6 — How does the `annotations` leg land while the `budget` arm is red at the run branch's head?**
  The rev-5 pass, Workflow run `wf_e064750d-483`, ran `annotations.py check` at `4a4a53563` before
  declaring the leg: `budget` red on 42 findings, every other arm printing none (DERIVED there, by the
  divergence brief 2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief). The arm's touched set is
  `git diff -U0` against `tools/memory-tree/annotations.py#resolve_arm_base`, the merge-base with
  `origin/main`, which is the run's BASE, so it is the whole run's cumulative diff
  (`tools/memory-tree/annotations.py#derive_touched_blocks`). A lander's version mint edits a header
  comment line, as the `gov:kit` line of `tools/branch-reconcile/adopt-branch-reconcile.sh` shows, and
  `untouched-long-blocks` excuses an untouched block only
  (`tools/memory-tree/annotations.py#check_block_budget`). Options:
  (a) the leg declared over the five arms green today, `--only` widened to an arm set, `budget` held
  dark out of that set until a repair unit redefines touched and turns it on;
  (b) this unit redefines touched inside `annotations.py`: a block counts only where a hunk's changed
  lines fall inside it and change comment text;
  (c) the 42 blocks shrunk to the limit (DERIVED, the same brief), across the files they sit in;
  (d) the arm's base moved from the merge-base with `origin/main` to the unit's own pass base;
  (e) a base pinned in `.memory-tree.conf` as `ANNOTATIONS_BASE`, which `resolve_arm_base` reads first;
  (f) the five-arm leg of (a) with no repair unit filed.
  Weighed by M3's vetoes and the charter's gate and class practices: (b) adds a rule to an arm, which
  section 3 rules out (veto 1), and its predicate is unmeasured over the real tree, which the class
  practice asks first. A mint changes comment text inside the header block, so it still counts, and a
  whole-file comment region stays one block, `.lexicon.conf`'s 455 lines among them (DERIVED, the same
  brief). (c) writes product files outside this unit's write set (veto 3), and fixes instances the
  next landing's mint re-reds. (d) changes the arm (veto 1) and leaves the bar's own run, the lander
  and remote CI, with no unit base to read. (e) writes `.memory-tree.conf`, outside the write set (veto
  3), types a base beside the history it describes, and every later landing widens its touched set
  again. (a) and (f) survive; (f) leaves the class with no unit owning it, one more follow-up open.
  The leg states what it does not check (S1), and the arm's plants still run red and green under
  `annotations selftest`, so the gate practice holds.
  Recommendation, filed by the main loop through `unattended.sh --rescope dLinkedLibrary --act add`
  as `TOOL-dLinkedLibrary-107`: a repair unit that redefines a touched comment block so a version mint and a
  code edit beside a header do not count, settles the whole-file comment region, runs that predicate
  over the real tree before it lands, extends `--fixture --plant budget-touched` with a header-only
  touch observed red and then green, and re-declares the `annotations` leg's argv as `check` with no
  `--only`. This unit's hand-off to it is section 3's Edges block.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich survivor: the leg lands
  green over five arms, and the sixth turns on in the unit that owns its class.
  options: (a) a five-arm leg and a repair unit > (f) a five-arm leg and no repair unit · pick: (a) a five-arm leg and a repair unit · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 7, systems `[design-annotations]`,
  `[forks]` and `[answers]` (AN-1, AN-2, M15), layer-memory `[annotations]` tests owed, the
  research-memory-annotations measure and B4 rule, v2:1195 and :1355, and scout B's row for this unit.
- rev-2 · 2026-10-26 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · section 2 preconditions, S1, S3, S4, S5 · section 3 Edges · section 4 Evidence, Inventory, Files
  touched · section 5 perf · section 6 AC10 · section 7 arm line · section 8 F5 · section 10 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 20 and 21: the three legs are
  declared through `leg_factory.py new`, two in `tools/memory-tree/kit.toml` and one in
  `tools/hooks/kit.toml`, each with `enforces`, and the hook spawns `policy-mirror.js get` and finds
  bash by an inline copy, never loading the policy kit.
- rev-4 · 2026-12-03 · section 2 preconditions · section 3 Edges · section 7 · the leg line names `spawn-guard self-test`, the leg that carries the spawn guard's check since TOOL-dBoundRoles-25 retired the agent-cap leg, and gains `unattended-build self-test`, both guarded by `tools/hooks/scratch-guard.js`; the policy read is cited as `tools/memory-tree/tree_lib.py#read_policy_value`, which TOOL-dTotalRecall-8 S10 did not build, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 12.
- rev-5 · 2026-12-07 · section 1 · section 2 preconditions, S1, S2, S3, S4, S5, S8, S9 · section 3
  Edges · section 4 Evidence, Inventory, Rollout, Files touched, Alternatives rejected · section 5 ·
  AC1, AC2, AC5, AC8, AC9, AC10 · section 7 · section 8 F2 to F5 · section 10 · re-aligned to the run
  branch's head `305dfeee9` by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-7-alignment-brief, its
  units 4, 11, 12, 17 and 44 CLOSED.
  R1, the arms as landed: a precondition table cites each arm, the scan, the index, the verbs and the
  plants by full path and symbol; `ARMS` runs `span` before `budget` and `check` exits the highest arm
  exit, 2 on a refusal; the lookup's signature is `lookup_annotations(root, value, tags=(), paths=())`,
  its value read by `read_arm_policy`; the plants run through `run_plant`, which gains `check` and
  `lookup`.
  R2, unit 11's populations: S1's leg name is both `[[ledger]]` rows' `leg`; both homes are seeded, the
  full `check` at the head is not observed here, and S1 returns a divergence where an arm finds before
  it declares; S9 extends the page as it stands, anchoring `annotations.py#lookup`,
  `hook:annotations-read` and `follow_through.py` with rows in `tools/govkit/usage.toml`, and leaves
  `#check` to `help/tags.md` and the key to `help/reference/policy.md`, which S8 renders.
  R3, the factory and the manifest: each declaration is the factory's `new` call with every flag it
  grades, `purpose` at most 60 characters (`tools/run-gates/leg_factory.py#PURPOSE_MAX_CHARS`);
  `memory/guides/SESSION-KICKOFF.md` joins Files touched for its `last-audit:` re-stamp alone; no other
  path is on its `watch:` line.
  R4, the hooks kit as landed: `tools/hooks/agent-cap.js` is gone and `resolvePolicyHelper` and
  `readPolicyValue` are exported, so the hook reads in process and F5 is re-resolved; it parses with the
  exported `scanCommandHeads`, so `readTokenAt` is not exported and `buildNativePath` alone is.
  R5, positional cites: every bare line cite is re-spelled as a path with a symbol or a section, the text
  row reads `<path> · line <line>`, and each section sign before a digit is spelled by name.
  R6, generated outputs: `symbols.json` and `annotations.json` stay out of Files touched, the pass running
  `gen_map.py --write` (section 4 Rollout).
  R7, the kit versions: the spec carried no Files touched note moving one; section 3 now says the
  lander mints them.
  R8, the bash rule: the hand-copied `resolveBash` is the `resolve_bash_js` block; the launcher carries
  `refuse_wrong_shell`; `tools/lib/resolve-python.test.sh` leaves Files touched and its New arm line
  goes, its populations derived by scan.
  R9, the hook suite's leg: an `[[exempt_leg]]` of `tools/govkit/registry.toml`, as `format-guard
  self-test` is, since `tools/hooks/kit.toml` withholds the suite.
  R10, the self-test tag: `practice.gate` for both self-test legs, TOOL-dWitnessedBar-51 S12 having left
  that unit's scope, by step 2 of TOOL-dWitnessedBar-11's enforces rule.
  R11, the evidence: `tools/unattended/mail-notice.js#main` already emits PostToolUse
  `additionalContext`; the research figures cite their record's sections.
  The section 7 leg line is re-derived from the paths left: it gains `python resolver (behaviour +
  inline parity + idiom ban)`, `docs` and `help page commands`, and drops `pre-push run-log line` and
  `run-gates run-log line`, which no path left trips. Hand-off change for TOOL-dLinkedLibrary-52: its
  S32 names `tools/hooks/kit.toml` and `practice.verify` for `annotations selftest` and
  `annotations-read self-test`; at rev-5 the second is declared in `tools/govkit/registry.toml` and both
  carry `practice.gate`, and the hook needs no `readTokenAt` export.
- rev-6 · 2026-12-07 · section 2 S1, S2, S9 · section 3 non-goals, Edges · section 4 Inventory,
  Rollout · section 5 risks · AC1, AC2 · section 7 New arm · section 8 F6 · settled by the divergence
  brief 2026-12-07-prompt-TOOL-dLinkedLibrary-7-divergence-brief, after the rev-5 pass
  `wf_e064750d-483` stopped before any write on the `budget` arm.
  R1, the fork: F6 resolved (a), the leg declared over every arm but `budget` through `--only` widened
  to an arm set, `budget` held dark.
  R2, the follow-on: the repair unit is F6's recommendation, filed by the main loop through `--rescope
  --act add`, and a `hands-off` external bullet in Edges; the pick changes no arm here, so no
  header-only plant lands here, and the `leg-set` variant of `leg-all-arms` joins the section 7 arm line.
  R3, the precondition: S1 runs the leg's own argv at the head before it declares, a `budget` finding no
  divergence, and the ceiling is still measured at the first clean run.
  R4, the rest holds: Files touched names the same paths, so the section 7 leg line is re-derived
  unchanged.
- rev-7 · 2026-12-07 · section 3 Edges · section 8 F6 · the external hand-off to the repair unit
  becomes `**hands-off** `TOOL-dLinkedLibrary-107``, the id it was filed under, mirroring that unit's
  consumes-from edge, and F6's recommendation names the id; the status line is left to the pass, by
  the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-107-edge-brief, item E1.
- rev-8 · 2026-12-07 · section 7 · the leg line gains `annotations-read self-test`, whose guard names
  `tools/memory-tree/annotations.py` from Files touched (the spec-token checker's guards join), and the
  status line carries the rev the log reached, by the fix brief 2026-12-07-prompt-TOOL-dLinkedLibrary-7-fix-brief,
  its main-loop item; the unit's code is unchanged.

## 10. Reuse audit

The seams extended are TOOL-dWitnessedBar-11's leg factory, `tools/run-gates/leg_factory.py#run_new`,
which declares the three legs; scratch-guard's exported readers, `tools/hooks/scratch-guard.js#scanCommandHeads`
and `tools/hooks/scratch-guard.js#readPolicyValue` among them, required as `tools/hooks/format-guard.js`
requires them; the `resolve_bash_js` block, canonical `tools/lib/resolve_bash.js#scanBash`, carried as
`tools/policy/policy-mirror.js` carries it; `tools/memory-tree/annotations.py#read_arm_policy`, the
arms' policy read; the `--only` flag of `tools/memory-tree/annotations.py#main`, widened to the leg's
arm set (section 8 F6) rather than a second flag; the plant runner `tools/memory-tree/annotations.py#run_plant`; the launcher pattern
of `tools/memory-tree/merge-rows.sh`; the fragment wiring of `settings-merge.py --fragment`; and the
runlog kit's transcript readers, `tools/runlog/extract.py#resolve_session_tree`,
`tools/runlog/extract.py#read_records` and `tools/runlog/extract.py#extract_segments`.
`python tools/codebase-map/reuse_lookup.py "gate leg over annotation checks and a read hook on shell
reads"`, re-run at the head, ranked name stems (`read_text`, `read`, `check`, `legs`,
`read_policy_value`); none is a read hook or a shell-path parser, and the parser that exists,
scratch-guard's `scanCommandHeads`, is the seam taken. Scout B's row proposed copying scratch-guard's
functions inline as `tools/unattended/gate-guard.js#readTokenAt` was copied; that copy has diverged,
which is why S3 requires the original. Scout B's positional cites of scratch-guard in the systems
record are stale; this spec cites each function by name. The recall query returned scout B's row, the
AN-1 answer and the brief's row.

Recall terms used: `python tools/memory-recall/query.py "how does the annotations leg find notes and when does the read hook fire on shell reads" --terms "annotations leg annotations.lookup query-and-map marker query map index read hook shell reads pushed-at-read follow-through threshold"`
