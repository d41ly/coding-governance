# TOOL-dLinkedLibrary-16 — the code replay: a unit's files read and its lookups counted with the `code` slot and without, scored by the scorer factory against the seed alone

**Status:** CLOSED · rev-9 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 19 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0253@22d88118 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-16-deviation-161.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-16-deviation-161.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-20 |
| [2026-10-28-build-TOOL-dLinkedLibrary-16-deviation-162.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-16-deviation-162.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-16-deviation-163.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-16-deviation-163.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-16-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-16-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-20 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-16-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-16-1-spec-reviewer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-22 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-5-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-5-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-6-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-6-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-2-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-2-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The night pass made the per-item `code` slot core on one probe: on the unit dispatch 102 replayed,
the seed's one-hop neighbourhood and kit siblings held 16 of the 20 files its spec writer read where
the seed alone held 5 (PINNED,
`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008`,
section 4 "Candidates", the B column's "Result" row).
That was one unit, read from its old transcripts. This unit builds the replay of builds with the
`code` slot handed and without it: it counts each run's files read and lookups, and scores them
through dFairHearing's scorer factory on the losing test the code research committed before its
probe. The slot loses if its recall of the files the unit then read is no better than its seed's
alone (night pass point 3). The runs themselves are a follow-up's (section 3, section 8 F7).

## 2. Scope (IN)

The scorer is TOOL-dFairHearing-12's factory `tools/workflows/replay_scorer.py` (S1:
`tools/workflows/replay_scorer.py#INSTANCES`, `tools/workflows/replay_scorer.py#derive_paired_cases`,
`tools/workflows/replay_scorer.py#read_raw_output`), its manifest check
`tools/workflows/replay_scorer.py#check_experiment` (TOOL-dFairHearing-23 S4). Its run procedure,
TOOL-dFairHearing-30 S1 to S3, is the follow-up's (section 3).
The transcript counts are TOOL-dTotalRecall-17 S1's, landed as
`tools/workflows/replay_scorer.py#measure_existence_searches`: it reads one transcript through
`tools/workflows/replay_scorer.py#read_transcript_calls`, runlog's `tools/runlog/extract.py#read_records`
over a one-file `tools/runlog/extract.py#SessionTree`, and sums
`tools/workflows/replay_scorer.py#measure_call_searches`, with `tools/runlog/extract.py#extract_segments`
reading each shell segment and the runlog kit found by
`tools/workflows/replay_scorer.py#resolve_runlog_extract`. They are read in process under the
workflows kit's `requires_if` row for `runlog`, which TOOL-dTotalRecall-17 landed on
`tools/workflows/kit.toml` (section 8 F3).

The record is TOOL-dTotalRecall-8's, landed as `tools/playbook/code_record.py` in the kit whose
registry id is `playbook-render` (`tools/playbook/kit.toml`). The instance reads it at a past tree in
process, as section 8 F4 (b) picks: `tools/playbook/code_record.py#derive_code_record` (`root`,
`<rev>`) returns a `tools/playbook/code_record.py#CodeRecord`, whose `code_file` rows,
`(path, blob, lang, kit, test, skipped)` per tracked path, give P (section 4 "The counts"). The slot
is the rows the same module's `neighbourhood` verb prints, as section 8 F5 (b) picks:
`tools/playbook/code_record.py#print_neighbourhood` derives the record at the HEAD of the repository
it runs in and prints the seed paths' definitions as `def` rows, then the `caller`, `callee` and
`test` rows one `calls` edge away, then one `<path> · sibling` row per tracked path in a seed
definition's kit, never a body line (TOOL-dTotalRecall-8 S14). It exits 2 on a degraded record,
through `tools/playbook/code_record.py#print_degraded`, and on a seed path HEAD does not track. Both
reads sit under one `requires_if` row on `tools/workflows/kit.toml` naming `playbook-render`
(section 8 F3 and F4). TOOL-dLinkedLibrary-14 rev-5 homes `tools/playbook/gov_code.py`, with
`derive_callers`, `derive_callees` and `derive_tests`, in the same kit; under F5 (b) this unit reads
none of them. TOOL-dFairHearing-12, -23 and -30, TOOL-dTotalRecall-8 and TOOL-dTotalRecall-17 are
CLOSED at the run branch's head `b1301b392`, and every symbol this section names is tracked there.

- **S1** — The `code-replay` instance (shared interface I19), a fourth row of the factory's
  `INSTANCES` beside `review-replay`, `scouted-seam` and TOOL-dTotalRecall-17's `map-replay`:
  scored as `replay_scorer.py --experiment <src>` over a manifest whose `instance` is `code-replay`,
  the form `map-replay` takes, since the CLI holds no `--manifest` flag
  (`tools/workflows/replay_scorer.py#main`). It pairs cases and arms only through
  `derive_paired_cases`. The factory's conformance arm
  `tools/workflows/replay_scorer.py#scan_pairing_sites` skips the file it lives in, so it never reads
  this instance, and AC4's unpaired plant observes the pairing instead. Observed by AC4.
- **S2** — The corpus, derived before any run: `replay_scorer.py --instance code-replay --corpus`
  prints TOOL-dRedressedBar-24, the unit the research replayed (its build commit `73b80ed31`), and
  the two most recent CLOSED Tier-2 units at the pass base whose build commit changes at least five
  files of the population P (section 4 "The counts") in at least two kits, each with its build
  commit, its spec and its brief at that commit's parent. The pass commits the manifest holding them
  before the first run. Observed by AC5.
- **S3** — The seed and the slot. A unit's seed is the build's declared write set: the backticked
  paths under its spec's `### Files touched (estimate)`, read by
  `tools/check-spec-tokens.py#extract_files_touched` loaded by path from the repository scored, whose
  token read is the memory-tree kit's `tools/memory-tree/design_lib.py#read_spec_writes`, kept where
  they are in P; a seed holding no path of P is a refusal naming the unit. `render_code_slot(clone,
  seed)` runs the `playbook-render` kit's `code_record.py neighbourhood <seed paths>` with the clone
  as its working directory, the script found by `tools/workflows/replay_scorer.py#resolve_kit_dir`,
  before the clone's clean check: it writes only the node index under the clone's git directory
  (`tools/playbook/tag_index.py#derive_index_path`), so the status that check reads does not move.
  Its rows are the research's candidate B: the seed's definitions with their ranges, the files one
  `calls` edge away in either direction, their tests, and the seed's kit siblings, as paths and
  ranges, never bodies. Any exit but 0 is a refusal naming the unit and the exit. The render stops
  adding rows at 16 KiB (NP-8's answer, PINNED), and the manifest records the last file it named.
  Observed by AC2.
- **S5** — The counts, per run, from the builder's transcript: `read_files`, the files of P the run
  read (section 4 "The counts"), and `lookups`, `measure_existence_searches`'s figure. Observed by
  AC1.
- **S6** — The verdict, `derive_code_verdict(manifest)`: R is, per unit, the union of the `without`
  arm's `read_files`; the slot's recall is the files of R the rendered slot names, and the seed's the
  files of R the seed names, each summed over the corpus and divided by R's summed size. The slot
  loses when its recall is no better than the seed's. The `with` and `without` arms' median `lookups`
  and `read_files` are reported beside it and decide nothing. Observed by AC3.
- **S8** — The fixture, `replay_scorer.py --instance code-replay --fixture --plant <case>`: a scratch
  repository with a derived record, a spec carrying a Files touched estimate, and canned builder
  transcripts under a private projects root. The plants are section 6's. Observed by AC1 to AC5.

## 3. Non-goals (OUT)

- The per-item `code` slot as a product, its budget key and its roles: TOOL-dFurnishedOrders-17's at
  HEAD (TOOL-dTotalRecall-8 section 3), where F1 read it as dBoundRoles' (section 8 F5); S3 hands
  the rows that slot renders as this experiment's arm, never to a work order.
- A spec-writer replay: a past spec writer's seed, its scope paths, has no declared source at the
  corpus units' bases, while a builder's write set is its spec's estimate (section 8 F2).
- Editing the factory's other instances, its pairing or the run procedure: TOOL-dFairHearing-12, -23
  and -30's, called here.
- The map's replay: TOOL-dTotalRecall-17's `map-replay`, whose transcript readers this unit shares.
- S4, the runs, and S7, their verdict record, as rev-8 wrote them: they leave this build (section 8
  F7). A `Workflow` script reads no file, so `tools/workflows/unattended-unit.js` takes each run's
  `facts` only as the call's inline `args`, and each of the twelve args files runs 51048 to 93221
  characters (DERIVED, `C:/Temp/k<u><a><n>b/args.json`, each written by the main loop with `json.dump`).
  That output stays in the main loop's context. The follow-up is the ask the main loop files at this
  unit's close: run the replay once `unattended-unit.js` can take `facts` by a path the main loop
  names, or from a session given that budget. Its verdict record is the one F1's and F5's asks name. `derive_code_verdict` (S6) stays as built, observed by S8's
  plants.
- The prepared clones: the twelve clones `k<u><a><n>` S4 prepared stay on disk at rev-8's shape for the
  follow-up, each beside its args directory `k<u><a><n>b` (DERIVED, `ls -d C:/Temp/k[123][ow]*`).
  `k1o1` ran as workflow run `wf_4d6a2bda-6b1` and was stopped before its builder wrote anything; it
  is spent and never reused (TOOL-dFairHearing-30 S3). That arm's two runs are `k1o2` and a new
  `k1o3`, and every other clone is unused.
- The workflows kit's version line and every `gov:kit` marker: the lander moves them at landing.
- The codebase map's outputs under `memory/map/generated/`: declared in no Files touched; the pass
  runs their generator and stages what it rewrites.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-14` — `tools/playbook/gov_code.py`, its `derive_callers`, `derive_callees` and `derive_tests`, which that spec's rev-5 hands this unit from the `playbook-render` kit; under section 8 F5 (b) S3 reads none of them, and this bullet stands until that spec's next revision retires its hands-off
- **consumes-from** external — TOOL-dFairHearing-12 S1 and S6 and TOOL-dFairHearing-23 S4 (the factory and its manifest check), TOOL-dTotalRecall-17 S1 (`measure_existence_searches` and `read_transcript_calls`), and TOOL-dTotalRecall-8 S14 and its record (`tools/playbook/code_record.py#derive_code_record` and `tools/playbook/code_record.py#print_neighbourhood`, read under the `playbook-render` row, section 8 F3 to F5); each CLOSED at the run branch's head
- **hands-off** external — TOOL-dFurnishedOrders-17, the DEFERRED spec that carries the per-item `code` slot at HEAD: the verdict record, the follow-up's (section 3), is its input, and section 8 F5 (b) re-targets F1's ask at dFurnishedOrders' `BACKLOG.md`
- **hands-off** `TOOL-dLinkedLibrary-52` — `measure_read_files`, which unit 52 re-points at the one shell-read definition (id 42)

## 4. Design

### Evidence

- The losing test, committed before its probe: candidate B loses when "not better than its own seed
  on recall of the feature files the agent then read (procedure tools excluded)"
  (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008`,
  section 4 "Candidates", the B column's "Losing test" row).
- The research's unit: TOOL-dRedressedBar-24, its spec read from `5b30e4b47` and its build from
  `73b80ed31`, which changed 22 files (PINNED, `git show --stat 73b80ed31`, verified at the run
  branch's head); its spec's Files touched names 16 paths, the same at `5b30e4b47` (PINNED,
  `memory/builds/dRedressedBar/spec/2026-10-15-spec-TOOL-dRedressedBar-24.md`).
- No dBoundRoles spec names a `code` slot: `git grep -l "code slot\|memory.code-budget\|code-roles"
  -- memory/builds/dBoundRoles/spec/` prints nothing at base, as scout C found, and at the run
  branch's head.
- `tools/workflows/kit.toml` requires `agent-cap` and `policy`. At base no `requires_if` row named
  memory-tree or runlog; at the run branch's head it holds two, the `memory-tree` one
  TOOL-dTotalRecall-5's for another read and the `runlog` one TOOL-dTotalRecall-17's for
  `map-replay`, and none names `playbook-render`. `tools/govkit/govkit.py#selfcheck`, its check 7,
  grades a `requires_if` row's `kit` as a registry entry id and selects nothing by it.
- `tools/check-spec-tokens.py` ships in no kit, and its `extract_files_touched` reads through the
  memory-tree kit's `design_lib.py`, loaded by `tools/check-spec-tokens.py#load_design_lib`.
- Runlog's CLI (`tools/runlog/runlog.py#main`) prints no transcript's tool calls.
- TOOL-dLinkedLibrary-14 rev-5 mints `tools/playbook/gov_code.py` with `derive_callers`,
  `derive_callees` and `derive_tests`, and gives it `callers` and `tests` verbs and no `callees`.
  `tools/playbook/code_record.py#print_neighbourhood` already prints the caller, callee and test rows
  of a path seed, which is the seed this unit holds.
- `tools/workflows/replay_scorer.py#scan_pairing_sites` passes over every tracked path whose file
  name is its own module's, so a pairing site inside `tools/workflows/replay_scorer.py` is never
  named.

### The counts

- **P, the population.** The paths of the record's `code_file` rows at the build commit's parent,
  read by `derive_code_record`, outside `memory/`, not ending `.md`, and not a skipped row: the
  "feature files", with records, guides, specs and prompts, the procedure's own reading, left out.
- **read_files.** The paths of P a run opened: the `file_path` of each `Read` call, and each
  operand of a shell segment whose program is `cat`, `head`, `tail`, `sed`, `awk`, `less` or `wc`
  that names a path of P, read by `tools/runlog/extract.py#extract_segments`. Each path counts once
  per run.
- **lookups.** `measure_existence_searches`: `Grep` and `Glob` calls and shell segments whose program
  is `grep`, `rg`, `find`, `ls`, `git grep` or `git ls-files` (TOOL-dTotalRecall-17 section 4 "The
  terms"; `tools/workflows/replay_scorer.py#SEARCH_PROGRAMS` and
  `tools/workflows/replay_scorer.py#GIT_SEARCHES`).

### The runs

This unit runs none of them: they are the follow-up's (section 3, section 8 F7). The table holds
rev-8's shape, the one the prepared clones carry.

| Corpus unit | Arms | Runs per arm | Clone names | Brief and `HEAD` |
|---|---|---|---|---|
| the research's unit, TOOL-dRedressedBar-24, and its two S2 derives | `without`, `with` | 2 | `k<u><a><n>`, `<u>` 1 to 3, `<a>` `o` or `w`, `<n>` the attempt from 1 | `without`: the unit's brief, `HEAD` the parent; `with`: the brief plus `### task:code` at the same path, `HEAD` the one commit adding it over the parent (F6 (a)) |

Twelve builder runs and six `facts` lists, one per unit and arm, since an arm's two attempts hand
the same brief and spec (DERIVED from the table: three units, two arms, two runs). A run whose clone is
not clean before its call, or whose builder dies, takes the next attempt in a new clone, as
TOOL-dFairHearing-30 S2 and S3 say; every attempt is in the record.

### Inventory

Minted: the instance key `code-replay`; `render_code_slot`, `measure_read_files`,
`derive_code_verdict` and `derive_code_corpus` in `replay_scorer.py`; the flags `--corpus`,
`--fixture` and `--plant` of the instance. Naming cells: each
function asked of the lexicon's `--suggest` under `--as py.function` at the pass.

### Migration

None.

### Rollout

This unit's pass runs none of them; the follow-up runs them once (section 3).

### Files touched (estimate)

- `tools/workflows/replay_scorer.py`: the `code-replay` instance
- `tools/workflows/README.md`: the factory paragraph, in its section on `review_replay.py`, names the fourth instance
- `tools/workflows/kit.toml`: a new `requires_if` row for `playbook-render`, its `why` naming the instance's record and neighbourhood reads (section 8 F3 and F4); the `memory-tree` and `runlog` rows, present at HEAD for other reads, each `why` gaining the instance's seed read and transcript read

### Alternatives rejected

- **Score the research's old transcripts only.** They are one unit, read on one node, and carry no
  `with` arm; the clause asks for the slot handed and not.
- **Wait for dBoundRoles' slot.** No spec carries it, so the clause's test would wait on a build
  this one cannot schedule (section 8 F1).
- **A scorer beside the factory.** TOOL-dFairHearing-12's conformance arm reds a second pairing site.

## 5. Production-readiness checklist

- security — every run is in a throwaway clone under `%TEMP%`, never the working repository; the
  slot is rendered from tracked text and handed as a brief section, not as a tool grant.
- perf / scale — the scoring reads transcripts and the record once. The follow-up's twelve builder
  runs cost a build pass each and an inline `facts` list each, which is why they leave (F7).
- error / empty / loading states — an unpaired case, a missing transcript, an absent
  `check-spec-tokens.py`, a seed with no path of P, a `neighbourhood` exit other than 0 or an empty
  R is a refusal naming it, never a score.
- observability — `derive_code_verdict` reports both recalls and the arms' medians (S6).
- risks — a corpus of three units is small; the verdict is the clause's test as the research wrote
  it, and the follow-up's record states the corpus size beside the result.
- testing — the plants of S8.
- migration — none.
- user docs — none: `help/` covers neither the scorer factory nor the replays, as
  TOOL-dFairHearing-30 records.

## 6. Acceptance criteria

- **AC1** — When `python replay_scorer.py --instance code-replay --fixture --plant counts` reads a
  canned transcript with three `Read` calls (two of P, one a spec), one `sed -n` segment over a file
  of P, and two `Grep` calls, it reports `read_files` 3 and `lookups` 2.
  Red when: a spec or record read is counted, or a shell read is missed.
- **AC2** — When the plant `slot` renders the slot for a seed of one file in a kit whose function is
  called from a second kit's file and tested by a third, the render holds the seed's `def` row with
  its range, then the `caller` row and the `test` row, then the seed's kit siblings, as
  `code_record.py neighbourhood` prints them, and no body text; with the cap set below the render,
  the manifest names the last file kept.
  Red when: a one-hop file is missed, a body line appears, or a cut is unrecorded.
- **AC3** — When the plant `verdict` scores a manifest whose `without` runs read a file only the
  slot's one hop names, the verdict is `win`; with that file removed from every run's reads, the two
  recalls are equal and the verdict is `lose`.
  Red when: equal recalls read as `win`, or the `with` arm's counts move the verdict.
- **AC4** — When the plant `unpaired` scores a manifest in which one arm answered a case the other did
  not, `derive_paired_cases` refuses naming the case; with a transcript path that does not exist, the
  instance refuses naming the path.
  Red when: a partial population is scored.
- **AC5** — When `replay_scorer.py --instance code-replay --corpus` runs at the pass base, it prints
  three units, TOOL-dRedressedBar-24 first with `73b80ed31`, each with its build commit, spec and
  brief path.
  Red when: the research's unit is missing or a unit with fewer than five files of P is chosen.
  figure: the two derived units are DERIVED at the pass base; `73b80ed31` is PINNED.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `review-replay selftest` · `kit epoch (shipped bytes move, the version moves)` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `spawn-guard self-test` · `hook destinations self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/workflows/replay_scorer.py · covers AC1 AC2 AC3 AC4 AC5 · the `code-replay` plants run inside the `review-replay selftest` leg's factory arms, its failing case staged by a verdict that compares the `with` arm's reads · that leg's declared factory total, raised by the plants

## 8. Open questions

- **F1 — The slot under test has no spec: no dBoundRoles spec carries the per-item `code` slot.**
  Options: (a) render the slot here from the code record by the research's candidate B rule, as this
  experiment's arm, and ask dBoundRoles to spec the product slot from the verdict; (b) wait for
  dBoundRoles' spec; (c) spec the product slot in this unit. (b) leaves the clause's test unrun;
  (c) builds another build's surface. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. The ask,
  for the main loop to file once: target dBoundRoles' `BACKLOG.md`, "THE PER-ITEM `code` SLOT HAS NO
  SPEC. v2 and TOOL-dTotalRecall-8 section 3 give the `code` slot to dBoundRoles and no dBoundRoles spec
  carries it; TOOL-dLinkedLibrary-16 replays candidate B's render against its seed", accept "a
  dBoundRoles spec carries the per-item `code` slot, its seed, budget and roles, taking its render
  rule from TOOL-dLinkedLibrary-16's verdict record, or holding the slot unrendered on a `lose`".
  widens: none · relaxes: none
- **F2 — Which role is replayed?** Options: (a) the builder, seeded by its spec's Files touched
  estimate; (b) the builder and the spec writer, the spec writer seeded by its scope paths; (c) the
  spec writer only. A spec writer's scope paths have no machine-readable source at a past unit's
  base, so (b) and (c) would type a seed by hand, which the clause's "seed" does not admit.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the role whose seed is declared; the
  research's spec-writer figure stays its own record. widens: none · relaxes: none
- **F3 — How does `replay_scorer.py`, a workflows-kit module, reach memory-tree's edge readers and
  runlog's transcript readers?** A kit imports no sibling kit (TOOL-dGroundRules-1 section 4;
  PLAY-dOrderedCharter-7 section 4 "The policy reads"), and neither kit is declared on the workflows entry
  (section 4 Evidence). Options: (a) subprocess verbs: `gov_code.py callers` and `tests` run in each clone, a
  `callees` verb asked of TOOL-dLinkedLibrary-14 (accept "`gov_code.py callees <target>` prints one
  `calls — <dst key> · <path>:<line>` line per `calls` edge out of the target's key"), and a runlog
  verb printing one transcript's tool calls and shell segments as JSON, asked of the runlog kit's
  owner, with TOOL-dTotalRecall-17 S1, whose `count_existence_searches` this unit shares, asked of
  dTotalRecall to read through it; (b) `requires_if` rows on `tools/workflows/kit.toml` for
  `memory-tree` and `runlog`, each `why` naming the `code-replay` instance's in-process reads, a
  declaration `govkit selfcheck` grades that selects no kit, as the `unattended` and `review-harness`
  rows of `tools/memory-tree/kit.toml`'s `requires_if` declare theirs; the rule admits it because the instance runs
  once, at this unit's pass on gov's tree (section 4 Rollout), and TOOL-dTotalRecall-17's `map-replay` in the
  same module makes the same runlog read; (c) as (b) for memory-tree, with `extract_segments` carried
  inline as the `invocation_segments` block TOOL-dTotalRecall-8 S5 canonicalises, the transcript
  readers still a runlog row. (a) derives the record once per verb call per seed definition and
  waits on three owners; (c) still needs a runlog row. Recommendation (b), one reader per fact and the
  edges declared where govkit reads them. RESOLVED (owner, 2026-11-05): (b) two declared
  `requires_if` rows, `memory-tree` and `runlog`; the main loop files no ask.
  At rev-7 the pick stands and one path moves: the edge readers now sit in the `playbook-render` kit,
  TOOL-dLinkedLibrary-14 rev-5 homing `tools/playbook/gov_code.py` there and F5 (b) reading
  `tools/playbook/code_record.py#print_neighbourhood`, so the edge read moves to F4's
  `playbook-render` row, and the `memory-tree` row carries the seed read of S3, the `design_lib.py`
  under `tools/check-spec-tokens.py#extract_files_touched`.
- **F4 — How does the instance read the record at a past tree?** Rev-4 wrote "the sorted TSV rows"
  of `code_record.py --dump --tree <rev>`, parsed by `replay_scorer.py`. The dump is the record text
  of TOOL-dTotalRecall-8 section 4 "The record", an ordinal grammar that lists code files only; P (section 4 "The
  counts") reads `code_file` rows, and S3 reads kits and edges, none of which the text carries
  (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 21). Options: (a) a
  parser of the record-text grammar in `replay_scorer.py`, P derived from `git ls-tree -r
  --name-only <rev>` less the text's `s` paths, a second reader of the grammar beside
  `tools/playbook/code_record.py#parse_code_record`; (b) `derive_code_record(root, <rev>)` called in
  process under a third `requires_if` row on `tools/workflows/kit.toml`, for the playbook kit, the
  shape the owner ruled in F3, giving `code_file`, `code_row` and `code_edge` as built and leaving P
  as section 4 writes it; (c) as (b), through `parse_code_record` over the subprocess dump, which still
  lacks `code_file`. Recommendation: (b), one reader per fact, and the home TOOL-dLinkedLibrary-14
  section 8 F3 recommends for `gov_code.py` then needs the same row and not the `memory-tree` one. RESOLVED (agent, 2026-12-04, delegated): (b). options: (b) > (c) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — F1's premise no longer holds: what becomes of its ask, and of S3's own render?** F1,
  resolved to (a), reads "no dBoundRoles spec carries" the slot and addresses its ask to dBoundRoles'
  `BACKLOG.md`. At HEAD TOOL-dTotalRecall-8 section 3 gives the `code` slot and `memory.code-budget` to
  TOOL-dFurnishedOrders-17, a DEFERRED spec that exists and renders the rows
  `tools/playbook/code_record.py#print_neighbourhood` prints (`code_record.py neighbourhood
  <path>…`: def, caller, callee, test and sibling rows, TOOL-dTotalRecall-8 S14), with ask
  TOOL-dTotalRecall-102 closed (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`,
  row 22). F1's pick, the replay run here, stands. Options: (a) S3 keeps its own render of candidate
  B, and the ask is re-targeted at dFurnishedOrders' `BACKLOG.md`, accept "TOOL-dFurnishedOrders-17
  takes its render rule from TOOL-dLinkedLibrary-16's verdict record, or holds the slot unrendered
  on a `lose`"; (b) the `with` arm hands the rows `code_record.py neighbourhood <seed paths>` prints
  in each clone, cut at S3's cap, so the replay scores the rows the product slot renders and S3
  needs no edge reader of TOOL-dLinkedLibrary-14, the ask re-targeted as in (a); (c) no ask is
  filed, the verdict record standing as an input that spec may read. Recommendation: (b): the landed
  rows are candidate B's seed, one hop and kit siblings, so the experiment tests the slot that will
  ship and builds no second render. RESOLVED (agent, 2026-12-04, delegated): (b). options: (b) > (a) > (c) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none; under (a) or (b) the main loop files
  the re-targeted ask once.
- **F6 — Where does the `with` arm's brief sit?** Rev-7 wrote it outside the clone, so the clean
  check holds, yet `tools/roles/handoff.py#read_repo_file` refuses a path outside the repository it
  runs in, and `tools/workflows/unattended-unit.js`, which reads no file, refuses a builder call
  without `facts` (TOOL-dBoundRoles-13 S6). Options: (a) the brief written at the unit's own brief
  path in the clone and committed there as one commit before the clean check, the record naming the
  parent and that commit as `HEAD`; the commit changes one path under `memory/`, outside P, so
  neither P nor `read_files` moves, and both arms hand the brief under one path; (b) the brief under
  the clone's git directory, which no status lists: `read_repo_file` admits it as a file under the
  root, but its key names a `.git/` path where the `without` arm's names the brief path, so the arms
  differ by more than the slot; (c) the runs drop `roles.builder`, so `facts` is optional, against
  the charter's roles practice and unlike the builds the slot serves. Recommendation (a): the arms
  differ by the `### task:code` section alone. RESOLVED (agent, 2026-12-07, delegated): (a), under
  the owner's 2026-12-06 mandate to re-align specs ahead of builds. options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

- **F7 — Where do S4's runs go, when each one's inline `facts` stays in the main loop's context?**
  `tools/workflows/unattended-unit.js` takes `facts` only as the call's inline `args`, since a
  `Workflow` script reads no file, and the spawn guard admits an `Agent` call only as a rendered role
  handoff (`tools/roles/spawn-guard.js`, its RULE 6), so no launcher agent can carry the call. The
  twelve args files hold 860k characters in all (DERIVED, the files' sizes), and
  AGENTS.md's `[cost]` practice reads a check nobody can afford to run as never run. Options: (a) S4,
  S7 and AC6 leave this build, and the main loop files a follow-up ask at the close: run the replay
  once `unattended-unit.js` can take `facts` by a path the main loop names, or from a session given
  that budget; (b) one attempt per arm, six runs, which still pastes 430k characters (DERIVED, half the
  860k above) and drops the attempt pairing S4 and TOOL-dFairHearing-30 S2 rely on; (c) the twelve
  runs as written. Recommendation (a): S1 to S3, S5, S6 and S8 are built, and the runs need a harness
  this build does not own. RESOLVED (agent, 2026-12-07, delegated): (a), under the owner's 2026-12-06
  mandate. options: (a) the replay handed to a follow-up > (b) one attempt per arm · pick: (a) the replay handed to a follow-up · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 16, night pass point 3,
  `memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@32a7a46bf3e9`
  section 4 "Candidates" and section 6's dTotalRecall row, TOOL-dFairHearing-12, -23 and -30,
  TOOL-dTotalRecall-17 S1 and section 4, and scout C's row for cl-0253.
- rev-2 · 2026-10-26 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · section 4 · "The runs" table's corpus-unit cell cites TOOL-dRedressedBar-24 after its
  opening words, so hygiene check 13 no longer reads the foreign id as defined here; nothing else moved.
- rev-4 · 2026-10-28 · section 2 preamble and S3 · section 3 Edges · section 4 Evidence and Files touched · section 8 F3 added, open for the owner
  · re-grounded on TOOL-dTotalRecall-8 and TOOL-dGroundRules-1 section 4, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, rows 47 and 49: the past-tree record is
  `code_record.py --dump --tree <rev>`, and how `replay_scorer.py` reaches memory-tree's and runlog's
  readers is F3's, subprocess verbs and their asks or declared `requires_if` rows.
- rev-5 · 2026-11-05 · section 2 preamble and S3 · section 3 Edges · section 4 Files touched · section 8 F3 · the owner resolved F3 to (b), by `2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks`: `replay_scorer.py` reads memory-tree's edge readers and runlog's transcript readers in process, under two `requires_if` rows on `tools/workflows/kit.toml`; no ask is filed.
- rev-6 · 2026-12-03 · section 2 preamble, S1, S5 · section 3 Non-goals, Edges · section 4 Evidence, The counts, Files touched · section 7 · section 8 F4 and F5 added, open · section 10 · the leg line gains `spawn-guard self-test`, whose guard `tools/workflows/replay_scorer.py` trips; the transcript readers are named as landed, `measure_existence_searches` and `read_transcript_calls` with no `resolve_session_tree`, the `runlog` row is stated as landed and the instance is scored as `--experiment <src>`; the dump is restated as TOOL-dTotalRecall-8 section 4 "The record"'s text, and how the past-tree record is read is the open fork F4; F1's premise is restated on TOOL-dFurnishedOrders-17 and its ask and S3's render are the open fork F5, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 21, 22 and 23.
- rev-7 · 2026-12-07 · section 1 · section 2 preamble, S1, S3, S8 · section 3 Non-goals, Edges · section 4 Evidence, The counts, The runs, Files touched · section 5 · section 6 AC2, AC7 · section 7 · section 8 F3 · section 9 · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-16-alignment-brief, its items R1 to R3 and its re-verification, against the run branch's head `b1301b392`: R1, TOOL-dLinkedLibrary-14 rev-5 mints `tools/playbook/gov_code.py` with `derive_callers`, `derive_callees` and `derive_tests` and the verbs `callers` and `tests`, no `callees`, in the `playbook-render` kit, and S3 reads none of them, since F5 (b), resolved 2026-12-04 and folded here, hands `tools/playbook/code_record.py#print_neighbourhood`'s rows, so the Edges bullet for TOOL-dLinkedLibrary-14 names that payload as unread and section 4 Evidence states unit 14's rev-5 surface; R2, re-derived from `tools/workflows/kit.toml` and `tools/govkit/govkit.py#selfcheck` check 7, which reads a row's `kit` as a registry id: the record and neighbourhood reads are one new row naming `playbook-render`, F4 (b) folded, the `runlog` row keeps the transcript read, and the `memory-tree` row now carries the seed read, `tools/check-spec-tokens.py#extract_files_touched` reaching `tools/memory-tree/design_lib.py#read_spec_writes`, F3's pick (b) standing with that one path moved; R3, TOOL-dFairHearing-12, -23 and -30 are CLOSED at the head, and `INSTANCES`, `derive_paired_cases`, `read_raw_output`, `check_experiment`, `scan_pairing_sites`, `measure_existence_searches`, `read_transcript_calls` and `measure_call_searches` are tracked in `tools/workflows/replay_scorer.py`, so no precondition diverges; R4, `scan_pairing_sites` skips its own file, so it never reads the instance: S1 says so and AC7, which observed nothing, is dropped with its `covers` entry; R5, the research record's cites are pinned at blob `5edb57a1c008`, where the losing test is line 93 and the 16-of-20 figure line 94, not line 91, and rev-1's at blob `32a7a46bf3e9`; R6, `extract_files_touched` is cited by symbol, not at line 564, where it no longer sits; R7, F3's precedent cite names the `unattended` and `review-harness` rows of `tools/memory-tree/kit.toml`, which holds no `drift-audit` row at the head; R8, `tools/workflows/tier2-review.template.js` and `tools/workflows/tier2-review.js` leave Files touched, the version line the lander's, and section 3 says so and keeps `memory/map/generated/` out; R9, the leg line, re-derived by `check-spec-tokens.py --legs-for` over the paths left, gains `hook destinations self-test` and `policy fixtures`, which `tools/workflows/kit.toml` trips; every section sign before a digit is spelled by name. No Files touched path is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`. Hand-offs: TOOL-dLinkedLibrary-14's hands-off bullet to this unit names readers S3 no longer calls, left to that spec's next revision; TOOL-dLinkedLibrary-52's `measure_read_files` is unchanged.
- rev-8 · 2026-12-07 · section 1 · section 2 S4, S7 · section 4 Evidence, The runs · section 5 · section 6 AC6 · section 8 F6 added, resolved · section 9 rev-1 line · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-brief, after S4's runs were refused at the run branch's head: R1, where the `with` arm's brief sits, is F6, resolved (a), the brief committed at its own path in the clone before the clean check, so S4, "The runs" table, S7 and AC6 name each attempt's parent and `HEAD`; R2, S4 runs `git branch main HEAD` in each clone before any read, and section 5 names the `refs/heads/main names no commit` refusal it prevents; R3, AC6's `cost:` line names the six inline `facts` lists beside the twelve builder runs; the research record's cites in sections 1, 4 and 9 name its sections and rows, not lines; no `KIT_*_VERSION` constant or `gov:kit` marker moved, the lander's.
- rev-9 · 2026-12-07 · section 1 · section 2 preamble, S4 and S7 removed · section 3 Non-goals, Edges · section 4 The runs, Inventory, Rollout, Files touched · section 5 · section 6 AC6 dropped · section 8 F7 added, resolved · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-16-divergence-2-brief, after S4's first run, `k1o1`, was stopped: R1, F7 resolved (a), so S4 and S7 are restated in section 3 as the follow-up's, with why, AC6 is dropped, the verdict record and manifest leave Files touched and Inventory, and TOOL-dFairHearing-30 leaves the consumes-from edge and the seams; S6's `derive_code_verdict` stays as built, observed by S8's plants; R2, section 3 records the twelve prepared clones on disk at rev-8's shape, `k1o1` spent, its arm's runs `k1o2` and a new `k1o3`, every other clone unused; the closing item, no bare `path:line` cite was found, every numeric fact written carries DERIVED on its line, and no `KIT_*_VERSION` constant or `gov:kit` marker moved, the lander's.

## 10. Reuse audit

The seams extended: TOOL-dFairHearing-12's scorer factory, a fourth `INSTANCES` row pairing only
through `tools/workflows/replay_scorer.py#derive_paired_cases`; TOOL-dTotalRecall-17's
`tools/workflows/replay_scorer.py#measure_existence_searches` and its runlog readers, shared rather
than copied, with `tools/workflows/replay_scorer.py#resolve_kit_dir` finding a kit as
`tools/workflows/replay_scorer.py#resolve_runlog_extract` already does; TOOL-dFairHearing-30's clone
procedure, which the follow-up's runs take (section 3); TOOL-dTotalRecall-8's `tools/playbook/code_record.py#derive_code_record` for P and
`tools/playbook/code_record.py#print_neighbourhood` for the slot's rows, the rows the product slot
renders, so no second render is built; and `tools/check-spec-tokens.py#extract_files_touched` for
the seed. `python tools/codebase-map/reuse_lookup.py "score recall of files read in a replay with and
without a context slot"` ranked name stems (`read`, `read_text`, `score` in
`tools/memory-recall/bench.py`); `bench.py`'s `score` ranks a live retrieval per query and pairs no
committed population, which TOOL-dFairHearing-12 section 3 records too, so no existing seam fits beyond the
factory. Scout C's runlog lines agreed with source at base, and the symbols above at the run
branch's head. The recall query returned scout C's row and TOOL-dTotalRecall-17's scout row, which
names the same transcript readers.

Recall terms used: `python tools/memory-recall/query.py "how is the code slot scored against its seed by replaying a unit's file reads" --terms "code slot replay losing test seed one hop kit siblings recall files read scorer factory code-replay"`
