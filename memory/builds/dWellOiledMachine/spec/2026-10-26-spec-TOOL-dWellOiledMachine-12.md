# TOOL-dWellOiledMachine-12 — sessions bound on every source, a card never silently undelivered, and each compaction flushed, journaled and re-oriented

**Status:** CLOSED · rev-9 · 2026-12-07 · node a · Tier-2 · base 0689e7fa · streams tooling · order 17 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0290@b1905801 whole
**Carries:** node:record-kind.session-binding

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-121.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-121.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-122.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-122.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-12-deviation-123.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-12-deviation-123.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-12-deviation-124.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-12-deviation-124.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-12-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-12-acceptance-ledger.md) | journal | — |
| [2026-12-07-build-TOOL-dWellOiledMachine-12-red-fix-41.md](../build/2026-12-07-build-TOOL-dWellOiledMachine-12-red-fix-41.md) | red-fix | — |
| [2026-12-13-build-TOOL-dWellOiledMachine-12-widen-36.md](../build/2026-12-13-build-TOOL-dWellOiledMachine-12-widen-36.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1317.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1317.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1318.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1318.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1319.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1319.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1320.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-12-deviation-1320.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback-brief.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback2-brief.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback2-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

A session today is keyed only by its per-session card, no matcher covers `fork`, a resume missed its
card 7 times in 14 with the cause unknown, and a compaction re-injects the kickoff's card and leaves no
record (gap-orient-12, gap-orient-14, gap-orient-18, gap-rt-07). Every SessionStart source writes the
session binding (I17); the replay can no longer end with nothing delivered, and a miss is listed by
session; the compact hook re-injects the build's current card; a PreCompact hook checkpoints the work in
flight and journals the compaction with its session, build, item and trigger; the keep-list names what a
summary drops; and the card is held under the harness's re-attachment cap (night pass, point 5).

## 2. Scope (IN)

- **S1** — The record (I17), `<git-common-dir>/gov/session-bindings/<session id>.md`: a header of
  `key: value` lines `session`, `owner` (`yes`, or the act id), `build` (a slug or `none`), `act` (an act
  id or `none`), `node` (the fleet tag), `started-utc`, `after` (a session id or `none`), `source`,
  `transcript` and `bound-utc`, then any `## <name>` sections, kept byte for byte by every write that
  does not name them. `source`, `transcript` and `bound-utc` refine I17's proposed field list, which
  this unit owns. The session id is refused unless it matches `^[A-Za-z0-9][A-Za-z0-9._-]*$` and
  carries no `..`, the card's rule (`skills/session-kickoff/manifest-check.sh#read_session_id`).
  Observed by AC1.
- **S2** — The one writer, `tools/runtime/session_binding.py`, with the verbs `bind` (the hook entry,
  the payload JSON on stdin), `set <sid> <key> <value>`, `put-section <sid> <name>` (the body on
  stdin), `path <sid>` and `read <sid>`. Every write holds `<sid>.lock` beside the record through
  `hold_lock(path, wait_s=2, stale_s=10)` in the new `tools/runtime/locks.py`, an exclusive create
  recording pid and start time as govkit's `take_write_lock` does
  (`tools/govkit/govkit.py#take_write_lock`), but waiting instead of refusing and breaking a lock older
  than `stale_s`; it replaces the record by a rename in its own directory, so two writers of one
  record, each its own process, never lose each other's write. Observed by AC1, AC9.
- **S3** — Bound on every source. `bind` reads `session_id`, `source` and `transcript_path`; writes
  `started-utc` once and `source`, `transcript` and `bound-utc` on every call; sets `owner` and `act` to
  the act id when the launch environment carries `GOV_ACT=<act>`, else `owner: yes` and `act: none`;
  and on `resume` or `fork` sets `after` to the first `sessionId` the transcript's first line carries when
  it differs from this session's id. The pack `tools/runtime/session-binding.fragment.json` runs it on
  SessionStart with matcher `startup|resume|clear|compact|fork`, class `record`, failure `open` (I9),
  carrying the pack fields unit 10 built (`tools/settings-merge.py#check_pack_fields`): `owner`
  `runtime`, `key` `none`, a `budget-ms`, and a one-line `purpose`. A fragment's interpreter is `node`
  or `bash` alone (`tools/settings-merge.py#load_fragment`), so the pack runs the new shim
  `tools/runtime/session-binding.sh` under `bash` with the argument `bind`: the shim resolves a python
  by the inline `resolve_python` block and runs `session_binding.py` beside it with the payload on
  stdin, failing open, as `tools/roles/return-check.sh` runs `handoff.py`.
  `skills/session-kickoff/orientation-replay.fragment.json` gains `fork` in its matcher, so an owner's
  forked session gets the replay; an act session (`owner` not `yes`) gets no card, its work order
  carrying every fact. Each new pack gains a `[[hook]]` stage row in `tools/loop/loop.toml`, which the
  stage join requires of every harness hook. Observed by AC1 and AC2.
- **S4** — The route names the build. `--card --append`, when the body it stores carries a `## route`
  with a `- build: <slug>` line, runs `session_binding.py set <sid> build <slug>`. Observed by AC5.
- **S5** — A replay that cannot end silent. `print_replay`
  (`skills/session-kickoff/manifest-check.sh#print_replay`) and `write_card`
  (`skills/session-kickoff/manifest-check.sh#write_card`), run as a hook, never exit non-zero: an
  over-cap card, which `print_card_refusal` (`skills/session-kickoff/manifest-check.sh#print_card_refusal`)
  ends with exit 2 today, a session id refused by `read_session_id`, or an unwritable home prints
  `card — not delivered · <reason>` and the `now —` line, exit 0. The dispatcher reads a pack's stdout
  into the session only from an exit-0 run (`tools/runtime/dispatch.js#readVerdict`,
  `tools/runtime/dispatch.js#runPacks`). A hook run is one whose session id came from the payload on
  stdin, `CARD_SID_GIVEN` empty (`skills/session-kickoff/manifest-check.sh@2f7a616a:238`); the
  `--card --write` and `--card --replay` commands run by hand with `--session` keep exit 2. Each replay
  and each write run as a hook records `delivered — <source> · <bytes> · <utc>` or
  `not delivered — <reason>` through `put-section <sid> delivery`. Observed by AC3.
- **S6** — Misses diagnosed. `python session_binding.py misses [--since <utc>]` prints one
  `card miss — <sid> · <source> · <bound-utc> · <why>` line per binding whose `source` is `resume`,
  `compact` or `fork`, `owner` is `yes`, and whose `## delivery` holds no line within 60 s of its
  `bound-utc` (`why` = `hook never ran`) or holds `not delivered` (`why` = its reason), then
  `card misses — <n>`, exit 0. Observed by AC4.
- **S7** — The build's current card at compact and resume. `print_replay` reads the build from the
  stored card's `## route` through `read_card_build`
  (`skills/session-kickoff/manifest-check.sh#read_card_build`) and resolves that build's card through
  `resolve_build_card` (`skills/session-kickoff/manifest-check.sh#resolve_build_card`,
  TOOL-dPlacedRequest-2 S7). When `read_card_build` reads no build and the binding's `build` is not
  `none`, `print_replay` passes the binding's build to `resolve_build_card` before printing, so the
  build card's current tail is what returns, never the session's startup card alone. Observed by AC5.
- **S8** — The PreCompact flush. `python session_binding.py precompact`, run through the shim by
  `tools/runtime/precompact.fragment.json` on PreCompact (matcher `*`, class `record`, failure `open`),
  reads `session_id`, `transcript_path` and `trigger`; when the session's tree holds uncommitted
  changes it records `git stash create`'s commit under the local ref `refs/gov/checkpoints/<sid>/<n>`
  and as `checkpoint — <sha12> · <k> path(s) · <utc>` in the binding's `## checkpoint` section,
  touching neither the tree, the index nor any branch; then it writes one journal line,
  `write_journal_line("compaction", {"session": <sid>, "build": <slug|none>, "item": <item tag|none>,
  "trigger": <auto|manual>})` (`tools/runtime/journal.py#write_journal_line`, I3,
  TOOL-dWellOiledMachine-16), `compaction` being a member of `tools/runtime/journal.py#JOURNAL_CLASSES`.
  The item is the act record's `item` for an act session, else the item
  TOOL-dDeclaredLoop-7's `python tools/loop/position.py <slug> --json` names for the binding's build,
  the loop kit found by `resolve_kit_dir` (`tools/runtime/launch.py#resolve_kit_dir`), else `none`.
  Observed by AC6.
- **S9** — The keep-list. One instruction unit, `unit.runtime.compact-keep-list`, scoped
  `unit.compact-instructions`, a `[[unit]]` row for `tools/runtime/instructions.toml`, a manifest
  `tools/playbook/instructions_edit.py#read_manifests` lists before it is written. Policy
  `owner-command-agents-propose` with proof `tty-cli` makes `tools/playbook/instructions_edit.py#run_write`
  refuse all but the owner at a terminal, so the pass runs `instructions_edit.py propose add --manifest
  runtime --tag unit.runtime.compact-keep-list --scope unit.compact-instructions …`, which writes nothing
  and prints an `apply with:` line (`tools/playbook/instructions_edit.py#render_proposal`), and files that
  line through `bash tools/unattended/unattended.sh --propose dWellOiledMachine --item
  TOOL-dWellOiledMachine-12 --step S9 --reason "<line>"` for the owner to apply (§8 F8); a reason is one
  line (`tools/unattended/unattended.sh#check_step_fields`), so the unit's `text` is §4's three sentences
  on one line. `tools/playbook/render_playbook.py#write_pointer_or_copy` writes after a claude pointer's
  imports a `# Compact instructions` heading and the lines
  `tools/playbook/render_playbook.py#render_unit_slots` expands for a `<!-- units:
  unit.compact-instructions -->` slot, only when it selects a unit, leaving out of the section every
  unit the slot reaches only through `reader.every`: at this base the overlay's level-0 adopter rules in
  `.governance/instructions.toml` are scoped `reader.every`, and
  `tools/playbook/instruction_units.py#derive_unit_selection` selects them for every selector, so with no
  `unit.compact-instructions` row the slot selects them and the pointer still gains no section; and
  `tools/playbook/render_playbook.py#write_entry_file` reads a pointer as `pointer, current` only when its
  bytes equal that render, rewriting without `--force` one holding the scope's imports alone or with a
  prior section. `--check-render` does not check the section: the base `check_import_line` reads a pointer
  with trailing lines as current. With no row the live pointer renders unchanged (§8 F2, amended, F6, F8).
  The section keeps the card's pointers, the build, the item and the open asks verbatim, and names the
  classes a summary loses: handles (SHAs, ids, citations), each decision's condition, rejected options
  and open forks. Observed by AC7.
- **S10** — The card's size check. The card door `write_session_card`
  (`skills/session-kickoff/manifest-check.sh#write_session_card`), through which `write_card` and
  `add_card_body` both store, refuses a card over `min(CARD_CAP_BYTES, reattach)`, `reattach` the
  measured value of the `reattach-cap-bytes` row in the session harness's capability table (I7,
  TOOL-dWellOiledMachine-14), read by `harness.py capability claude-code reattach-cap-bytes` (exit 0
  measured, 1 `unmeasured`) in the kit `skills/session-kickoff/manifest-check.sh#resolve_kit_file`
  finds. This unit adds `reattach-cap-bytes` to `tools/runtime/harness.py#CAPABILITY_NAMES`
  and seeds it in `tools/runtime/harnesses/claude-code.toml` as `value = "unmeasured"` (§8 F4, amended,
  and F7). The refusal names the row and both numbers. An unmeasured or missing row reads
  `CARD_CAP_BYTES` alone and says so on a `cap —` line the card gains. Observed by AC8.
- **S11** — The fixture, `python tools/runtime/session_binding.py --fixture --plant <case>`: a scratch
  repository with a stub harness payload per source and a stub capability table under
  `GOV_HARNESS_TABLES`, printing the case's observation, exit 0 when it holds. The leg
  `runtime session-binding fixtures` runs every case: one `[[gate_leg]]` row of `tools/runtime/kit.toml`,
  `enforces = ["principle.p22"]` (§8 F5), made by
  `python tools/run-gates/leg_factory.py new "runtime session-binding fixtures" --kit runtime …`,
  whose `--write` renders it into `tools/gate-legs.json` (TOOL-dWitnessedBar-11 S1 to S3;
  TOOL-dOrderedCharter-7 S3 reds a leg with no `enforces`). Observed by AC1 to AC10.

## 3. Non-goals (OUT)

- Moving the card into the binding and re-pointing `readCard`, `extractRouteUnits` and the card path:
  TOOL-dWellOiledMachine-38. Until it lands the card stays at `<git-common-dir>/orientation/<sid>.md`.
- Loading `memory.default-load`'s set and ending the replay with `next —`: TOOL-dWellOiledMachine-23.
- The build card's stores, lookup and resume lines: TOOL-dPlacedRequest-2 S2 to S7, called here.
- `context.on-full` and what a session does as its window fills: KICK-dKeptSession-14.
- Committing work in flight at a compaction: a commit belongs to the item's witness and the commit
  queue (TOOL-dWellOiledMachine-11, -40); S8 checkpoints and never commits.
- A subagent's own compaction: 0 of 2,708 transcripts compacted (layer-runtime `[sessions]`).
- The session node and its `after` edge: TOOL-dWellOiledMachine-35 reads S1's fields.
- A measured value for `reattach-cap-bytes`: the harness conformance fixture's live run owns the
  measurement (TOOL-dWellOiledMachine-36).

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-16` — `tools/runtime/journal.py#write_journal_line` with the `compaction` class of `tools/runtime/journal.py#JOURNAL_CLASSES`; without it S8 has no journal to write to
- **consumes-from** `TOOL-dWellOiledMachine-14` — `tools/runtime/harness.py#CAPABILITY_NAMES`, `tools/runtime/harness.py#check_capability_rows` and the claude-code table S10 adds `reattach-cap-bytes` to, read through `harness.py capability`
- **consumes-from** `TOOL-dWellOiledMachine-10` — the pack fields `tools/settings-merge.py#check_pack_fields` admits, which the two new fragments carry (I9), and `tools/runtime/dispatch.js#runPacks`, which runs them
- **hands-off** `TOOL-dWellOiledMachine-38` — `session-bindings`: the card body and its readers moved into the binding through `put-section`
- **hands-off** `TOOL-dWellOiledMachine-23` — `session-bindings`: the binding's `owner` and `build` select the default load
- **hands-off** `TOOL-dWellOiledMachine-35` — `session-bindings`: the session node and its `after` edge read from the record
- **hands-off** `TOOL-dWellOiledMachine-58` — `session-bindings`: `check_writer_binding` compares a writer to its record
- **hands-off** `TOOL-dWellOiledMachine-7` — `session-bindings`: the spawn check reads the caller's binding
- **hands-off** `TOOL-dWellOiledMachine-11` — `hold_lock`, the one waiting file lock the commit queue serialises on, never a copy
- **hands-off** `TOOL-dWellOiledMachine-6` — `session-bindings`: the supervisor launches each act session with `GOV_ACT=<act>` so `bind` writes `owner: <act>`
- **consumes-from** external — TOOL-dPlacedRequest-2 S7's `resolve_build_card`, PLAY-dOrderedCharter-15 and -43 for the keep-list unit and its render, and TOOL-dDeclaredLoop-7's `position.py`

- **hands-off** `TOOL-dWellOiledMachine-33` — `session-bindings`, the I17 record whose `owner` field S1 and S4 read
- **hands-off** `TOOL-dWellOiledMachine-4` — `session-bindings`, whose `owner` field decides whether a prompt is the owner's
- **hands-off** `TOOL-dWellOiledMachine-48` — `session-bindings`, whose `owner` and `transcript` fields `check_owner_present` reads
- **hands-off** `TOOL-dWellOiledMachine-53` — `hold_lock`, the lock every ledger write holds
- **hands-off** `TOOL-dWellOiledMachine-64` — `tools/runtime/instructions.toml`, which the moved hooks' message units join (finding 2)
- **hands-off** `TOOL-dWellOiledMachine-70` — `hold_lock`'s stale break, which that unit replaces with a rename and re-check (finding 38)
- **hands-off** `TOOL-dWellOiledMachine-73` — `session_binding.py`, the anchor that unit resolves the runtime kit by (finding 50)
- **hands-off** `TOOL-dWellOiledMachine-77` — `bind` and the binding's `owner` field, whose rule that unit narrows to sessions no machine launcher started (finding 63)
- **hands-off** `TOOL-dWellOiledMachine-79` — `session_binding.py` and its pack (findings 7, 42, 57), which the spec audit's minors batch repairs
- **hands-off** `TOOL-dWellOiledMachine-90` — card replay keyed on `owner`, which treats `machine` as `yes`, and `hold_lock`, under which the node salt is first created (findings 38, 69)
## 4. Design

### Evidence

SessionStart is wired as one settings entry, `node tools/runtime/dispatch.js SessionStart`, over the
packs `.claude/hook-packs.json` orders: `orientation-card` on `startup|clear` writes the card,
`orientation-replay` on `resume|compact` replays it
(`skills/session-kickoff/orientation-card.fragment.json`,
`skills/session-kickoff/orientation-replay.fragment.json`), and no pack matches `fork`. `write_card`
exits 2 on an over-cap card through `print_card_refusal`, and `read_session_id` exits 2 on a missing or
refused id. The dispatcher puts a pack's stdout into the session only from an exit-0 run: a `record`
pack's exit 2 is said on stderr and dropped, and any other exit is a failed pack journaled as
`hook-failure` (`tools/runtime/dispatch.js#runPacks`). So each of these returns nothing to the
session, which is one reading of the resume misses
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-sessions.md@daa81bbc:85`,
7 of 14 since 2026-09-15). The cause of those seven is not on this node (their transcripts
`2588f719`, `b710e9c3` and `1799cb98` are absent from `~/.claude/projects/C--projects-coding-governance/`),
so S5 closes the failure modes the code can produce and S6 names every later miss by session. The only
size check is `CARD_CAP_BYTES`, 8192 unless the environment sets it
(`skills/session-kickoff/manifest-check.sh#CARD_CAP_BYTES`), applied in the card door, not a harness
figure. No PreCompact pack exists at this base. The dispatcher runs one event's packs in table order,
where the harness ran matching hooks in parallel
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-hooks.md@b0dc01b0:49`);
S2 still locks, since the record's writers each run in a process of their own.

Unit 14 built the capability table as measured facts alone: `check_capability_rows` refuses a row
dated by no ISO date or versioned by no dotted version, and `read_capability` reads no such row
(`tools/runtime/harness.py#read_capability`). The documented figure of about 5,000 tokens (PINNED 2026-12-06)
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-runtime.md@c7422838:776`)
therefore cannot be a row (§8 F7).

### The record

```
session: 5e1d…
owner: yes
build: dWellOiledMachine
act: none
node: a
started-utc: 2026-10-26T20:01:07Z
after: none
source: compact
transcript: C:/Users/…/5e1d….jsonl
bound-utc: 2026-10-26T22:40:51Z

## delivery
delivered — compact · 3911 · 2026-10-26T22:40:52Z

## checkpoint
checkpoint — 4be0c2a91f3d · 3 path(s) · 2026-10-26T22:40:31Z
```

`after` from the transcript's first line is UNVERIFIED for every harness version: a harness that resumes
into the same session id leaves `after: none`, which is correct, and one that writes no predecessor id
leaves it `none`, which loses the edge without inventing one.

### The keep-list text

```
# Compact instructions

Keep verbatim: the card's pointers, the build, the item in flight, the open asks.
Keep every handle as written: commit SHAs, ids, file:line citations.
Keep each decision with its condition, the options it rejected, and every open fork.
```

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `<git-common-dir>/gov/session-bindings/<sid>.md` | record home | S1 |
| `hold_lock` | python function | `tools/runtime/locks.py` |
| `session_binding.py` verbs `bind`, `set`, `put-section`, `path`, `read`, `misses`, `precompact` | CLI | `tools/runtime/session_binding.py` |
| `session-binding.sh` | hook shim | `tools/runtime/session-binding.sh` |
| `session-binding`, `precompact` | hook packs | `tools/runtime/*.fragment.json` |
| `refs/gov/checkpoints/<sid>/<n>` | local ref namespace, never pushed | S8 |
| `reattach-cap-bytes` | capability name and seeded row | `tools/runtime/harness.py`, `tools/runtime/harnesses/claude-code.toml` |
| `unit.runtime.compact-keep-list`, scope `unit.compact-instructions` | instruction unit, proposed (§8 F8) | `memory/builds/dWellOiledMachine/RUN.md` |
| `GOV_ACT` | launch environment key | S3 |
| `card — not delivered`, `card miss —`, `checkpoint —`, `cap —` | output lines | S5, S6, S8, S10 |
| `runtime session-binding fixtures` | gate leg | `[[gate_leg]]` row of `tools/runtime/kit.toml` |

### Files touched (estimate)

- `tools/runtime/session_binding.py` (new)
- `tools/runtime/locks.py` (new)
- `tools/runtime/session-binding.sh` (new)
- `tools/runtime/session-binding.fragment.json` (new)
- `tools/runtime/precompact.fragment.json` (new)
- `tools/runtime/harness.py`: `reattach-cap-bytes` in `CAPABILITY_NAMES`
- `tools/runtime/harnesses/claude-code.toml`: the seeded row
- `tools/runtime/kit.toml`: the leg's declaration
- `tools/loop/loop.toml`: the two packs' `[[hook]]` stage rows
- `tools/playbook/render_playbook.py`: S9 in `write_pointer_or_copy` and `write_entry_file`, and its
  self-test arm in §7
- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/orientation-replay.fragment.json`
- `skills/session-kickoff/SKILL.md`: the resume paragraph
- `tools/check-wiring.test.sh`: the arm in §7
- `help/runtime.md`: a session-binding section
- `tools/gate-legs.json` (rendered by `leg_factory.py --write`, never edited)
- `.claude/hook-packs.json` and `.claude/settings.json` (rendered by the settings merge from the
  fragments, never edited; the settings gain a PreCompact dispatcher entry)
- `CLAUDE.md` (rendered by the entry-files scope, never edited)
- `memory/builds/dWellOiledMachine/RUN.md`: S9's proposal, written by `unattended.sh --propose`
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md` and
  `memory/map/generated/symbols.json` (re-rendered at the close for the new hooks and functions)
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md`: moved by
  closing this spec
- `memory/map/features/runtime.md`: the runtime dossier claims the gate-legs key `runtime session-binding
  fixtures` and the harness-hooks keys `PreCompact tools/runtime/session-binding.sh` and `SessionStart
  tools/runtime/session-binding.sh`, which the commit hooks require of a new leg and new hooks
- `memory/guides/SESSION-KICKOFF.md`: the manifest's `last-audit` re-stamp, since the commit stages files
  the manifest watches
- `.lexicon.conf`: the verb-offender pin re-measured for three arrivals (PINNED 2026-12-07): `hold_lock`,
  the name S2 and two siblings' hands-off rows fix, and `wrong_shell_at` and `refuse_wrong_shell` in the
  inline `refuse_wrong_shell` block of `tools/runtime/session-binding.sh`
- `tools/run-gates/selftest-budgets.txt` and `tools/govkit/subject-pins.tsv`: the budget row and the
  subject pin of the new held leg `runtime session-binding fixtures`

### Alternatives rejected

- **The binding written by `manifest-check.sh`.** Act sessions bind and get no card, so the binding
  cannot ride the card's hook; and the kickoff kit is the owner session's, not the runtime's.
- **A commit at PreCompact.** It would land outside the commit queue with no witness and no pass
  trailer; a stash commit under a local ref keeps the work with no history written.
- **A journal class for a card miss.** I3's classes are unit 16's; the miss lives in the record it is
  about, and `misses` reads it there.

## 5. Production-readiness checklist

- security — a node-local record keyed by a validated session id; no secret is read or written;
  checkpoint refs are never pushed.
- perf / scale — `bind` is one read and one rename; `precompact` adds one `git status` and at most one
  `git stash create`; the lock waits at most 2 s.
- error / empty / loading states — a hook that fails here fails open and never blocks a session start;
  a refused id writes nothing and the card hook says `not delivered`; an unmeasured or absent
  capability row falls back and says so.
- observability — the `## delivery` section per start, `card miss —` lines, and one `compaction`
  journal line per compaction.
- risks — `after` depends on the transcript's shape (§4); the keep-list's effect on a summary is
  unmeasured until TOOL-dWellOiledMachine-36's fixture runs a compaction; the keep-list waits on the
  owner applying S9's proposal (§8 F8); the card cap stays
  `CARD_CAP_BYTES` until a live run measures `reattach-cap-bytes`.
- testing — the fixture plants of AC1 to AC9 and the arms in §7.
- migration — none: the record home and the packs are new; the replay's exit change applies to hook
  runs only.
- user docs — `skills/session-kickoff/SKILL.md`'s resume paragraph names the delivery line and
  `misses`; `help/runtime.md` gains a session-binding section.

## 6. Acceptance criteria

The fixture is a scratch repository, a stub payload per source, a stub capability table under
`GOV_HARNESS_TABLES`, and the real `write_journal_line` with the scratch repository as its `root`.

- **AC1** — When `python session_binding.py --fixture --plant sources` runs `bind` once per source of
  `startup`, `resume`, `clear`, `compact` and `fork`, the record exists after the first, keeps its
  `started-utc`, and reads each source in turn; with `GOV_ACT=act-0123456789ab` set it reads
  `owner: act-0123456789ab`; a session id carrying `..` writes nothing.
  Red when: a source leaves no record, or a refused id is joined into a path.
- **AC2** — When `grep -c fork skills/session-kickoff/orientation-replay.fragment.json` runs it prints
  1, and the binding fragment's matcher reads `startup|resume|clear|compact|fork`.
  Red when: a SessionStart source has no binding entry.
- **AC3** — When `python session_binding.py --fixture --plant silent-replay` replays with the stored
  card absent and a planted over-cap render, the hook run prints `card — not delivered` and a `now —`
  line and exits 0, and the binding's `## delivery` holds `not delivered`; the same command run by hand
  with `--session` exits 2.
  Red when: a hook run exits non-zero, or prints nothing.
- **AC4** — When `python session_binding.py --fixture --plant miss` plants a `resume` binding with no
  delivery line and a `compact` one with a delivery 5 s after it, `misses` prints exactly one
  `card miss —` line naming the first with `hook never ran`, then `card misses — 1`.
  Red when: the delivered compaction is listed, or the miss is not.
- **AC5** — When `python session_binding.py --fixture --plant compact-card` appends a route naming
  `fx`, advances `fx`'s build card ref, then replays with source `compact`, the binding reads
  `build: fx` and the replay prints the advanced card's last step and a `card —` line.
  Red when: the replay prints the session's startup card without the build card.
- **AC6** — When `python session_binding.py --fixture --plant precompact` runs `precompact` with
  `trigger` `auto` over a tree with two uncommitted files, the scratch repository's
  runtime journal under its common directory holds one `class=compaction` line carrying
  `session=<sid>`, `build=fx`, `item=<tag>` and `trigger=auto`, `refs/gov/checkpoints/<sid>/1` names a
  commit whose tree holds both edits, and `git status --porcelain` is unchanged.
  Red when: no line is journaled, or the tree, index or branch moves.
- **AC7** — When a scratch clone `git clone -q --local . "$S/fx"` stages the proposed row in its
  runtime manifest and `python tools/playbook/render_playbook.py --render-scope
  entry-files --target "$S/fx" --aliases claude` runs, `grep -A4 "# Compact instructions" "$S/fx/CLAUDE.md"`
  names handles, a decision's condition, rejected options and open forks, and `--check-render --scope
  entry-files` over that target exits 0; on the live tree `grep -F "item TOOL-dWellOiledMachine-12 · step
  S9" memory/builds/dWellOiledMachine/RUN.md` prints the proposal naming `unit.runtime.compact-keep-list`,
  and `--check-render --scope entry-files` exits 0 with `CLAUDE.md` unchanged, the `reader.every` units the
  slot also selects left out of the section, so `grep -c "# Compact instructions" CLAUDE.md` prints 0.
  Red when: a `reader.every` unit lands in the section, the fixture lacks a class, a check reds, the live pointer changes, or no proposal is filed.
- **AC8** — When `python session_binding.py --fixture --plant card-cap` plants a measured
  `reattach-cap-bytes` row of 4096 in the stub table and a 5000-byte card body, `--card --append` exits
  2 naming `reattach-cap-bytes`, 4096 and 5000; with the row `unmeasured` the card's `cap —` line names
  `CARD_CAP_BYTES`; and `python tools/runtime/harness.py --check` exits 0 over the shipped table.
  Red when: a card over the planted cap is stored.
- **AC9** — When `python session_binding.py --fixture --plant race` runs `bind` and
  `put-section <sid> delivery` in two processes started together twenty times, every run's record holds
  both writes.
  Red when: one write is lost, as a planted writer without the lock shows.
- **AC10** — When `grep -n -A16 "runtime session-binding fixtures" tools/runtime/kit.toml` runs, it
  prints a `[[gate_leg]]` row whose `enforces` holds `principle.p22`; and
  `python tools/run-gates/leg_factory.py --check` exits 0 with that row declared.
  Red when: the leg is in the manifest with no declaration, or its declaration carries no `enforces`.

## 7. Gates

`manifest-check self-test` · `scratch-guard self-test` · `lexicon naming predicates` · `policy fixtures` · `check-wiring self-test` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `memory hygiene` · `runtime selftest` · `runtime points registry` · `install-prefix self-test` · `push-main self-test` · `settings-merge selftest` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `leak shapes (every leftover ends within its bound)` · `run-gates evidence` · `recall floor` · `recall floor arms` · `backlog migration selftest` · `build-index selftest` · `check-arms selftest` · `code record` · `corpus-ids selftest` · `gotchas selftest` · `govkit acceptance matrix` · `memory-recall kit selftest` · `playbook render selftest` · `routed-commits selftest` · `row-grammar selftest` · `straggler-guard arms` · `govkit selftest` · `govkit refusal join` · `runtime session-binding fixtures`

New arm: tools/runtime/session_binding.py · covers AC1 AC3 AC4 AC5 AC6 AC8 AC9 · each plant staged against a writer with the lock, the exit-0 hook path and the checkpoint removed in turn · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC3 AC8 · a hook-run replay over an over-cap render, staged by the base `write_card`, which exits 2 · none
New arm: tools/check-wiring.test.sh · covers AC2 · the rendered settings' SessionStart dispatcher entry matching `fork`, staged by the base fragments · none
New arm: tools/playbook/render_playbook.py · covers AC7 · a claude pointer rendered with the keep-list section, staged by the base `write_pointer_or_copy`, which writes no section · none

## 8. Open questions

- **F1 — What does the PreCompact hook flush?** (a) A checkpoint: `git stash create` under a local ref,
  recorded in the binding; (b) a commit on the branch; (c) nothing but the journal line. (b) commits
  outside the commit queue with no witness; (c) loses the work in flight the gap names. Rung 3, the most
  capable option that writes no history. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Where does the keep-list render?** (a) Root `CLAUDE.md`'s `# Compact instructions`; (b) a
  section of the charter reached through `@AGENTS.md`. The runtime layer measured that root `CLAUDE.md`
  returns after a compaction and left (b) unverified, and names (a) as the fallback. Rung 1, layer-runtime
  `[sessions]`. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
  Amended 2026-12-06 (F6): at this base the entry-files scope writes root `CLAUDE.md` as a pointer and
  renders no unit, so (a) is reached by extending its pointer writer, as F6 decides.
- **F3 — How is a resume miss of unknown cause diagnosed and closed?** A probe was tried first: read the
  three sessions' transcripts for the replay hook's attachment and exit. Their transcripts are absent on
  this node, so no observation decides it and it is not a fact-question. Options: (a) close every silent
  exit the code has (S5) and record each later miss by session (S6), so the next one names its cause;
  (b) wait for a measured miss before changing the hook. (b) leaves the HIGH gap open with no record to
  measure from. Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — What cap holds the card?** (a) The smaller of `CARD_CAP_BYTES` and a `reattach-cap-bytes` row in
  the harness's capability table, its first value the documented figure; (b) `CARD_CAP_BYTES` alone.
  (b) is the byte literal the clause replaces. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
  Amended 2026-12-06 (F7): the row's first value is `unmeasured`, not the documented figure, which the
  built table refuses.
- **F5 — Which principle does `runtime session-binding fixtures` enforce?** No v2 `[enforcement]` row
  names `cl-dClosedLoop-0290`, so the tag cannot be read off the clause. Options: (a) `principle.p22`,
  position derived and a build's saved card picked up by any session, which a binding on every source
  and a card never silently undelivered are; (b) `principle.p27`, load within a declared budget, which
  only the card cap (S10) is. (b) covers one case of nine, (a) what the leg checks across them.
  Recommendation: (a). RESOLVED (owner, 2026-10-29): (a) `principle.p22`.
- **F6 — How does the keep-list reach root `CLAUDE.md`?** `write_pointer_or_copy` writes the claude
  alias as import lines alone. Options: (a) extend it as S9 states; (b) a unit slot in the charter
  template, reached through the import, F2's unverified option. Recommendation: (a); (b) changes a
  governance carrier, which M3's veto 2 bars. RESOLVED (agent, 2026-12-06, delegated): (a), by the
  build method's fork rule (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`)
  and the brief 2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F7 — What is `reattach-cap-bytes`'s first value?** Options: (a) `unmeasured`, the cap reading
  `CARD_CAP_BYTES` alone until the conformance fixture measures it; (b) the documented 20000, dated and
  versioned as if measured. Recommendation: (a); (b) is a row the built table refuses (§4 Evidence),
  which M3's veto 1 discards. RESOLVED (agent, 2026-12-06, delegated): (a), by the build method's
  fork rule (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the
  brief 2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief; F4 is amended.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F8 — How does S9's row land under `owner-command-agents-propose`?** `run_write` refuses an agent and
  prints a proposal. Options: (a) file it through `unattended.sh --propose dWellOiledMachine`, quoting the
  `apply with:` line `instructions_edit.py propose add` prints, the owner applying it at a terminal; (b)
  write the row by hand, as units 2 and 964 to 967 did; (c) split S9 into a deferred unit. (b) routes
  around a tool's refusal and changes a governance carrier, M3's veto 2; (c) defers a unit, which the
  run's mandate refuses. Recommendation: (a). RESOLVED (agent, 2026-12-07, delegated): (a), by
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` and the brief
  2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback-brief.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-64, TOOL-dWellOiledMachine-70, TOOL-dWellOiledMachine-73, TOOL-dWellOiledMachine-77, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · §2 S11, §4 Inventory and Files touched, §6 AC10, §8 F5 · the leg is declared
  once with `enforces` (F5, open) and the manifest rendered from it, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 41.
- rev-5 · 2026-10-29 · §2 S11 · §6 AC10 · §8 F5 · F5 resolved by the owner to (a), `principle.p22`, by the brief
  `prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md`; the tag is written into the
  leg's `[[gate_leg]]` row and AC10.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-06 · §2 S1 to S3, S5, S7 to S11 · §3 · §3 Edges · §4 Evidence, Inventory, Files
  touched · §5 · §6 fixture, AC2, AC3, AC6 to AC8, AC10 · §7 · §8 F2, F4, F6, F7
  · §10 · aligned with the base units 10, 14 and 16 built, whose edges read built: a pack's
  interpreter is `node` or `bash` alone, so both packs run a bash shim, carry the built pack fields and
  gain loop stage rows, and the dispatcher now reads a pack's exit; the table refuses a documented row,
  so `reattach-cap-bytes` joins `CAPABILITY_NAMES` seeded `unmeasured` (F7, F4 amended); S8 calls
  `write_journal_line` and AC6 reads the real journal; S7 and S10 seam into the built
  `resolve_build_card` and card door; S9 extends the entry-files pointer writer, which renders no unit
  (F6, F2 amended); S11 uses `leg_factory.py`, now in the tree; Files touched names the shim, stage
  rows, help page, renders and index files; §7 is re-derived by `--legs-for`; every bare line citation
  is re-cited by symbol or blob-pinned line; by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.
- rev-8 · 2026-12-07 · §2 S9 · §4 Inventory, Files touched · §5 · §6 AC7 · §7 · §8 F8 · S9's row filed as
  a proposal (F8), its tag valid, its renderer functions named; by the brief
  2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback-brief.
- rev-9 · 2026-12-07 · §2 S9 · §4 Files touched · §6 AC7 · §7 · the leg S11 creates named on the leg line,
  with `straggler-guard arms`, `govkit selftest` and `govkit refusal join`, whose guards the new paths trip;
  Files touched declares the five paths the commit hooks required, each with its reason; S9 and AC7 leave
  out of the pointer's section the units a slot reaches only through `reader.every`, as the saved pass
  built it; by the brief 2026-12-07-prompt-TOOL-dWellOiledMachine-12-handback2-brief.

## 10. Reuse audit

The seams extended are the kickoff kit's card writer, door and replay (`write_card`,
`write_session_card`, `print_replay`, `read_session_id` and `CARD_CAP_BYTES`, each cited in §2) and its
replay fragment, `resolve_build_card`, unit 16's `write_journal_line`, unit 14's table, unit 10's pack
contract with `tools/roles/return-check.sh` as the shim's pattern, and `render_unit_slots`. No
existing seam fits the binding record itself: `python
tools/codebase-map/reuse_lookup.py "write a session binding file at every session start source and
flush before compaction"` ranked `write`, `write_text`, `extract_session` and `write_record` by name
stem, and none writes a per-session record under the common dir or locks one. Scout B proposed the
home `<git-common-dir>/gov/bindings/<sid>.md`; this spec spells I17's `gov/session-bindings/`, the
brief's, which keeps the act refs' `bindings` name apart.

Recall terms used: `python tools/memory-recall/query.py "what does the session start hook deliver at
resume and compaction" --terms "orientation card replay resume compact SessionStart session binding
PreCompact keep-list re-attachment cap"`
