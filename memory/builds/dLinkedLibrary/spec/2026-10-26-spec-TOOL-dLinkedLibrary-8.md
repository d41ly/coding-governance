# TOOL-dLinkedLibrary-8 — retrofit's record kinds, the `origin` field, and the `adopt` program the core's own command runs

**Status:** CLOSED · rev-8 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 20 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0245@2d7af537 whole
**Carries:** node:record-kind.baseline
**Carries:** node:record-kind.census
**Carries:** node:record-kind.ruling
**Carries:** node:policy-key.retrofit.decisions
**Carries:** node:policy-key.retrofit.practice-pending
**Carries:** node:policy-key.retrofit.reconstruct
**Carries:** node:item.adopt.census
**Carries:** node:item.adopt.practices
**Carries:** node:item.adopt.decisions
**Carries:** node:item.adopt.decisions-ratify
**Carries:** node:item.adopt.reconstruct

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-8-deviation-81.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-8-deviation-81.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-8-deviation-82.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-8-deviation-82.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-8-deviation-83.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-8-deviation-83.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-8-deviation-84.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-8-deviation-84.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md) | log | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-30.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-30.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-41.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-41.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-42.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-8-red-fix-42.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-8-1-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-8-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks.md) | research | TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-22 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

Nothing takes a census of a repository's own practices (gap-mem-24), and records carry no origin,
so a reconstructed record reads as written (gap-mem-25). This unit lands retrofit's `baseline` and
`census` record kinds with the `ruling` kind the owner's practice rulings need, the `origin` field
the record door derives on every record it writes, and the `adopt` program the core's own command
runs where distribution is absent: `adopt.census`; `adopt.practices`, the owner's one ruling per
practice through `retrofit.practice-pending`; `adopt.decisions`, two raters by the author's rubric
through `retrofit.decisions`, a candidate the raters split on kept `reconstructed` and not major and
ratified by the owner only under `docs-owner-ratifies` or `docs-and-trailers` (the owner's FK-4-6);
and `adopt.reconstruct`, which `retrofit.reconstruct` governs. A decision the owner declines is kept
`rejected`.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each CLOSED and re-read at the run branch's head
`130ed96c3`: the kind registry and its factory `tools/memory-tree/record_kinds.py#add_record_kind`, the
`new` verb (TOOL-dTotalRecall-1, -16, -18, -25, -42); `tools/memory-tree/tree_lib.py#TYPED_RECORD_KINDS`
and the per-kind table `tools/memory-tree/build_records.py#KINDS`, refused at import when the two differ
(PLAY-dOrderedCharter-42); the record door `gov_record.py new <kind>` over
`tools/memory-tree/build_records.py#write_new_record`, whose header carries `Made-by` and `Caused-by`
(TOOL-dTotalRecall-2, -19); `tools/playbook/core.py#main` and the owner proof as landed,
`tools/playbook/instructions_edit.py#check_terminal_proof` (PLAY-dOrderedCharter-7, -15 S5); the item
rows of `tools/loop/loop.toml`, `tools/loop/loop_lib.py#check_program` and its no-step programs
`tools/loop/loop_lib.py#PROGRAM_SEGMENTS` (TOOL-dDeclaredLoop-12, -50), and the `[[record-version]]` rows
`tools/loop/loop_items.py#check_record_versions` grades (TOOL-dDeclaredLoop-24); the ledger factory
`tools/memory-tree/legacy_ledger.py`, its `seed` and `read_registrations` (TOOL-dWitnessedBar-13, -15);
the trailer reader `tools/memory-tree/commit_trailers.py#read_commits`, `Decided` a `[[trailer]]` key of
`tools/playbook/edges.toml`; unit 1's `tools/memory-tree/decision_rubric.py` (S6); and the kit's one
policy read `tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8). Divergences at the
head, each restated below: `commit_trailers.decided(commit)` (TOOL-dDeclaredLoop-23 S3) is no function,
the read being `read_commits`; `program = "adopt"` (section 8 F2's ask, TOOL-dDeclaredLoop-118) is filed and
unbuilt; the route target `end` (section 8 F5's ask) was never filed; `item.test.seed` (TOOL-dWitnessedBar-15)
is no row of `tools/loop/loop.toml`, waiting on TOOL-dDeclaredLoop-118; and the record-version pins live
in `tools/loop/loop.toml`, not `tools/loop/item-schema.toml`. Each precondition held again at
`8475bfb99`, by the builder's check the divergence brief records; that check's findings are R1 to R5
of section 9's rev-8 line.

- **S1** — The kinds, each a `[[record-kind]]` row of `tools/memory-tree/record-kinds.toml` (shared
  interface I3, node `record-kind.<name>`), each row's values section 4 "The kinds"'s. The factory
  `tools/memory-tree/record_kinds.py#add_record_kind` requires `--tag`, `--writer`, `--check`, `--home`,
  `--layer`, `--lifecycle`, `--purpose`, one of `--reader` or `--readers-none`, and one `--field` per
  key of a `fields` row; for a member of `TYPED_RECORD_KINDS` it writes `schema.source` and the
  `id-rule` itself; it writes no `unarmed` or `cardinality`; and its `NEW_FORMS` refuse a `rows` row.
  S1 lands in this order: `census` and `ruling` added to `TYPED_RECORD_KINDS` in
  `tools/memory-tree/tree_lib.py`, which `RECORD_KIND_TOKENS` concatenates, so their Serves lines bind
  and a `-census-<n>.md` or `-ruling-<n>.md` record serving another kind reads malformed; each a row of
  `tools/memory-tree/build_records.py#KINDS`, `required` section 4's fields then `Caused-by` and `closed` section 4's
  sets; then `record_kinds.py new` once each for `census` and `ruling`, writer `gov_record.py new <kind>`,
  check `memory hygiene`; then by hand each row's `cardinality = { caused-by = { per-source = "1",
  per-target = "many" } }` and `unarmed` line, as the `shape-run` row carries them. The `baseline` row
  is appended by hand in the registry's column order and the view re-rendered by
  `python tools/memory-tree/record_kinds.py --write` (section 8 F6, resolved): form `rows`, writer
  `legacy_ledger.py seed`, `home` and `check` the sentinel `ledger`, meaning each `[[ledger]]`
  registration's own `home` and `leg`, read by `read_registrations`. `check_record_kinds` and
  `tools/memory-tree/record_kinds.py#check_home` admit the sentinel on a `rows` row alone and grade it as
  a literal: every registered `leg` must be a leg of `tools/gate-legs.json`, and a registration whose
  `leg` names none refuses, naming `baseline` and that leg. A registered `home` that is untracked reads
  `unseeded`: the check prints `baseline: unseeded <home>` and never refuses it, since a home is
  seeded by `legacy_ledger.py seed`, not by this registry. The registered homes untracked at
  `8475bfb99` are `memory/project/severity-unlabelled.txt` and `memory/project/live-rows.txt` (DERIVED,
  `git ls-files` at that head). Observed by AC9.
- **S2** — The `origin` field (shared interface I20): every record the door writes carries one origin
  after its `Made-by`, a `- **Origin:** <value>` field after a typed kind's `- **Made-by:**` and a
  `**Origin:** <value>` line after an untyped kind's `**Caused-by:**`, its value `written`,
  `reconstructed@<sha8> <sources>` or `imported:<path>`, derived by the door and never typed. The door
  writes `written` unless its caller passes `--reconstructed-from <sha> --source <path>…`, from which
  it derives `reconstructed@<sha8> <sources>` after checking that the sha resolves and each source
  exists at it, or `--imported-from <path>`, which it derives as `imported:<path>` after checking the
  path is tracked and outside the memory root. A `--field Origin=<value>` is refused, exit 2, as
  `--field Made-by` is. `write_new_record` takes the two as keywords after `edges`,
  `reconstructed_from` and `imported_from`. Observed by AC8.
- **S3** — The program, `python tools/playbook/core.py adopt <verb> --build <slug> --unit <id>`
  (shared interface I21), `<verb>` one of `census`, `practices`, `decisions` and `reconstruct`, with
  `instructions` reserved for TOOL-dLinkedLibrary-23. A branch of `tools/playbook/core.py#main`
  dispatches each verb as a subprocess to `tools/memory-tree/adopt_program.py`, found by
  `resolve_kit_dir("memory-tree", "adopt_program.py", KIT_DIR)`, the resolver
  `tools/playbook/policy_value.py#resolve_kit_dir` as `tools/playbook/core.py#load_memory_tree` uses it,
  so no kit imports a sibling. `--build` and `--unit` name the build the owner opened for the adoption
  and its unit, under whose claim the door mints every record; without them the program refuses. Never
  `govkit adopt`, `tools/govkit/govkit.py#cmd_adopt`, which writes the install receipt. Observed by AC1.
- **S4** — `adopt census`: a read-only scan of the tree at HEAD by `scan_practices(root, sha)` over
  the classes of section 4 "The census", each CI job its own practice and a job whose steps deploy, publish
  or push marked `refused`. It writes one `census` record per practice, caused by the `--unit` id,
  ranked by instances, largest first; the heat ranking of keys times reads is dTendedCadence's, and the
  census prints `heat — not installed` until it lands. A re-run at the same SHA writes nothing new: the
  door answers `exists` for a record whose content key matches (TOOL-dTotalRecall-117). Observed by AC1.
- **S5** — `adopt practices`: with no flag, it prints each practice no `ruling` names, in rank
  order, with the four practice rulings of section 4 "The kinds" and the recommendation and unruled reading
  `retrofit.practice-pending` gives, per section 4 "The pending practice". `--rule <census record> <ruling>
  --reason <text>` writes one `ruling` record caused by that census record's stem. The owner proof is
  tested once, by `core.py` before it dispatches `--rule` or `--ratify`: where
  `tools/playbook/instructions_edit.py#check_terminal_proof` answers None it exits 2; and
  `adopt_program.py` refuses either write, exit 2, where
  `tools/memory-tree/build_records.py#read_mint_authority` answers `lease-<build>`, a session holding
  the build lease being no owner. It refuses a second ruling for one practice and an `import` of a
  `refused` CI job. Observed by AC2.
- **S6** — `adopt decisions`: `--candidates` prints one `<candidate id> TAB <text>` line per candidate,
  the shape `decision_rubric.py rows` prints, with `decision_rubric.py#RUBRIC` and `#CLASSES`, for two
  raters; the candidates are the `decision-doc` practices' documents, one per document section headed as
  a decision, and, under `docs-and-trailers` only, each `Decided` value
  `tools/memory-tree/commit_trailers.py#read_commits(root, ["HEAD"], ["Decided"])` returns; a candidate id
  is the first 8 hex digits (PINNED) of the SHA-1 of its source and anchor, and a source a `declined`
  ruling names is never a candidate again. `--rate <labels-a> <labels-b>` reads the two raters' labels
  files through `tools/memory-tree/decision_rubric.py#read_label_rows`, the fenced
  `<id>\t<class>\t<home>` form, and computes the agreement with
  `tools/memory-tree/decision_rubric.py#derive_kappa` over each file's `{id: class}`. Below
  `tools/memory-tree/decision_rubric.py#PASS_KAPPA` no candidate moves, and the rubric is revised and
  the candidates rated again. Each below-floor `--rate` draws one `re-dispatch` on the adoption build's
  budget by `budget.py draw --build <slug> --cause re-dispatch --item item.adopt.decisions`, then asks
  `budget.py count --build <slug> --item item.adopt.decisions`, a verb this unit adds to
  `tools/loop/budget.py#main` over `tools/loop/budget.py#count_returns`, printing `<n>
  converging|non-converging`; `adopt_program.py` runs both as subprocesses of the `tools/loop/budget.py`
  `resolve_kit_dir` finds, since no kit imports a sibling (section 8 F8). The verb exits 3 naming the
  agreement, or, where `count` prints `non-converging` or `draw` answers `exhausted`, naming the
  exhausted bound. The round count is the budget's, never a caller-typed flag. At or above it, the verb writes the adoption's routing record (section 4 "The decisions"), every candidate a
  row with its two labels, its settled class or `split`, its origin `reconstructed@<sha8> <source>` and
  its lifecycle `reconstructed`; a split candidate is never major (FK-4-6). Observed by AC3, AC4 and AC6.
- **S7** — `adopt.decisions-ratify`, through `retrofit.decisions`: under `author-rubric` (the
  default) no reconstructed decision waits on the owner; under `docs-owner-ratifies` and
  `docs-and-trailers`, `adopt decisions --ratify` lists each candidate settled `major` and each
  `split` one, and `--ratify <candidate id> ratified|declined --reason <text>` writes a `ruling` under
  S5's proof, its `Subject` `<routing record>#<candidate id>`, caused by the routing record's stem. A
  decision's lifecycle is derived, never rewritten into the landed routing record:
  `read_decision_lifecycle(root, build)` answers `rejected` for a candidate a `declined` ruling names and
  `reconstructed` otherwise, and the program's listings omit `rejected` ones. Observed by AC3 and AC5.
- **S8** — `adopt reconstruct`, through `retrofit.reconstruct`: under `on-touch` (the default) it
  prints `reconstruct — not run: retrofit.reconstruct is on-touch` and exits 0, `build.unit-pass`
  reconstructing on first touch; under `at-adoption` it runs once, after a census exists, and a second
  run refuses naming the first; under `on-ask` the owner's call is the ask and it runs each time.
  A run builds a brief for an agent naming each code path no dossier claims, per kit, where the
  codebase map is installed, and writes it through the door as a `research` record,
  `gov_record.py new research --name reconstruct-brief`, named
  `<date>-build-<unit id>-reconstruct-brief.md` and caused by the newest `census` record; a second
  `at-adoption` run finds that record and exits 2 naming it (section 8 F9). `adopt reconstruct --land
  <dossier file> --reconstructed-from <sha> --source <path>…` lands one returned dossier under the
  map's `features/` with a column-0 `**Origin:** reconstructed@<sha8> <sources>` line under its H1,
  the sha and sources checked as S2's door checks them, and refuses, exit 2, a dossier whose name
  already exists there. With the map absent it prints `reconstruct — nothing: the codebase map is
  not installed`. Observed by AC7.
- **S9** — The items (section 8 F7): `adopt` joins `tools/loop/loop_lib.py#PROGRAM_SEGMENTS`, as the review,
  probe and entry programs did, and `check_program` admits the route target `end` on an `item.adopt.`
  row alone, refusing it on any other row; the docstring and `tools/loop/README.md` name both. Five
  `[[item]]` rows in `tools/loop/loop.toml`, each `step = "none"`, tags `item.adopt.census`,
  `item.adopt.practices`, `item.adopt.decisions`, `item.adopt.decisions-ratify` and
  `item.adopt.reconstruct`, transcribed from flow-steps' `[adopt]` table per section 4 "The items": one actor
  of one kind (TOOL-dDeclaredLoop-9 S1), `inputs`, `allowance` and `returns` on every non-role item,
  each input naming a layer tag, each `returns` `record-kind.<name>@<n>`, and `routes` exactly the
  outcomes, each a declared item, a stand-in or `end`. `item.adopt.decisions`, the one role item,
  carries the outcome `probe` routed to `tools/loop/loop_lib.py#PROBE_STAND_IN`, which
  `tools/loop/loop_lib.py#check_probe_outcomes` (TOOL-dPlacedRequest-7 S8) requires of every role item
  outside `item.probe.`. Two `[[record-version]]` rows in
  `tools/loop/loop.toml` pin `record-kind.census` and `record-kind.ruling` at version 1 (PINNED), each `fields`
  the hash `tools/loop/loop_items.py#derive_record_hash` gives S1's `KINDS` row, as the
  `loop: record-version` line of `loop_items.py check` prints it; `research` and `dossier` are untyped
  and need no row. Two plants join `tools/loop/loop_lib.py#PLANTS`: `adopt-need`, an adopt row needing
  an undeclared item, and `end-on-step`, `end` on a step's row. Observed by AC10.
- **S10** — The keys: `retrofit.decisions`, `retrofit.practice-pending` and `retrofit.reconstruct`,
  each read once per verb by
  `tools/memory-tree/tree_lib.py#read_policy_value(<key>, root)`, each key a literal first argument,
  which runs `policy.py get` as a subprocess, since a kit imports no sibling. It raises `LookupError`
  where no policy kit resolves, on which each read takes its key's catalogue default and says so on
  stderr, as `tools/memory-tree/ratchet.py#read_widen_policy` reads `retrofit.widen`, and `ValueError`
  where the reader refuses, which is the verb's exit 2. `flow.route-backs` is read by no verb of this
  unit and not by S6: `tools/loop/budget.py#count_returns` reads it behind S6's `count` (section 8 F8).
  The three keys' `[[key]]` rows of
  `tools/policy/catalogue.toml`, owner dLinkedLibrary, gain `summary` and `usage`, as the
  `decisions.major` row carries them; their names leave `tools/policy/unsummarised-keys.txt` through
  `policy.py lists --write`, `.governance/policy.json` is regenerated by `policy.py mirror --write`, and
  `help/reference/policy.md` by `render_playbook.py --reference`. Observed by AC11.
- **S11** — The fixture, `python adopt_program.py --fixture --plant <case>`: a scratch repository with
  a remote, an adoption build and unit with the run-state home `budget.py draw` writes to, a committed `.governance/policy.toml` per plant, and the
  practices of section 4 "The census"; rater labels files and an owner-proof stub as the plants need. The
  plants are section 6's. Observed by AC1 to AC8.
- **S12** — The docs: `help/adopt.md`, the program's verbs in order, each policy value, the census
  classes, and what `origin` means on a record, each key's usage anchor the docs leg reads, linked from
  `help/README.md`; `help/loop.md` names the adopt program and its `end` target; in
  `tools/memory-tree/HYGIENE.template.md`, the `origin` field, `baseline`, and `census` and `ruling` in
  the closed kind list with a half-line each naming this unit, as the typed kinds sit there, rendered
  into `memory/HYGIENE.md` by `adopt-memory-tree.sh --render`. Observed by AC12.

## 3. Non-goals (OUT)

- `test.seed` and the ledger files themselves: dWitnessedBar's; `baseline` declares them as records
  and writes no rows.
- The origin check, `origin` in every slice and the digest's ranking: TOOL-dLinkedLibrary-9 and -2.
- `adopt.instructions` and the `instruction-file` practice's migration: TOOL-dLinkedLibrary-23.
- Importing a CI job as a leg, and the install and update hooks that call `adopt`: dShippedRelease's.
- The `decision` kind, the rubric, the routing of gov's own log rows and `derive_kappa`:
  TOOL-dLinkedLibrary-1's; an adopter's reconstructed decisions live in its routing record and add
  no log row.
- Heat ranking and the period's sweep: dTendedCadence's `maintain.retrofit-heat`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-1` — `tools/memory-tree/decision_rubric.py#derive_kappa`, the one two-rater agreement S6 computes, with `#CLASSES`, `#RUBRIC`, `#PASS_KAPPA` and `#read_label_rows`, the labels-file form the raters answer in
- **hands-off** `TOOL-dLinkedLibrary-9` — `origin`, the field and its three values the door writes, which that unit re-derives from history, renders and ranks
- **hands-off** `TOOL-dLinkedLibrary-10` — `baseline`, the kind whose records are the ledger's population files, whose progress the cell reports
- **hands-off** `TOOL-dLinkedLibrary-23` — `origin`, the `imported:<path>` value its paragraph proposals carry, beside the `adopt` dispatcher whose `instructions` verb it adds and the census class `instruction-file`
- **hands-off** `TOOL-dLinkedLibrary-23` — the `ruling` row's `closed` set, which holds this unit's literal rulings alone; the instruction-paragraph rulings `unit`, `amend <tag>` and `drop` are that unit's to add with the reader that holds them, since `tools/memory-tree/build_records.py#read_record` compares a closed value exactly and a parameterised `amend <tag>` is never a member
- **consumes-from** external — TOOL-dTotalRecall-1, -2, -8, -16, -18, -19 and -42, PLAY-dOrderedCharter-7, -15 and -42, TOOL-dDeclaredLoop-9, -12, -24 and -50, TOOL-dWitnessedBar-13 and -15, each CLOSED at the head `130ed96c3`
- **hands-off** `TOOL-dLinkedLibrary-37` — `adopt_program.py decisions --rate` and the door's `--imported-from`, through which unit 37 mints its two planted records (id 58)
- **hands-off** `TOOL-dLinkedLibrary-47` — `adopt program selftest`, the leg unit 47 adds to run this unit's plants; this unit's ledger names it for the arm line (id 50)
- **hands-off** `TOOL-dLinkedLibrary-51` — `CI_REFUSE_PATTERNS` and the `ci-job` class, which unit 51 widens (id 67)
- **hands-off** `TOOL-dLinkedLibrary-52` — `adopt_program.py`'s `split` plant, which unit 52 resizes so AC3 can pass; this unit's ledger answers AC3 AMENDED (ids 5, 24, 38)

## 4. Design

### Evidence

- No practice census exists: `tools/govkit/census.py`, by its module docstring, answers whether an
  adopter's blob is in gov's history, a different question; it shows the read-only shape S4 keeps.
- `govkit adopt` is taken: `tools/govkit/govkit.py#cmd_adopt` writes the install receipt.
- The three keys are `[[key]]` rows of `tools/policy/catalogue.toml`, owner dLinkedLibrary, with no
  `summary` or `usage`, so each name is on `tools/policy/unsummarised-keys.txt`, re-read at `130ed96c3`.
- `flow.route-backs` is a `[[key]]` row of `tools/policy/catalogue.toml`, owner dDeclaredLoop.
- The two-rater agreement is unit 1's, `tools/memory-tree/decision_rubric.py#derive_kappa`, Cohen's
  kappa; its `redraw` verb draws on unit 1's own budget row and is no bound S6 can reuse.
- The no-step programs' terminal outcomes route to a stand-in today, such as
  `stand-in:{prefix}/unattended/unattended.sh`; no row of `tools/loop/loop.toml` routes to `end`.

### The kinds

| Kind | Form | Fields, in order | Writer | Home | Lifecycle |
|---|---|---|---|---|---|
| `census` | `fields` | `Class`, `Practice`, `Instances`, `Paths`, `Rank`, `State`, `Taken at`, `Caused-by` | `gov_record.py new census` | `memory/builds/*/build/*-build-*-census-*.md` | `append-only` |
| `ruling` | `fields` | `Subject`, `Ruling`, `Ruled by`, `Reason`, `Caused-by` | `gov_record.py new ruling` | `memory/builds/*/build/*-build-*-ruling-*.md` | `append-only` |
| `baseline` | `rows` | none: each ledger file's header, graded by the factory | `legacy_ledger.py seed` | the sentinel `ledger` | `current-state` |

Every row's `layer` is `layer.memory`, its `readers` `[]` with `readers-none = "no work-order read key
hands it; adopt_program.py reads it"`, and its purpose one line naming the verb that writes it. The
`id-rule` is `<date>-build-<unit id>-<kind>-<n>.md` for `census` and `ruling`, which the factory writes,
and `""` for `baseline`. Gov's own tree holds no adoption build, so the `census` and `ruling` rows carry
`unarmed = "no adoption in this tree; core.py adopt arms it"` (TOOL-dTotalRecall-42 S2) and the
`caused-by` cardinality S1 names. A census record's cause is the adoption's `--unit` id, a ruling's its
subject record's stem.

`State` is `importable` or `refused: <why>`. `Ruling` is closed by its subject: `import`, `translate`,
`alongside` or `retire` for a census record; `ratified` or `declined` for a routing record's
candidate. `Ruled by` is `owner`. These literal words alone sit in `closed` on the `ruling` row of
`tools/memory-tree/build_records.py#KINDS`, which the door's write-boundary refusal reads through
`tools/memory-tree/build_records.py#read_record`, an exact comparison; the instruction-paragraph
rulings are TOOL-dLinkedLibrary-23's (section 3 Edges). Records are named
`<date>-build-<unit id>-<kind>-<n>.md` in the adoption build's `build/` folder, the typed kinds'
grammar (PLAY-dOrderedCharter-42 S1, S3).

### The pending practice

| `retrofit.practice-pending` | Recommended ruling | An unruled practice reads |
|---|---|---|
| `alongside` (the default, RF-4) | `alongside` | alongside, kept as it is |
| `propose-retire` | `retire` | `retire proposed`, kept as it is until the owner rules |

No value ends a practice without a ruling: retrofit's `[never]` forbids retiring a practice the
owner has not ruled on.

### The census

| Class | Found by |
|---|---|
| `lint-config` | a tracked `.eslintrc*`, `.prettierrc*`, `.editorconfig`, `.flake8`, `.pylintrc`, `.shellcheckrc`, `.golangci.yml`, or a `[tool.<linter>]` table of `pyproject.toml`, one practice per tool |
| `ci-job` | each job of `.github/workflows/*.yml`, `.gitlab-ci.yml` and `azure-pipelines.yml`, read by indentation without a YAML library; `refused` when a step's `run` or `uses` matches `CI_REFUSE_PATTERNS` (`git push`, `npm publish`, `twine upload`, `docker push`, `gh release`, `deploy`) |
| `decision-doc` | files under a directory named `adr` or `decisions`, and a tracked `DECISIONS.md` outside the memory root |
| `codeowners` | `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` |
| `comment-convention` | `TODO(`, `FIXME` and `XXX` markers in tracked code, one practice per marker, counted by `git grep -c` |
| `instruction-file` | `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursorrules` |

The memory root and gov's own installed kit paths are outside every class. `Instances` is the count
of files, jobs or markers; `Paths` names at most five, then `+<n>`.

### The decisions

The routing record is `<date>-build-<unit id>-decision-routing.md` in the adoption build's `build/`
folder, `**Serves:** research <unit id>`, its column-0 `**Origin:** reconstructed@<sha8> <sources>`
line naming the candidates' source documents, its first line under the H1 `kappa <k> over <n>
candidates · round <r>`, then one table row per candidate:

| Labels A and B | Settled | Major | Lifecycle at write | Listed for ratifying, under the two non-default values |
|---|---|---|---|---|
| both `major` | `major` | yes | `reconstructed` | yes |
| both one other class | that class | no | `reconstructed` | no |
| two different classes | `split` | no | `reconstructed` | yes |

Each row carries the candidate id, its source `path#anchor` or `commit:<sha8>` for a trailer, its
labels, its settled class and its origin `reconstructed@<sha8> <source>`.

### The items

| Tag | Actor | Needs | Inputs | Allowance | Returns | Outcomes and routes |
|---|---|---|---|---|---|---|
| `item.adopt.census` | `command:adopt.census` | none | `layer.memory:the tracked tree at HEAD` | `records` | `record-kind.census@1` | `taken` to `stand-in:{prefix}/memory-tree/legacy_ledger.py` |
| `item.adopt.practices` | `owner` | census | `layer.memory:record-kind.census@1` | `records` | `record-kind.ruling@1` | `ruled` to `stand-in:{prefix}/memory-tree/legacy_ledger.py`; `pending` to itself; `defaulted` to `end` |
| `item.adopt.decisions` | `role:gov-researcher` | census | the role's | the role's | `record-kind.research@1` | `routed` to `item.adopt.decisions-ratify`; `below-floor` to itself, within `flow.route-backs`; `probe` to `stand-in:{prefix}/loop/probe.py` (`tools/loop/loop_lib.py#PROBE_STAND_IN`) |
| `item.adopt.decisions-ratify` | `owner` | decisions | `layer.memory:record-kind.research@1` | `records` | `record-kind.ruling@1` | `ratified`, `declined`, `defaulted` to `end` (section 8 F5) |
| `item.adopt.reconstruct` | `command:adopt.reconstruct` | census | `layer.memory:record-kind.census@1` | `records` | `record-kind.dossier@1` | `done`, `skipped` (under `on-touch`) to `end` (section 8 F5) |

Each row's `step` is `none`, its `owner` `dLinkedLibrary`, its `witness` `{ class = "history", by = <the
record its returns names> }`, and each `allowance` a word of `tools/roles/check_roles.py#WRITES`. A ruling
and the census route to the seed's tool, the stand-in for `item.test.seed` while that row waits on
TOOL-dDeclaredLoop-118: flow-steps' `[adopt]` table names the seed as each ruling's migration, the seed
importing or translating each practice its ruling names. The termination check,
`tools/loop/termination.py`, holds each loop: `item.adopt.practices` carries `waits = ["pending"]`, and
both owner items `deadline = "policy.run.owner-deadline"` and `on-deadline = "defaulted"`, a practice
past it read as `retrofit.practice-pending` says and a candidate kept `reconstructed`;
`item.adopt.decisions` carries `draws = { below-floor = "re-dispatch" }`, a cause of
`tools/loop/budget.py#CAUSES`. `item.adopt.decisions` has one actor: flow-steps' "reviewer, as two
raters" is one role dispatched twice, and TOOL-dDeclaredLoop-9 refuses only a list, a comma or two kinds
in `actor` (its section 4 "The actor"); the slot is `gov-researcher`, the raters' (TOOL-dLinkedLibrary-1 section 4
"The rubric"), its role file `tools/roles/agents/gov-researcher.agent.md`.

### Inventory

Minted: `tools/memory-tree/adopt_program.py` with `scan_practices`, `derive_practice_rank`,
`derive_candidate_routes`, `read_decision_lifecycle`, `CI_REFUSE_PATTERNS`; the routing record; the `adopt` subcommand of `core.py`;
the door flags `--reconstructed-from`, `--source` and `--imported-from`; `adopt reconstruct --land`
and its `reconstruct-brief` research record; the `count` verb of `tools/loop/budget.py`; the kinds `census`,
`ruling`, `baseline`; the home sentinel `ledger`; the program segment `adopt` and the route target `end`;
the plants `adopt-need` and `end-on-step`; the five item rows; `help/adopt.md`. Naming cells:
each function asked of the lexicon's `--suggest` under `--as py.function` at the pass.

### Migration

None for existing records: a record with no `**Origin:**` line reads as unrecorded
(TOOL-dLinkedLibrary-9 S3), and nothing is backfilled.

### Rollout

The program runs only when called. Every default is the passive one: no owner wait under
`author-rubric`, alongside for an unruled practice, no reconstruction under `on-touch`.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py` (new)
- `tools/playbook/core.py`: the `adopt` dispatcher and the owner proof, S3, S5
- `tools/memory-tree/gov_record.py` and `tools/memory-tree/build_records.py`: S2, and S1's two `KINDS` rows
- `tools/memory-tree/tree_lib.py`: `census` and `ruling` in `TYPED_RECORD_KINDS`, S1
- `tools/memory-tree/record_kinds.py`: the `ledger` sentinel
- `tools/memory-tree/record-kinds.toml`: the three rows
- `tools/loop/loop.toml`: the five items and the two `[[record-version]]` rows, S9
- `tools/loop/loop_lib.py`: `adopt` in `PROGRAM_SEGMENTS`, the `end` target and two plants, S9
- `tools/loop/budget.py`: the `count` verb over `count_returns`, S6
- `tools/loop/README.md`
- `tools/memory-tree/HYGIENE.template.md` (the source) and `memory/HYGIENE.md` (its render)
- `tools/policy/catalogue.toml` and `tools/policy/unsummarised-keys.txt`, S10
- `.governance/policy.json` and `help/reference/policy.md`: regenerated, S10
- `tools/memory-tree/README.md`
- `help/adopt.md` (new), `help/README.md` and `help/loop.md`

No path above is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`, so no manifest re-stamp is
owed; each kit's version constant is the lander's.

### Alternatives rejected

- **The program inside `govkit`.** Its `adopt` verb writes the receipt, and the clause names the
  core's own command.
- **Hand-written census and ruling records.** The door is the one writer and derives `origin`; a
  hand-written record would type it.
- **A new top-level memory directory for adoption records.** The adoption build's folder is already a
  sanctioned home the door mints into.

## 5. Production-readiness checklist

- security — the census reads and never executes: CI files are parsed as text, a deploy, publish or
  push job is refused at the census, and nothing in the adopter's tree runs. Owner rulings pass the
  owner proof in `core.py` and are refused under a build lease. WHAT IT DOES NOT CHECK: a direct run of
  `adopt_program.py` outside `core.py` skips the terminal proof, and the lease refusal alone holds it.
  The door validates every field and every origin fact at the write boundary.
- perf / scale — one `git ls-files` and one `git grep -c` per marker class; decisions scale with the
  candidates, each rated once per round.
- error / empty / loading states — a repository with no practices writes no census record and says
  so; an agreement below `PASS_KAPPA` moves nothing; a missing build or unit refuses.
- observability — every verb prints what it wrote, each refusal names its rule, and the routes
  instrument keeps both raters' answers so the agreement can be re-derived.
- risks — a practice class the census does not know stays uncounted; the classes are a table this
  unit owns and extends.
- testing — the plants of S11.
- migration — none.
- user docs — `help/adopt.md`, S12.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant census` runs `core.py adopt census` over a
  repository holding `.eslintrc.json`, a workflow with jobs `test` and `release` (`npm publish`),
  an ADR file in an `adr` directory, `CODEOWNERS`, `CLAUDE.md` and three `TODO(` markers, it writes one
  `census` record per practice, `release` with `State` `refused: npm publish`, ranked by instances;
  `git status --porcelain` lists only the new records; a second run writes nothing; with `--build`
  absent it exits 2.
  Red when: two CI jobs share a record, a deploy job reads importable, or the scan changes a file.
- **AC2** — When the plant `practices` runs `adopt practices`, each unruled practice is listed with
  the recommendation `alongside`; with `retrofit.practice-pending = "propose-retire"` committed, the
  recommendation is `retire` and the practice reads `retire proposed`; `--rule <record> import` on
  `release` exits 2, a second ruling of one practice exits 2, and a ruling from a caller failing the
  owner proof, or minting under the build lease, exits 2.
  Red when: an unruled practice reads retired, or an automated caller writes a ruling.
- **AC3** — When the plant `split` rates four candidates, both raters `major` on one, both `minor` on
  one, `waiver` and `process-rule` on one and `major` and `minor` on another, at an agreement of
  `decision_rubric.py#PASS_KAPPA` or more, the routing record holds four rows with lifecycle `reconstructed` and an origin
  `reconstructed@<sha8> <source>`, the two split ones settled `split` with `Major` `no`; under
  `author-rubric` `--ratify` lists none; under `docs-owner-ratifies` it lists the major one and the
  two split ones.
  Red when: the planted split candidate is settled major, or is listed for ratifying under
  `author-rubric`.
- **AC4** — When the plant `floor` rates labels files whose `derive_kappa` agreement is below `PASS_KAPPA`, the
  verb exits 3 naming the agreement and writes no routing record, and `budget.py count --build <slug>
  --item item.adopt.decisions` prints `1 converging`; with `flow.route-backs = 1` committed, a second
  below-floor round draws a second `re-dispatch`, `count` prints `2 non-converging`, and the verb exits 3
  naming the exhausted bound.
  Red when: a candidate moves below the floor, a below-floor round draws nothing, or rounds run past the
  bound.
- **AC5** — When the plant `decline` runs `--ratify <candidate id> declined` under
  `docs-owner-ratifies`, `read_decision_lifecycle` answers `rejected` for it, the routing record's
  bytes are unchanged, and a following `--candidates` run omits its source.
  Red when: a declined decision is proposed again, or a landed record is rewritten.
- **AC6** — When the plant `trailers` commits a `Decided:` trailer, `--candidates` lists it under
  `retrofit.decisions = "docs-and-trailers"` and omits it under `docs-owner-ratifies`.
  Red when: trailers are read under a value that excludes them.
- **AC7** — When the plant `reconstruct` runs `adopt reconstruct`, under the default it prints
  `reconstruct — not run` and writes nothing; under `at-adoption` it writes the research record
  `<date>-build-<unit id>-reconstruct-brief.md`, caused by the newest census record and naming the
  unclaimed paths, and a second run exits 2 naming that record; under `on-ask` a second run is
  admitted. `--land <dossier> --reconstructed-from <sha> --source <path>` writes the dossier under
  the map's `features/` with its column-0 `**Origin:** reconstructed@<sha8> <path>` line, and a second
  `--land` of the same name exits 2.
  Red when: reconstruction runs under `on-touch` or twice under `at-adoption`, or a landed dossier is
  overwritten.
- **AC8** — When `python gov_record.py new census … --field Origin=written` runs, it exits 2; a record
  written with no origin flag carries `- **Origin:** written`; one written with
  `--reconstructed-from <sha> --source <path>` carries `reconstructed@<sha8> <path>`, and one naming
  a source absent at that sha exits 2.
  Red when: an origin value is accepted as typed, or an unverifiable source is recorded.
- **AC9** — When `python record_kinds.py --check` reads the registry with the three rows, it exits 0,
  printing `census: unarmed` and `ruling: unarmed` while gov's tree holds no record of either, and
  one `baseline: unseeded <home>` line per registered home that is untracked, S1's two at
  `8475bfb99` among them; with a planted `[[ledger]]` registration whose `leg` names no leg
  of the manifest, it exits 1 naming `baseline` and that leg, the one refusal the sentinel makes. When `python build_records.py --fixture --plant typed-kinds`
  (PLAY-dOrderedCharter-42 S4) runs, it writes a `census` and a `ruling` record and reads each `bound`.
  Red when: the `ledger` sentinel is read as a literal home, refuses an untracked home, or passes an
  unknown leg, or a census or ruling record reads malformed.
- **AC10** — When `python tools/loop/loop_lib.py --check` runs at the pass tip, it exits 0 and prints
  the `adopt` program's five `item.adopt.*` rows, with no `loop: probe outcomes` refusal naming
  `item.adopt.decisions`, whose `probe` routes to `PROBE_STAND_IN`; `python tools/loop/loop_items.py check` prints
  `loop: record-version record-kind.census · 1` and the same for `record-kind.ruling`;
  `python tools/loop/termination.py check` names no `item.adopt.` row; `--fixture --plant adopt-need`
  exits 1 naming the undeclared need, and `--fixture --plant end-on-step` exits 1 naming `end` on a
  step's row.
  Red when: an adopt item is outside the program check, or `end` passes outside the adopt program.
- **AC11** — When `python policy.py get retrofit.reconstruct` runs with no value set it prints
  `on-touch`, and after `policy.py lists --write` the summary list names none of the three keys.
  Red when: a row is missing or still unsummarised.
- **AC12** — When `grep -n "docs-and-trailers" adopt.md` runs over the help page, it finds the
  decisions section naming the three values of `retrofit.decisions` and the split rule.
  Red when: the page omits a verb or a policy value.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `record-kinds` · `loop definition` · `loop definition fixtures` · `loop item kind` · `loop termination` · `docs` · `help reference pages` · `kit epoch (shipped bytes move, the version moves)` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `policy fixtures` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · `adopt_program.py --selftest` runs every plant under the `record-kinds` leg, its failing case staged by a router that writes a split candidate major · none
New arm: tools/loop/loop_lib.py · covers AC10 · the plants `adopt-need` and `end-on-step` join `loop_lib.py --selftest`, each staging a row the check refuses · none

## 8. Open questions

- **F1 — Where do the program's records live, when `adopt` runs before any build?** Options: (a) a
  build the owner opens for the adoption, named by `--build` and `--unit`, its `build/` folder the
  home the door mints into under that build's claim; (b) a new sanctioned directory under the memory
  root, a change to hygiene check 3; (c) registries under `memory/project/`. (b) changes a governance
  carrier; (c) has no `**Serves:**` binding for a ruling. RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, every write through the door's existing minting rule. widens: none · relaxes: none
- **F2 — How is an adopt item declared, when the item schema names one of five steps?**
  TOOL-dDeclaredLoop-12 section 3 keeps every adopt item out of the five steps, and TOOL-dWitnessedBar-15 section 8
  F4 recommends the same ask for `item.test.seed`. Options: (a) ask dDeclaredLoop that an `[[item]]`
  row may name `program = "adopt"` in place of `step`; (b) declare the rows under `step.test`; (c)
  keep the items outside `loop.toml`. (b) misplaces them and (c) leaves the item join blind.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. The ask, for the main loop to file once:
  target dDeclaredLoop's `BACKLOG.md`, "AN ADOPT-PROGRAM ITEM HAS NO STEP. TOOL-dLinkedLibrary-8 and
  TOOL-dWitnessedBar-15 each declare `item.adopt.*` and `item.test.seed`, rows of flow-steps'
  `[adopt]` table, and TOOL-dDeclaredLoop-12's schema requires a step", accept "an `[[item]]` row
  naming `program = "adopt"` in place of `step` is held by `check_program`'s need, outcome, route and
  layer rules and not its step-exit rule, seen on a planted adopt row with an undeclared need".
  widens: none · relaxes: none · Re-pointed at rev-7 by F7: the `item.adopt.` rows join
  `PROGRAM_SEGMENTS`, and the filed ask, TOOL-dDeclaredLoop-118, stays for `item.test.seed`.
- **F3 — How does the `baseline` kind name its home, when each population's home differs?**
  Options: (a) a sentinel `ledger` meaning each registration's own `home` and `leg`, resolved by
  `read_registrations`; (b) the comma list of every registered home typed into the row; (c) one glob
  over every kit's directory. (b) types a fact the registrations own; (c) matches files that are not
  ledgers. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, one fact read where it lives.
  widens: none · relaxes: none
- **F4 — What does `adopt reconstruct` reconstruct?** The design says "records for code no unit
  touched" and names the first-touch dossier as the reconstructed record's other source
  (`memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md` `[origin]`). Options: (a) dossiers for the paths no dossier claims, where the codebase map is
  installed; (b) every record kind a unit pass writes; (c) code purposes. (b) names kinds whose
  first-touch writers are dScopedBuild's and unbuilt; (c) are not records and are
  TOOL-dLinkedLibrary-15's. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3. widens: none · relaxes: none
- **F5 — Where does an adopt item's terminal outcome route, when the program has no step and so no
  exit item?** `item.adopt.decisions-ratify`'s `ratified` and `declined` and `item.adopt.reconstruct`'s
  `done` and `skipped` end the program, and a route names a declared item, `transition` or
  `stand-in:<path>` (TOOL-dDeclaredLoop-12 S3). Options: (a) join F2's ask: on a `program = "adopt"`
  row, `check_program` admits the target `end`; (b) a declared exit item `item.adopt.exit`, a node
  flow-steps' `[adopt]` table (`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md`) does not name, so the design owns no such
  node; (c) `transition`, which reads a cross-step move the transition tables join both ways
  (TOOL-dDeclaredLoop-12 section 3), from a program with no step. (b) mints an undesigned node and (c) a
  transition no table holds. Recommendation: (a). RESOLVED (owner, 2026-11-05): (a) join F2's ask, the
  target `end`. The ask the build run files in dDeclaredLoop's `BACKLOG.md`, with F2's: "an
  adopt-program item's terminal outcome routes to `end`" · accept `check_program` admits `end` on a
  `program = "adopt"` row and refuses it on a step row, seen on one planted row of each. At rev-7 the
  ask was never filed (DERIVED, `git grep` over `memory/` at `130ed96c3`); F7 lands the target here.
- **F6 — How does the `baseline` row land, now that the factory refuses a `rows` row?** S1 assumed
  `record_kinds.py new` wrote all three rows. As built,
  `tools/memory-tree/record_kinds.py#add_record_kind` writes the forms `fields`, `fence` and
  `generated` alone. Options: (a) the `baseline` row is appended by hand in the registry's column
  order, and `python record_kinds.py --write` re-renders the view; (b) `NEW_FORMS` gains `rows` in
  this unit or in TOOL-dLinkedLibrary-1, whose section 8 F5 puts the same choice for the `decision` row.
  Recommendation: (a), one answer for both specs: every `rows` row at HEAD was written by hand.
  RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — Who lands the adopt rows' step and the `end` target, now neither ask is built?** At
  `130ed96c3` F2's ask is TOOL-dDeclaredLoop-118, filed and unspecced; F5's was never filed; and
  `tools/loop/loop_lib.py#PROGRAM_SEGMENTS` is the seam three no-step programs joined, each row at
  `step = "none"`. Options: (a) this unit adds `adopt` to `PROGRAM_SEGMENTS` and has `check_program`
  admit `end` on an `item.adopt.` row alone, the owner's F5 accept as AC10, routing the census and a
  ruling to the seed's tool as a stand-in while `item.test.seed` waits; (b) S9 waits on
  TOOL-dDeclaredLoop-118 and a filed `end` ask, AC10 unobservable until both land. (a) meets AC10 and
  keeps F5's target and reuses the seam M5 found; (b) leaves S9 unbuildable.
  RESOLVED (agent, 2026-12-07, delegated): options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: `check_program`'s route rule, on `item.adopt.` rows alone
- **F8 — Where does the below-floor round count live, so S6 can stop at `flow.route-backs`?** Rev-7
  named the bound and no count. Options: (a) the build's budget: each below-floor `--rate` draws one
  `re-dispatch` through `budget.py draw`, the cause section 4 "The items" names for
  `item.adopt.decisions`, and a new `budget.py count --build <slug> --item <tag>` verb prints what
  `tools/loop/budget.py#count_returns` already answers, `<n> converging|non-converging`; (b) a round
  flag, `--rate … --round <r>`. Against (b): a caller-typed `--round` is a count the caller could lie
  about. RESOLVED (agent, 2026-12-07, delegated): (a). options: (a) the build's budget > (b) a round
  flag · pick: (a) the build's budget · admitted-by: principle.p18 · widens: none · relaxes: none
- **F9 — How does a second `at-adoption` run find the first, and how does a returned dossier land?**
  Rev-7 named the refusal and the landing with no trace and no verb. Options: (a) a brief record
  through the door: each `at-adoption` or `on-ask` run writes its brief as the `research` record
  `<date>-build-<unit id>-reconstruct-brief.md`, caused by the newest `census` record, which a second
  `at-adoption` run finds, and `adopt reconstruct --land` lands one dossier, refusing an existing name;
  (b) a marker file. Against (b): a marker file is an untyped record the door never sees. RESOLVED
  (agent, 2026-12-07, delegated): (a). options: (a) a brief record through the door > (b) a marker
  file · pick: (a) a brief record through the door · admitted-by: principle.p18 · widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 8, retrofit.md `[seed]`, `[origin]`,
  `[practices]` and RF-3, RF-4, flow-steps.md `[adopt]`, layer-memory.md `[contract]`'s
  `baseline`, `census` and `ruling` rows, and scout D's row for cl-0245.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-37, TOOL-dLinkedLibrary-47, TOOL-dLinkedLibrary-51, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · §2 preconditions, S1, S9, S10, S12 · §3 Edges · §4 "The kinds", "The items", Files touched · §6 AC9, AC10 · §8 F5 added, open · §10 · re-grounded on the parents at `1a61f21a2` per the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md`, rows 22, 24, 25, 26 and 27: the three calls spell their purpose and every column; `census` and `ruling` join `TYPED_RECORD_KINDS`, the factory's per-kind table and the HYGIENE closed list; the item rows take TOOL-dDeclaredLoop-12's and -24's schema; the `retrofit.*` keys are read through the memory-tree policy adapter. Row 26's split of `item.adopt.decisions` is not made: one role dispatched twice is one actor. F2 stays as it stands.
- rev-4 · 2026-11-05 · §2 S9 · §4 "The items" · §8 F5 · the owner resolved F5 to (a), by `2026-11-05-prompt-TOOL-dLinkedLibrary-8-owner-forks`: an adopt item's terminal outcome routes to `end`, the ask filed with F2's in dDeclaredLoop's `BACKLOG.md`.
- rev-5 · 2026-11-05 · §2 S1 · the cite of TOOL-dTotalRecall-1's verb taking no flag for the other columns names its section, `TOOL-dTotalRecall-1 S9`, not `:101-102`, which that spec's rev-5 moved onto its S8; cross-check row 9, no design change, by the brief prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md
- rev-6 · 2026-12-03 · §2 preconditions, S1, S10 · §7 · §8 F6 added, open · §10 · the leg line gains the five legs whose guards `tools/memory-tree/tree_lib.py` and `tools/memory-tree/check-memory-hygiene.sh` trip; S1 states the factory as built and its landing order, the tuple and per-kind table before `new` and the `unarmed` lines by hand; the policy read is cited as `tools/memory-tree/tree_lib.py#read_policy_value` with its `LookupError` fallback; how the `baseline` row lands is the open fork F6, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 13 and 14.
- rev-7 · 2026-12-07 · section 2, S1 to S3, S5, S6, S9, S10, S12 · section 3 Edges · section 4 · section 5 · section 6 AC2 to AC4, AC10 · section 7 · section 8 F2, F4, F5 notes, F7 added, resolved · section 10 · re-aligned to `130ed96c3` by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-8-alignment-brief. R1: every precondition re-read CLOSED; divergences named: `commit_trailers.decided` is `read_commits`, and the unbuilt `program = "adopt"` ask, the unfiled `end` ask and the absent `item.test.seed` are settled by F7 onto `PROGRAM_SEGMENTS`; the owner proof is `check_terminal_proof` in `core.py`, plus a lease refusal. R2: `census` and `ruling` take the typed home glob, `Caused-by` and its cardinality, and the door's `Made-by`; the record-version pins move to `tools/loop/loop.toml`; the owner items take `waits`, `deadline` and `on-deadline`, the decisions item `draws`, for `tools/loop/termination.py`; `help/reference/policy.md` re-renders; `check-memory-hygiene.sh` and every version constant leave Files touched. R3: S6 reads unit 1's `read_label_rows`, `derive_kappa`, `PASS_KAPPA`. Line cites re-spelled; `rank_practices` and `route_candidates`, refused by the lexicon, renamed; the leg line re-derived by `--legs-for`. No hand-off payload moves (units 9, 10, 23, 37, 47, 51, 52); the external consumes-from line is restated.
- rev-8 · 2026-12-07 · section 2 preconditions, S1, S6, S8 to S11 · section 3 Edges · section 4 "The kinds", "The items", Inventory, Files touched · section 6 AC4, AC7, AC9, AC10 · section 8 F8, F9 added, resolved · section 9 rev-1 line · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-8-divergence-brief, the builder's check at `8475bfb99`. R1: `item.adopt.decisions`, a role item, gains `probe` routed to `PROBE_STAND_IN`, as `check_probe_outcomes` requires. R2: the `ruling` row's `closed` holds this unit's literal rulings alone, the instruction-paragraph set a new hands-off edge to TOOL-dLinkedLibrary-23. R3: F8, the below-floor round count is the adoption build's budget, read by a new `budget.py count` verb over `count_returns`, which reads `flow.route-backs` in S6's stead; `tools/loop/budget.py` joins Files touched. R4: F9, the reconstruct brief is a `research` record through the door, and `adopt reconstruct --land` lands one dossier. R5: an untracked registered ledger home reads `unseeded`, never a refusal; only an unknown leg refuses. The rev-1 line's bare line cites re-spelled as sections; every version constant and `gov:kit` marker left to the lander.

## 10. Reuse audit

The seams extended: TOOL-dTotalRecall-1's registry and factory for the three kinds, with its
`check_record_kinds` taught the `ledger` sentinel; TOOL-dTotalRecall-2's door, which gains the origin
derivation rather than a second writer; PLAY-dOrderedCharter-7's `core.py` for the dispatcher and
PLAY-dOrderedCharter-15's `tools/playbook/instructions_edit.py#check_terminal_proof` for the owner
proof; TOOL-dDeclaredLoop-12's item rows on the no-step seam
`tools/loop/loop_lib.py#PROGRAM_SEGMENTS`; `tools/memory-tree/commit_trailers.py#read_commits` for
trailers; TOOL-dLinkedLibrary-1's `derive_kappa` and `read_label_rows`; the rework budget's
`tools/loop/budget.py#count_returns`, which a `count` verb prints, for S6's round bound (section 8 F8). `python tools/codebase-map/reuse_lookup.py "census of a
repository's own practices lint configs ci jobs decision documents codeowners"` ranked `census`
(`tools/memory-tree/merge-rows.py`), `CensusRefused` (`tools/process-monitor/census.py`) and
`tools/policy/policy.py#derive_census_tree`; each counts something else (merge rows,
processes, an install receipt), so no existing seam fits the practice census, and
`tools/govkit/census.py` is a fork census, read only for its read-only shape. Scout D's lines
agreed with source at base and, re-read at `130ed96c3`, still do (`tools/govkit/govkit.py#cmd_adopt`,
the three `retrofit.*` rows of `tools/policy/catalogue.toml`); its proposal to edit
`tools/memory-tree/tree_lib.py` stands in the form the parents now give it: S1 adds `census` and `ruling` to
`TYPED_RECORD_KINDS` (PLAY-dOrderedCharter-42 S1), since `RECORD_KIND_TOKENS` is the four untyped
tokens plus that tuple and no registry row joins it on its own (TOOL-dTotalRecall-18 S7). The policy
keys are read through the memory-tree kit's one policy read,
`tools/memory-tree/tree_lib.py#read_policy_value` (TOOL-aNimbleMend-8), not the policy kit's
`resolve` in process. The recall query returned scout D's row, the brief's row and
PLAY-dOrderedCharter-1's spec, and nothing that takes a practice census.

Recall terms used: `python tools/memory-recall/query.py "how does the adopt program take a census of practices and reconstruct decisions with two raters" --terms "adopt census practices ruling retrofit.decisions reconstructed rejected origin baseline two raters kappa FK-4-6"`
