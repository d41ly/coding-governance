# TOOL-dWellOiledMachine-58 — the record door: every coordination write bound to its writer's session binding, and the two closing items it admits

**Status:** CLOSED · rev-10 · 2026-12-08 · node a · Tier-2 · base 0689e7fa · streams tooling · order 26 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0505@d65ddfae whole
**Carries:** node:item.life.unlease
**Carries:** node:item.life.quiesce
**Carries:** node:record-kind.quiesce

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-58-deviation-581.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-58-deviation-581.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-58-deviation-582.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-58-deviation-582.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-58-deviation-583.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-58-deviation-583.md) | deviation | — |
| [2026-11-02-build-TOOL-dWellOiledMachine-58-deviation-584.md](../build/2026-11-02-build-TOOL-dWellOiledMachine-58-deviation-584.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-58-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-58-acceptance-ledger.md) | journal | — |
| [2026-12-08-build-TOOL-dWellOiledMachine-58-red-fix-49.md](../build/2026-12-08-build-TOOL-dWellOiledMachine-58-red-fix-49.md) | red-fix | — |
| [2026-12-08-build-TOOL-dWellOiledMachine-58-red-fix-50.md](../build/2026-12-08-build-TOOL-dWellOiledMachine-58-red-fix-50.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1515.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1515.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1516.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1516.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1517.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1517.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1518.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1518.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1519.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1519.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1657.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-58-deviation-1657.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-11-02-prompt-TOOL-dWellOiledMachine-58-1-spec-writer.md](../prompts/2026-11-02-prompt-TOOL-dWellOiledMachine-58-1-spec-writer.md) | journal | — |
| [2026-11-02-prompt-TOOL-dWellOiledMachine-58-owner-fork.md](../prompts/2026-11-02-prompt-TOOL-dWellOiledMachine-58-owner-fork.md) | research | TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-41 |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-2-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-2-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-5-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-5-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-6-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-6-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-7-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-7-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dWellOiledMachine-58-second-handback-brief.md](../prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-second-handback-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Only run claims are identity-checked today (`tools/unattended/unattended.sh#check_claim_writable`), so
a session can post into another session's mail ref, tombstone a lease it does not hold, or delete
another build's mailbox. This unit puts the memory plan's `[doors]` door in front of every
coordination write the `gov` verbs make, today `unattended.sh`'s `--lease`, `--mail` and `--request`,
binding each to the writer's session binding (layer-runtime `[act]`); ships the two closing items it
admits, `life.quiesce` and `life.unlease`; and states its limit: a process outside the door that
holds push rights to the remote is not stopped, since under Codex the git boundary is the floor (the
owner's FK-5-3, the whole-design audit's A2-F10).

## 2. Scope (IN)

- **S1** — The door (I32), `check_writer_binding(ref, expected, src, binding, verb)` in
  `tools/memory-tree/gov_record.py` (TOOL-dTotalRecall-2 S1's record door), reached as
  `gov_record.py door <ref> <expected sha or empty> <src or empty>`. The writer is
  `CLAUDE_CODE_SESSION_ID`, its binding the I17 record `<git-common-dir>/gov/session-bindings/<session id>.md`
  (TOOL-dWellOiledMachine-12 S1) read through `session_binding.py read <session id>` (its S2), a
  subprocess resolved by `resolve_kit_dir` since a kit imports no sibling kit (TOOL-dGroundRules-1 §4);
  the verb is `GOV_DOOR_VERB`, set by each coordination verb before it writes. It judges each
  first-parent commit of `<expected>..<src>`. No session or no binding is refused. Exit 0 admitted, 1
  refused printing `door — refused · <ref> · <reason>`, 2 when git cannot say what the write is.
  Observed by AC1 to AC5.
- **S2** — The seam: `write_gov_ref` (TOOL-dPlacedRequest-11 S1) runs
  `"${GOVREF_DOOR[@]}" <ref> <expected> <src>` before its push for a ref under `refs/gov/leases/`,
  `refs/gov/mail/`, `refs/gov/requests/` or `refs/gov/runs/`; a door exit 1 or 2 returns 2 with
  `GOVREF_WHY` the door's line, pushing nothing. `tools/unattended/unattended.sh` sets `GOVREF_DOOR`
  once through `resolve_kit_dir "$py" memory-tree gov_record.py "$KIT_DIR"`
  (`tools/unattended/lib-unattended.sh#resolve_kit_dir`); an empty one refuses every coordination
  write `door — not wired`. The block stays byte-identical in its five copies
  (`git grep -l ">>> gov_ref_sh" -- tools`, PINNED 2026-12-08): `tools/lib/gov-ref.sh`,
  `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`, `tools/memory-tree/gov-claim.sh`
  and `tools/runtime/bindings.sh`, the last three writing outside the namespaces. The canonical block's
  two arms in `tools/lib/resolve-python.test.sh` set the stub `GOVREF_DOOR=(true)`,
  grading the writer. The lander's atomic push in `tools/push-main.sh` and the commit queue's `run_build_push` in `tools/runtime/commit_queue.py`
  (TOOL-dWellOiledMachine-60 S3, S7), which push coordination refs outside `write_gov_ref`, run the
  same door on each lease or mail refspec first; a refusal pushes nothing. Observed by AC1, AC7, AC9.
- **S3** — The write rule: a mail write to `refs/gov/mail/<slug>/<fleet tag>/<segment>` is admitted
  only when `<fleet tag>` is the binding's `node`, `<segment>` is `derive_ref_segment` of the binding's
  `session` (TOOL-dPlacedRequest-12 S1), and the message's `from-tag` and `from-session` keys
  (KICK-dKeptSession-5 S4) name the same; a lease or request write only when the record's `session`
  and `fleet-tag` keys (TOOL-dPlacedRequest-1 S2) name the writer, a run claim's `session` copied from
  its run-state file included (§8 F9). A ref path or sender naming another session, act or fleet tag
  is refused `cross-session`. Observed by AC1.
- **S4** — The tombstone rule: a lease record whose `status` is `landed` or `withdrawn` is admitted
  only when (a) the tip read names the writer, its holder; (b) `GOV_DOOR_VERB` is `lease.take-over`;
  or (c) `GOV_DOOR_VERB` is one of `DOOR_CLOSING_VERBS` and the writer holds the build lease
  `refs/gov/leases/<slug>/build` live, read through `tools/loop/placement.py#read_lease_class` over
  `--lease status build <slug>` (TOOL-dPlacedRequest-34 S22, §8 F5) as `free`, `mine` or the fact that
  fails, as `tools/memory-tree/build_records.py#read_mint_authority` reads it, and, for a unit lease
  whose tip names another holder, the build's newest `quiesce` record (S8) names that ref `ack` or
  `ceiling`. Any other tombstone is refused `forged-tombstone`. Observed by AC2, AC6.
- **S5** — The prune rule, for an empty `<src>`: pruning a ref under the build's own
  `refs/gov/mail/<slug>/` is admitted only when `GOV_DOOR_VERB` is one of `DOOR_CLOSING_VERBS`, every
  message id on it has a `mailbox-message` record under `memory/builds/<slug>/` (KICK-dKeptSession-5
  S12), so the copy came first, and the writer holds that build's lease, read as S4 (c) reads it,
  which a session that took the lease over through the take-over verb does, or acts as the owner's
  guarded command: an I17 binding whose `owner` is `yes` with the door's stderr a terminal, the owner
  proof `.githooks/pre-commit@4c400fff:295` reads. Pruning any other `refs/gov/mail/` ref, a build or
  unit lease, or a request is refused; TOOL-dPlacedRequest-16 S7's `lease.prune` of a terminal
  `refs/gov/leases/run/` ref is admitted as that unit states it. Observed by AC3, AC4, AC5.
- **S6** — The closing verbs, `DOOR_CLOSING_VERBS = ("life.unlease",)` in `gov_record.py`, which
  dShippedRelease's `deploy.unlease` and dTendedCadence's prune each join in their own unit; a landing
  ends at the lander until then. A name outside the tuple is no closing verb. Observed by AC4.
- **S7** — `life.quiesce`, the verb `unattended.sh --quiesce <slug> [--request <id>]`, refused unless
  the writer holds the build lease, its class `mine` under `read_claims`' `lease` mode
  (TOOL-dPlacedRequest-1 S6) inside the lease reader's own kit, or acts as the owner's guarded command.
  It holds a run-state file's run through `tools/unattended/unattended.sh#run_hold` under
  `host-owner-action`. For each unit lease held by another session or node it posts once a `question`
  with subject `quiesce <ref>` to `unit:<id>` (KICK-dKeptSession-5 S5, KICK-dKeptSession-28's recipient), then judges each: `ack` when
  an `ack` answers that post, `ceiling` when `check_deadline_passed` (TOOL-dPlacedRequest-17 S4) reads
  the post older than `runtime.act-ceiling` hours (`policy-shim.sh get runtime.act-ceiling`), `waiting`
  otherwise. It is re-runnable: `quiesce — waiting · <n> unit lease(s)`, exit 3, while any waits; then
  it writes the S8 record and prints `quiesce — done · <slug>`, exit 0. Observed by AC6.
- **S8** — The record kind `quiesce`, typed. Its `[[record-kind]]` row in
  `tools/memory-tree/record-kinds.toml` (TOOL-dTotalRecall-1's registry), written through
  `record_kinds.py new` (its S9), carries `tag = "record.quiesce"`, `layer = "layer.runtime"`, `home =
  "memory/builds/*/build/*-quiesce-*.md"`, `id-rule = "<date>-build-<unit id>-quiesce-<n>.md"`,
  `lifecycle = "append-only"`, `readers = []` with `readers-none = "read by the door's S4 rule, never
  handed to a work order"`, a `purpose`, `writer = "gov_record.py new quiesce"` and schema `fields`
  `Build`, `Request`, `Unit-leases` (one `<ref> ack <message id>` or `<ref> ceiling <utc>` per held
  unit lease, or `none`) and `Ceiling-hours` (TOOL-dTotalRecall-1 §4, -18 S1). In the same pass
  `quiesce` joins `TYPED_RECORD_KINDS` (`tools/memory-tree/tree_lib.py`), the factory's per-kind table
  (`tools/memory-tree/build_records.py`) and HYGIENE's closed `<kind>` list, so its Serves line binds
  (PLAY-dOrderedCharter-42 S1, S2, S5). `<unit id>` is
  the build's anchor, TOOL-dDeclaredLoop-3 §8 F2's rule, and `--caused-by` the same id, the kind being
  no root (TOOL-dTotalRecall-19 S3). Observed by AC6.
- **S9** — `life.unlease`, the verb `unattended.sh --unlease <slug>`, every write under
  `GOV_DOOR_VERB=life.unlease`, in this order: refused unless the writer holds the build lease, read
  as S7 reads it, or acts as the owner's guarded command; a build whose build lease is a `landed`
  tombstone prints `unlease — <slug> · landed: its close ends at the lander until deploy.unlease lands`,
  exit 0; each unit lease written `withdrawn` through S12 (§8 F8); each message under
  `refs/gov/mail/<slug>/` (`read_mailbox`, KICK-dKeptSession-5 S6) lacking a `mailbox-message` record
  given one by `loop_transition.py mail-records --build=<slug>`, run by
  `tools/unattended/unattended.sh#run_loop_verb`, writing through
  `tools/loop/loop_transition.py#write_mail_records` one record, `state` `undisposed`, per row
  `read_mail_rows` returns whose id no record of the build carries (§8 F6); only
  then each ref pruned through `remove_gov_ref <ref> <tip read>` (`tools/lib/gov-ref.sh#remove_gov_ref`),
  a missing ref counting as done; then the build lease written through `--lease release build <slug>
  --as withdrawn`. It prints `unlease — <slug> · <n> unit lease(s) · <m> mail ref(s) · build lease
  withdrawn`. Observed by AC4, AC6.
- **S10** — The fixture, `tools/memory-tree/door_fixture.py`: a bare remote and two clones under
  `%TEMP%`, I17 bindings for `s1` on fleet tag `a` and `s2` on `b`, the unattended kit resolved through
  `resolve_kit_dir`, and `--case <name>` running one case, printing its last line and exit
  code. An in-process case runs in a bash shell the fixture writes, which sources the driver and runs
  `( load_driver_conf && main <argv> )` as `tools/unattended/unattended.test.sh`'s THE IN-PROCESS
  HARNESS does, and after `load_driver_conf` overrides `derive_mail_ref` (AC1), sets `GOVREF_DOOR=()`
  (AC7), or calls `write_lease_tombstone` or `remove_gov_ref`, the `GOVREF_` names set as
  `write_mail_ref` sets them, under the case's `GOV_DOOR_VERB`, printing its line or the `GOVREF_WHY`
  it leaves. A plant lives in that shell only; no kit file is edited. Observed by AC1 to AC7, AC9.
- **S11** — The limit, stated where a reader meets it: the door's docstring, the verbs guide's door
  section in `tools/unattended/VERBS.template.md` (rendered to `memory/guides/UNATTENDED-VERBS.md`) and
  `help/runtime.md`, each saying a process outside the door that holds push rights to the remote is not
  stopped. The guide also gains `--quiesce`, `--unlease`, `GOV_DOOR_VERB` and the door's refusal
  reasons. Observed by AC8.
- **S12** — The close writer, `write_lease_tombstone <slug> <unit id>` in
  `tools/unattended/unattended.sh`, in `write_lease_offer`'s shape: `read_claims quiet`, a read that
  does not answer printing `lease not written — <why>`, exit 2, nothing queued; then
  `check_claim_writable <tail> lease <fleet tag> <session> release`. Its rc 0, and its rc 1 with
  `CW_CAUSE` `live-holder`, write the record `withdrawn` through `write_claim`, `CW_ACT` `write`,
  `WL_QUEUE` empty, the WL_ names as `run_lease_verb` sets them; another refusal prints `lease refused
  — <cause> · <tail>`, exit 1; rc 3 prints `lease — none · <tail>`, exit 0. A write prints `lease —
  <tail> · released withdrawn · epoch <n>`, exit 0, or `lease not written — <WC_WHY>`, exit 2. It
  neither sets nor reads `GOV_DOOR_VERB`, and only `--unlease` calls it, so S4 is its one gate over
  another session's lease. Observed by AC2, AC6.

## 3. Non-goals (OUT)

- No signed coordination commits: FK-5-3's option B, rejected by the owner for its key management on
  every node.
- No secret scan at the door: TOOL-dWellOiledMachine-57 adds the token-shape arm to this door.
- No `deploy.unlease` and no Maintain's prune: dShippedRelease's and dTendedCadence's, each adding its
  name to `DOOR_CLOSING_VERBS`.
- No lifecycle request, pause wait, snapshot or terminal transition: `life.request`, `life.snapshot`
  and `life.close` are TOOL-dWellOiledMachine-3's, which calls `--quiesce` and `--unlease`.
- No workspace reaping: S9's tombstones leave the build's workspaces unleased, and
  TOOL-dWellOiledMachine-11's sweep reaps an unleased workspace the supervisor allocated.
- No change to `check_claim_writable`'s table: the door is a second, independent check in front of the
  push, and S12 reads the table unchanged (§8 F8).
- No act binding read: the door compares a write with the session binding; acts are bound at the
  dispatcher by TOOL-dWellOiledMachine-7.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-12` — `session-bindings`, the I17 record whose `session`, `node` and `owner` fields every door verdict compares a write with
- **consumes-from** `TOOL-dWellOiledMachine-60` — `check_writer_binding`, which the landing's notice chain and lease beat pass in the lander's atomic push and the commit queue's fenced push, outside `write_gov_ref`
- **hands-off** `TOOL-dWellOiledMachine-57` — `check_writer_binding`, the door that unit adds its token-shape refusal and its request-record proof to
- **hands-off** `TOOL-dWellOiledMachine-3` — `check_writer_binding` and the `--quiesce` and `--unlease` verbs, which that unit's withdraw and supersede call and whose tombstones and mailbox close the door admits
- **hands-off** `TOOL-dWellOiledMachine-41` — `check_writer_binding`, through which that unit's offers and holder writes on a unit lease pass
- **consumes-from** external — TOOL-dTotalRecall-2's `gov_record.py` and §8 F6's holder read, `read_lease_class` over `--lease status`, TOOL-dTotalRecall-1's `record-kinds.toml` and PLAY-dOrderedCharter-42's typed join, the door, registry and kind list this unit grows
- **consumes-from** external — TOOL-dPlacedRequest-11's `write_gov_ref`, -12's `derive_ref_segment`, -1's lease record and `--lease` verb, -16's tombstone and `--as withdrawn`, -17's `check_deadline_passed`
- **consumes-from** external — KICK-dKeptSession-5's `read_mailbox`, `--mail post`, `--mail ack` and `mailbox-message` kind, and KICK-dKeptSession-28's `unit:` recipient
- **hands-off** external — dShippedRelease's `deploy.unlease` and dTendedCadence's Maintain's prune, each joining `DOOR_CLOSING_VERBS`
- **hands-off** `TOOL-dWellOiledMachine-63` — `check_writer_binding` and its verdict table, which that unit gives a node writer for the sessionless tick and supervisor (finding 1)
- **hands-off** `TOOL-dWellOiledMachine-79` — the door's namespaces and rules (finding 67), which the spec audit's minors batch repairs
- **hands-off** `TOOL-dWellOiledMachine-84` — `write_gov_ref`'s namespace list and `check_writer_binding`, which gain the exact-entry kind for `refs/gov/attendance` (finding 39)
- **hands-off** `TOOL-dWellOiledMachine-90` — `door_fixture.py`'s binding and token cases, its resolver for bash, and the door's reading of a scan exit 2 (findings 6, 24, 66)

## 4. Design

### Evidence

- No coordination write passes a door: `git grep -n "gov_record" -- tools` finds nothing, and
  `tools/unattended/unattended.sh#write_claim` is checked only by `check_claim_writable`, keyed on
  `CLAUDE_CODE_SESSION_ID`. Every mail, lease and request write ends in `write_gov_ref`
  (KICK-dKeptSession-5 S11 marks the hand-over at `write_mail_ref`), so one call there binds them all.
- `tools/unattended/unattended.sh#run_lease_verb` calls `check_claim_writable` first, so a release
  over another session's lease is refused `live-holder` before the door (§8 F8).
- `tools/unattended/unattended.sh#write_mail_post` takes its ref from `derive_mail_ref` over
  `CLAUDE_CODE_SESSION_ID`, the door's writer, so a cross-session post needs a plant; a sourced driver
  defines every function and returns (`tools/unattended/unattended.sh`, THE ENTRY).
- The unattended kit requires memory-tree (`tools/unattended/kit.toml`, `requires`).
- The memory plan's `[doors]` names the door's writes
  (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-memory-plan.md`); flow-steps'
  `[lifecycle]` rows and `[rules]` "Closing a mailbox" name the closing items
  (`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md`).

### The verdict

S3, S4 and S5 are the door's whole table. The op, a write, a tombstone or a delete (an empty `<src>`),
is read off the commit `<src>` names through `git cat-file commit` and judged against the tip read
`<expected>`; a delete they do not admit is refused. Each refusal names one reason word:
`no-session`, `no-binding`, `cross-session`, `forged-tombstone`, `not-closing-verb`, `not-copied`,
`not-holder`, `delete-refused`.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_writer_binding` | Python function | `check`, OK |
| `write_lease_tombstone` | shell function | `write`, OK |
| `door` | `gov_record.py` verb | none |
| `DOOR_CLOSING_VERBS` | constant, one name | none |
| `GOVREF_DOOR` | shell array, the door's argv | none |
| `GOV_DOOR_VERB` | environment variable each verb sets | none |
| `--quiesce`, `--unlease` | `unattended.sh` verbs | none |
| `mail-records` | `loop_transition.py` verb | none |
| `quiesce` | record kind | none |
| `door_fixture.py` | fixture script | none |

### Files touched (estimate)

- `tools/memory-tree/gov_record.py` (S1, S6), `tools/memory-tree/door_fixture.py` (S10)
- `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/tree_lib.py`, `tools/memory-tree/build_records.py`
  and `tools/memory-tree/HYGIENE.template.md`, rendered to `memory/HYGIENE.md`: `quiesce` typed (S8)
- `tools/loop/loop_transition.py`: the `mail-records` verb (§8 F6), and `read_dependents`'s
  `render_edges` call given the `relations` and `relation_types` keys TOOL-dTotalRecall-6 made it read
- `tools/runtime/README.md`: the `run_build_push` paragraph, given TOOL-dWellOiledMachine-60's `build`
  argument
- `tools/lib/gov-ref.sh`: the door call in `write_gov_ref`, copied byte-identical into
  `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`, `tools/memory-tree/gov-claim.sh` and
  `tools/runtime/bindings.sh`
- `tools/lib/resolve-python.test.sh`: the canonical arms' stub door (S2)
- each suite §8 F7 finds, planting its writer's binding: `tools/push-main.test.sh`;
  `tools/runtime/selftest.py`, `#test_build_push` and `#test_queue_fence`; and the waived
  `tools/unattended/unattended.test.sh` and `tools/unattended/resume-tick.test.sh`, whose sessionless
  arm GH11 stays refused `no-session` until TOOL-dWellOiledMachine-63
- `tools/unattended/unattended.sh`: S2, S7, S9, S12, `GOV_DOOR_VERB` per verb, `KIT_UNATTENDED_VERSION`
- `tools/push-main.sh` and `tools/runtime/commit_queue.py`: the door on each coordination refspec
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`, and
  `help/runtime.md`, created if no earlier unit made it (S11)
- `memory/map/generated/symbols.json`, `memory/map/generated/inventories.json` and `memory/map/generated/MAP.md`:
  re-rendered by `gen_map.py --write` when a symbol moves

## 5. Production-readiness checklist

- security — deny by default: no door, session or binding refuses; the owner path needs the owner
  binding and a terminal; the limit is stated in three places (S11).
- perf / scale — one Python spawn and one `git cat-file` per coordination write.
- error / empty / loading states — a git failure in the door exits 2, the write not completed.
- observability — one `door — refused` line with one reason word, carried in `GOVREF_WHY`.
- risks — a holder whose binding is missing is refused until TOOL-dWellOiledMachine-12 binds it.
- testing — the fixture cases under AC1 to AC7 and the arm in §7.
- migration — none: no record moves; a Workflow child's due holder write is refused (§8 F9).
- user docs — the verbs guide's door section and `help/runtime.md`.

## 6. Acceptance criteria

Each case runs `python door_fixture.py --case <name>`, driving the coordination verbs in the
fixture's clones, never `gov_record.py door` itself; an in-process case runs S10's plant.

- **AC1** — When `--case cross-session-mail` runs `--mail post fx` in-process as session `s2`, with
  `derive_mail_ref` overridden to print `s1`'s ref, the verb exits 2 printing `door — refused ·
  refs/gov/mail/fx/a/s1 · cross-session` and the remote's ref is unchanged; `--case own-mail` posts as
  `s1` to its own ref and exits 0.
  Red when: the planted post reaches the remote with the door call removed.
- **AC2** — When `--case foreign-release` runs `--lease release unit fx TOOL-fx-1 --as withdrawn` as
  `s2` on a unit lease `s1` holds, it exits 1 printing `lease refused — live-holder ·
  fx/unit/TOOL-fx-1` and the lease stays `live`; when `--case forged-tombstone` calls
  `write_lease_tombstone fx TOOL-fx-1` in-process as `s2` under `GOV_DOOR_VERB=lease.release`, no
  take-over and no closing verb, it exits 2 printing `door — refused · refs/gov/leases/fx/unit/TOOL-fx-1
  · forged-tombstone` and the lease stays `live`; `--case holder-tombstone` run as `s1` writes it.
  Red when: the forged tombstone lands, as `forged-tombstone` with the door call removed shows.
- **AC3** — When `--case prune-no-lease` runs `--unlease fx` as a session holding no lease of `fx`,
  it exits 2 printing `not-holder` and every `refs/gov/mail/fx/` ref stays; in-process, with each
  message on `refs/gov/mail/fx/a/s1` given its record, that session's `remove_gov_ref` of the ref
  under `GOV_DOOR_VERB=life.unlease` exits 2 printing `door — refused · refs/gov/mail/fx/a/s1 ·
  not-holder` and the ref stays.
  Red when: the in-process delete lands with the door call removed.
- **AC4** — When `--case closing-build` runs `--unlease fx` as the build lease's holder over a build
  holding `s2`'s mail ref `refs/gov/mail/fx/b/s2`, every message gains a `mailbox-message` record
  before the ref is deleted, each one no transition disposed reading `State` `undisposed`, and the run
  prints `build lease withdrawn`; `--verb deploy.unlease` runs in-process, the records written, the
  holder's `remove_gov_ref` of that ref under that verb, which exits 2 printing `not-closing-verb`, and
  `--closing deploy.unlease` adds the name to the fixture's `DOOR_CLOSING_VERBS`, the call then
  deleting the ref.
  Red when: a ref is deleted before its messages are copied, an undisposed message's record reads
  another `State`, or a name outside the tuple closes it.
- **AC5** — When `--case other-mailbox` runs in-process, as `fx`'s holder under
  `GOV_DOOR_VERB=life.unlease`, `remove_gov_ref` of `refs/gov/mail/fy/a/s1`, it exits 2 printing
  `delete-refused` and `fy`'s ref is unchanged.
  Red when: `fy`'s ref is deleted with the door call removed.
- **AC6** — When `--case quiesce-ceiling` runs `--quiesce fx` over a unit lease held on fleet tag `b`
  with `runtime.act-ceiling` planted at `0.001`, the first run exits 3 printing `quiesce — waiting · 1
  unit lease(s)`, a run past the ceiling writes a `quiesce` record whose `Unit-leases` line names
  `ceiling`, and `--unlease fx` then writes that unit lease `withdrawn`; with no `quiesce` record,
  `--unlease fx` refuses it, printing `door — refused · refs/gov/leases/fx/unit/TOOL-fx-1 ·
  forged-tombstone`.
  Red when: a unit lease held on another node is tombstoned with no `quiesce` record, as the door call
  removed shows, or a quiesce that never reached the ceiling records one.
- **AC7** — When `--case unwired` runs `--mail post fx` in-process with `GOVREF_DOOR=()`, it exits 2
  printing `door — not wired`; and `grep -c "GOVREF_DOOR"` over the `gov_ref_sh` block of each of the
  five copies S2 names prints the same count.
  Red when: a coordination write is pushed with no door, or one copy of the block differs.
- **AC8** — When `grep -n "push rights" runtime.md tools/unattended/VERBS.template.md` runs over the
  help page and the guide, each file names the limit, and the guide names `--quiesce`, `--unlease`,
  `GOV_DOOR_VERB` and the eight reason words.
  Red when: either file omits the limit or the guide omits a verb or a reason.
- **AC9** — When `--case fenced-push-forged` runs the commit queue's `run_build_push` as `s1` with its
  lease beat planted to name session `s2`, the push exits non-zero printing `door — refused ·
  refs/gov/leases/fx/build · cross-session`, and the remote's branch and lease are both unchanged.
  Red when: the forged beat lands with `run_build_push`'s door call removed.

## 7. Gates

`unattended kit gate` · `push-main self-test` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test` · `policy fixtures` · `kit/dogfood doc parity` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `runtime selftest` · `runtime bindings fixtures` · `commit-keys selftest` · `runtime points registry` · `runtime workspace fixtures`

The unattended kit's self-test suites are waived for this build's landing (README rule 8); the
fixture is this unit's own observation and the arm below its home.

New arm: tools/memory-tree/door_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC9 · each planted case staged against `write_gov_ref` with its door call removed · none

## 8. Open questions

- **F1 — Where does the door sit?** (a) Inside `write_gov_ref`, before its push, for the coordination
  namespaces; (b) one call per verb, which a verb can forget; (c) the pre-push hook, which cannot read
  the binding and `--no-verify` skips. Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — How does the door know the verb?** (a) `GOV_DOOR_VERB`, set by each verb before it writes,
  no value admitting no closing path; (b) the door reading its parent process, platform-specific.
  Rung 3. The variable is forgeable, the stated limit's class.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — What marks an undisposed message in the build folder?** (a) A `mailbox-message` record for
  every message no transition's disposal recorded; (b) a new `Disposed` field on KICK-dKeptSession-5
  S12's kind, a parent change. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none ·
  relaxes: none
- **F4 — What does `life.quiesce` post to a unit holder?** (a) A `question` with subject
  `quiesce <ref>`, answered by `--mail ack`; (b) a new `quiesce` mail kind, widening
  KICK-dKeptSession-5 S3's closed set, a parent change. Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none

- **F5 — Through which surface does the door read the build lease's holder?** `--claims` prints no
  session; TOOL-dTotalRecall-2 §8 F6 asks for a read-only holder verb over `read_claims` (its (a)),
  rejecting a door that parses the lease commit's `session:` key. RESOLVED (owner, 2026-11-02):
  TOOL-dTotalRecall-2 §8 F6 (a), the holder verb; S4 (c) and S5 read the holder through it.
  The verb serving it is the landed `--lease status build <slug>` (TOOL-dPlacedRequest-34 S22), read
  through `tools/loop/placement.py#read_lease_class`: TOOL-dTotalRecall-2 §8 F6 was re-decided to (b)
  on 2026-11-22 with no ask filed.
- **F6 — Which writer gives an undisposed message its `mailbox-message` record, and where is the mark
  carried?** This names F3. (a) A `mail-records` verb on `loop_transition.py` over
  `write_mail_records`, run through `run_loop_verb`, the mark in `State`; (b) an ask for a `new` door,
  S9 held until it lands; (c) S9 writing the files itself. RESOLVED (agent, 2026-12-04, delegated): (a),
  rung 3. Probe: `grep -rn mailbox-message tools/`, each hit read: the kind's one writer is
  `tools/loop/loop_transition.py#write_mail_records`, with no verb and no `new` door
  (`tools/memory-tree/build_records.py#DOORS`); it heads each record itself, and `State` has no closed
  set. (b) leaves S9 unbuilt (veto 1); (c) is a second writer of a one-writer kind. widens: none ·
  relaxes: none
- **F7 — How does a fixture's coordination write pass the door?** Probe:
  `git grep -lE 'RUN_CLAIMS="?on|write_gov_ref|run_build_push' -- '*.test.sh' '*selftest.py' '*.fixture.sh'`,
  each hit read: 8 (PINNED 2026-12-08), five writing through the door (§4) and three outside it.
  (a) Each fixture plants its writer's binding through `tools/runtime/session_binding.py`'s `bind` and
  `set`, as `tools/push-main.test.sh` does; (b) one admitted fixture path, a door any process opens,
  veto 3 of `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`.
  RESOLVED (agent, 2026-12-08, delegated): (a). widens: none · relaxes: none
- **F8 — Through which route does S9 tombstone a unit lease another session holds?** Not
  `--lease release ... --as withdrawn`: `tools/unattended/unattended.sh#run_lease_verb` calls
  `check_claim_writable` first, which refuses it `live-holder` over `foreign-live` or `foreign-stale`,
  before the door. (a) A closing act in that table's `lease` column; (b) S12, a writer only `--unlease`
  calls, passing only the table's `live-holder` refusal on to the door. By
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, (a) changes the table
  §3 rules out (veto 1). (b) widens nothing S9 did not price: `--lease release` still refuses (AC2), and
  S12 called under a non-closing verb, or without the build lease and a `quiesce` record naming the
  ref, is refused `forged-tombstone` (AC2, AC6), so no non-closing writer tombstones a lease it does
  not hold. RESOLVED (agent, 2026-12-08, delegated): (b), the one survivor, by the brief
  2026-12-08-prompt-TOOL-dWellOiledMachine-58-second-handback-brief. widens: none · relaxes: none
  options: (b) · pick: (b) · admitted-by: principle.p18
- **F9 — Does S3 compare a run claim with its run-state session?** `write_claim`, handed a run-state
  file, copies its `session` (TOOL-aGraftedHelix-11, above `tools/unattended/unattended.sh#write_claim`),
  so a Workflow child's due holder write names the run's session. (a) S3 admits a run claim naming the
  run-state session; (b) S3 compares the writer alone, refusing it `cross-session`. (a) widens the write
  surface (veto 3): `RUN.md` is tracked, any writer can commit one, and the lease record publishes the
  `session` and `keepalive` a forger copies. (b) costs what the driver absorbs:
  `tools/unattended/unattended.sh#verb_dispatch` passes a holder write's exit 2,
  `tools/unattended/unattended.sh#write_claim_beat` skips it, and
  `tools/unattended/unattended.sh#verb_close` refuses check 109 until the
  run's session, or the one a `--resume` recorded, closes. RESOLVED (agent, 2026-12-08, delegated): (b),
  the one survivor, by the brief 2026-12-08-prompt-TOOL-dWellOiledMachine-58-second-handback-brief.
  widens: none · relaxes: none
  options: (b) · pick: (b) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-63, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-84, TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · §2 S4, S5, S7, S8, S9, §3 Edges, §4 Files touched, §8 F5 · the door's
  holder read routed to TOOL-dTotalRecall-2 §8 F6, then open, the verbs read `mine` in the lease reader's
  kit, and `quiesce` joined as a typed kind with its registry cells, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 153 and 154.
- rev-5 · 2026-11-02 · §2 S4 · §8 F5 · §9 rev-4 line · F5 resolved by the owner through
  TOOL-dTotalRecall-2 §8 F6 (a), the holder verb, by the brief `prompts/2026-11-02-prompt-TOOL-dWellOiledMachine-58-owner-fork.md`;
  S4 (c) and S5 read the holder through it, and the rev-4 line no longer reads F6 as awaited.
- rev-6 · 2026-12-03 · §2 S4, S9 · §3 Edges · §7 Gates · §8 F5, F6 · S4 (c) and S5 read the holder
  through `read_lease_class` over the landed `--lease status`, F5's owner resolution kept with a
  sentence naming that verb; question F6 (the `mailbox-message` writer and the mark's field, naming F3)
  added for the build run; eight legs join the leg line, tripped by `tools/memory-tree/tree_lib.py`,
  `memory/HYGIENE.md` and `tools/unattended/unattended.sh`, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 65, 66.
- rev-7 · 2026-12-04 · §2 S9 · §4 Inventory, Files touched · §6 AC4 · §8 F6 · F6 resolved (agent, delegated) to (a) on the probe of the `mailbox-message` writer: a `loop_transition.py mail-records` verb over `write_mail_records`, the mark in `State`, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-8 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-9 · 2026-12-08 · §1 · §2 S2, S5, S7, S9 · §4 · §6 AC7 · §7 · §8 F6, F7 · §10 · five block copies, the stub door, F7 and its suites, the prune through `remove_gov_ref`, symbol citations, by the brief 2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.
- rev-10 · 2026-12-08 · §1 · §2 · §3 · §4 · §5 · §6 AC1 to AC7 · §8 · §10 · S12 routes S9's unit tombstones (F8), AC2 split into a table case and a door case, S10 names the in-process plants, F9 holds a run claim to its writer, repetition cut, by the brief 2026-12-08-prompt-TOOL-dWellOiledMachine-58-second-handback-brief.

## 10. Reuse audit

The seams extended are the one compare-and-swap ref writer `write_gov_ref` (TOOL-dPlacedRequest-11 S1,
extracted from `tools/unattended/unattended.sh#write_claim`), which gains the door call, and the record
door `gov_record.py` (TOOL-dTotalRecall-2 S1), which gains the `door` verb; the closing items reuse
KICK-dKeptSession-5's mail verbs and record kind, `run_hold`, `--as withdrawn` (TOOL-dPlacedRequest-16
S2) and `write_lease_offer`'s shape. The probe `python tools/codebase-map/reuse_lookup.py "refuse a ref
write whose path names another session than the writer"` found no seam binding a write to a session. Scout C's row cites
`check_claim_writable`, which still holds (PINNED 2026-12-08).

Recall terms used: `python tools/memory-recall/query.py "which writer may write or delete a
coordination ref, a mail ref or a lease tombstone" --terms "record door coordination verbs writer
binding mail ref tombstone lease holder take-over unlease prune"`
