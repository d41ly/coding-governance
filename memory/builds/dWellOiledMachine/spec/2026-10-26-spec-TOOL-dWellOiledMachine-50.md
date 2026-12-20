# TOOL-dWellOiledMachine-50 — the wait graph across builds: built at half a wait's deadline, one owner item per cycle, and a parent ending incomplete releasing its dependents

**Status:** CLOSED · rev-5 · 2026-12-15 · node a · Tier-2 · base 0689e7fa · streams tooling · order 47 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0328@ff7cfaee whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-61 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-50-deviation-501.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-50-deviation-501.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-50-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-50-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1486.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1486.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1487.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1487.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1488.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-50-deviation-1488.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-50-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-50-1-spec-writer.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Two builds that wait on each other wait until both deadlines pass, and nothing names the cycle; a
dependent held on a parent that ends incomplete waits for ever (gap-rt-38, gap-flow-10). This unit
builds the wait graph across builds when any wait passes half its deadline, over parent holds,
interface waits, lease waits and open mailbox questions, raises one owner item naming every build of
each cycle, and releases the dependents of a parent that ended incomplete to
`deps.on-parent-withdrawn` (the stall-and-loop record's item 9, P39).

## 2. Scope (IN)

- **S1** — The trigger: `waits.py sweep` (TOOL-dWellOiledMachine-18 S3) ends by asking, for each
  `open` wait, `check_deadline_passed <wait ref> <declaration commit> <deadline-seconds / 2>`
  (TOOL-dPlacedRequest-17 S4); when any answers rc 0, it runs `derive_wait_graph(repo)` in
  `tools/runtime/wait_graph.py` once for that sweep, printing `graph — <n> build(s) · <m> edge(s) ·
  <k> cycle(s)`. With no wait past half, no graph is built. `python wait_graph.py show` builds and
  prints it on demand, one `edge — <waiter> → <awaited> · <source>` line per edge. Observed by AC1.
- **S2** — The edges, a waiter build to the build it waits on, from four sources: parent holds, each
  open build's README `parents:` front matter naming a parent whose state is not terminal, the
  `state` field of `python <prefix>/loop/position.py <parent> --json` (TOOL-dDeclaredLoop-7 S7), read
  from its transition record, run as a subprocess found through the inline `resolve_kit_dir`, since a
  kit imports no sibling kit, an exit 2 reading as that source unread; interface and lease waits, each
  `open` wait record whose `on` ref names another build, the slug the segment after the namespace in
  `refs/gov/leases/<slug>/`, `refs/gov/mail/<slug>/`, `refs/gov/life/<slug>`, `refs/gov/waits/<slug>/`
  or `refs/gov/builds/<slug>/`; and open mailbox questions, each `open` `question` row of `--mail read`
  (KICK-dKeptSession-5 S6, S8) from one build addressed to `build:<other>` or to a `unit:` id of
  another build (KICK-dKeptSession-28 S4). A source that cannot be read is named in the summary line
  and contributes no edge. Observed by AC1, AC2.
- **S3** — The cycles, `scan_cycles(edges, live)`: the hold-cycle walk of
  `tools/memory-tree/backlog.py:1271` (`_scan_cycles`), extracted at its second instance into
  `tools/lib/scan_cycles.py` between `# >>> scan_cycles_py` and `# <<< scan_cycles_py`, carried
  inline in `backlog.py` and `wait_graph.py` under a `scan_cycles_py` row of
  `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS`. Each cycle is reported once, rotated to its
  smallest member; `_scan_cycles` keeps its name and its terminal filter by passing the live set, so
  the backlog's verdicts do not move. Observed by AC2, AC5.
- **S4** — One owner item per cycle: `raise_owner_item("cycle", <smallest member>, ["replan:<slug>"
  for each member], "replan:<newest member>", key=<members joined by +>)`
  (TOOL-dWellOiledMachine-48 S1), its body line `cycle: <a> → <b> → <a>` naming every build, the
  newest member read from its README's `opened:` front matter. The key makes a cycle met again post
  nothing new; the kind `cycle` joins `OWNER_ITEM_KINDS`. Acting on the decision is the named build's
  own driver's. Observed by AC2, AC3.
- **S5** — A parent ending incomplete. For each parent-hold edge whose parent's S2 `state` is
  `incomplete` (TOOL-dDeclaredLoop-31) or `withdrawn`, the graph runs `python loop_parents.py route
  --build <dependent> --state <its state>` (TOOL-dDeclaredLoop-15 S6), whose answer reads
  `deps.on-parent-withdrawn`; a move answer is recorded on row P1 by running `python
  <prefix>/loop/loop_transition.py record --build <dependent> --from <its state> …` (TOOL-dDeclaredLoop-3
  S5) with the move the answer names, a subprocess found as `loop_parents.py` is, and an
  owner-item answer raises `raise_owner_item("owner-write", <dependent>, ["withdraw", "keep"],
  "keep", key=<parent>)`. `read_withdrawn_parents` (TOOL-dDeclaredLoop-15 S5) reads a parent whose
  last transition is `incomplete` as withdrawn, beside its stand-in. A dependent already moved off
  the parent's interface is skipped, so each dependent is released once per parent ending. Observed by
  AC4.
- **S6** — `help/runtime.md` gains a wait-graph section: the trigger, the four sources, one item per
  cycle, and the release to `deps.on-parent-withdrawn`. Observed by AC6.
- **S7** — The fixture, `tools/runtime/graph_fixture.py --case <name>`: a scratch repository with
  planted build folders and READMEs, a bare remote holding planted wait records, leases and mail, and
  `loop_parents.py`, `loop_transition.py` and `position.py` resolved through `resolve_kit_dir`. It
  prints the graph's lines, the owner items posted and the transitions written. Observed by AC1 to AC5.

## 3. Non-goals (OUT)

- No wait record and no sweep: TOOL-dWellOiledMachine-18's, which this unit's trigger rides.
- No route table: TOOL-dDeclaredLoop-15 S6's answer is taken as it prints it.
- No journal line: a node-tick sweep carries neither the `act` nor the `session` key
  TOOL-dWellOiledMachine-16 S3 requires; the owner item is the cycle's record.
- No cycle inside one build: TOOL-dTrueNorth-20's `scan_consumes_cycles`
  (`tools/unattended/lib-unattended.sh:399`) walks a build's own `consumes-from` edges, another
  relation, and stays as it is.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-18` — `wait —`, the open waits whose half-deadline triggers the graph and whose `on` refs are its interface and lease edges
- **consumes-from** `TOOL-dWellOiledMachine-48` — `raise_owner_item`, one per cycle and one per `withdraw-too` release
- **consumes-from** external — TOOL-dDeclaredLoop-15's `route` and `read_withdrawn_parents`, -31's `incomplete`, -3's `loop_transition.py record`, -7's `position.py --json`, KICK-dKeptSession-5's `--mail read`, and TOOL-dPlacedRequest-17's `check_deadline_passed`

## 4. Design

### Evidence

- No graph across builds exists: `git grep -n "wait graph" -- tools` finds nothing.
- Two cycle walks exist: `_scan_cycles` (`tools/memory-tree/backlog.py:1271-1290`), a Python walk
  over a dict of edges reporting each cycle once and rotated, and `scan_consumes_cycles`
  (`tools/unattended/lib-unattended.sh:399`), an awk walk over one build's spec edges that stops at the
  first cycle. The Python one is this unit's shape, so this is its second instance.
- The parent read and route are dDeclaredLoop's (TOOL-dDeclaredLoop-15 S5, S6), the read standing in
  on `RUN.md`'s `phase: ABORTED`, and `deps.on-parent-withdrawn` is a row
  (`tools/policy/catalogue.toml:704`, `replan`, `adopt-parent-work`, `withdraw-too`).
- The design: "When a wait passes half its deadline, the supervisor builds the wait graph across
  builds (parent holds, interface waits, lease waits, open mailbox questions). A cycle raises one owner
  item naming every build in it" (stall-and-loop.md:246-248).

### Data model

```
graph — 2 build(s) · 2 edge(s) · 1 cycle(s)
edge — fx → fy · mail question 1a2b3c4d5e6f
edge — fy → fx · wait refs/gov/waits/fy/9e8d7c6b5a41
owner item — cycle · fx · deadline 2026-10-27T14:03:07Z
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `derive_wait_graph` | function | `derive`, OK |
| `scan_cycles` | function, the extracted walk | `scan`, OK |
| `scan_cycles_py` | parity block and row | none |
| `cycle` | owner-item kind | none |
| `show` | `wait_graph.py` verb | none |
| `graph_fixture.py` | fixture script | none |

### Files touched (estimate)

- `tools/runtime/wait_graph.py`: the graph, its four readers and the release
- `tools/lib/scan_cycles.py`: the canonical walk
- `tools/memory-tree/backlog.py`: `_scan_cycles` calling the inline block
- `tools/lib/resolve-python.test.sh`: the `scan_cycles_py` parity row
- `tools/runtime/waits.py`: the half-deadline trigger at the end of the sweep
- `tools/runtime/owner_items.py`: the `cycle` kind
- `tools/loop/loop_parents.py`: `incomplete` read as withdrawn
- `tools/runtime/graph_fixture.py`: the fixture
- `help/runtime.md`: the section

### Alternatives rejected

- **A third cycle walk written for the graph.** The reuse rule extracts the factory at the second
  instance; `_scan_cycles` already reports each cycle once and canonically, which one item per cycle
  needs.
- **The graph built at every sweep.** The clause builds it when a wait passes half its deadline, and a
  graph built on every tick reads every mailbox for nothing.

## 5. Production-readiness checklist

- security — read-only over refs and READMEs; its writes are owner items and a recorded move, each
  through its own unit's guarded path.
- perf / scale — built only when a wait passes half its deadline; one mailbox read and one wait-ref
  read per build.
- error / empty / loading states — an unreadable source is named and contributes no edge; no wait
  past half builds nothing.
- observability — the `graph —` and `edge —` lines and the cycle's owner item.
- risks — an edge from a stale mailbox question can close a false cycle; the owner item names its
  source so the owner can see it.
- testing — the fixture cases under AC1 to AC5 and the arm in §7.
- migration — none: the backlog's cycle verdicts are byte-identical through the extracted walk.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

Each case runs `python graph_fixture.py --case <name>` in its scratch repository.

- **AC1** — When `--case half` plants a wait at 40% of its deadline and runs `waits.py sweep`, no
  `graph —` line is printed; past 50% the sweep prints `graph —` with the planted edges.
  Red when: the graph is built before any wait passes half, or never after.
- **AC2** — When `--case two-builds` plants `fx` with an open question to `build:fy` and `fy` with an
  open wait on `refs/gov/leases/fx/build`, both past half, the sweep prints `1 cycle(s)` and posts one
  owner item whose body names `fx` and `fy`.
  Red when: the two planted builds each waiting on the other raise no owner item, or one naming only
  one of them.
- **AC3** — When `--case two-builds` runs the sweep three times, exactly one `owner item cycle`
  message exists.
  Red when: the cycle is raised twice.
- **AC4** — When `--case parent-incomplete` plants `fz` with `parents: fx` and `fx`'s last transition
  `incomplete`, under each value of `deps.on-parent-withdrawn`, `replan` and `adopt-parent-work`
  record `fz`'s move to `planning` and `withdraw-too` posts one `owner-write` item for `fz`; a second
  sweep records nothing new.
  Red when: a dependent of a parent ending incomplete stays held, or is released twice.
- **AC5** — When `--case backlog-parity` runs `backlog.py`'s `_scan_cycles` and the inline
  `scan_cycles` over one planted edge set holding a three-member hold cycle entered from each member,
  both return the same one cycle, rotated to its smallest member.
  Red when: the extracted walk moves a backlog verdict or reports one cycle twice.
- **AC6** — When `grep -n "deps.on-parent-withdrawn" runtime.md` runs over the help page, it names
  the section, and the page names the four edge sources and the half-deadline trigger.
  Red when: the key, a source or the trigger is absent.

## 7. Gates

`policy fixtures` · `unattended kit gate` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `runtime selftest` · `runtime points registry`

`policy fixtures` is owed by `tools/memory-tree/backlog.py`; the broad guards `{prefix}/`,
`{prefix}/lib/` and `{prefix}/memory-tree/` leave the line by the checker's floor, and the
`python resolver (behaviour + inline parity + idiom ban)` leg reads the new parity row.

New arm: tools/runtime/graph_fixture.py · covers AC1 AC2 AC3 AC4 AC5 · each planted case staged against a graph built at every sweep, a cycle keyed by its first-met member, and a release with its once check removed · none

## 8. Open questions

- **F1 — Which cycle walk does the graph use?** (a) `_scan_cycles` extracted into a `tools/lib`
  block carried inline; (b) a copy in `wait_graph.py`; (c) `scan_consumes_cycles`. (b) is the copy the
  reuse rule forbids at a second instance, and (c) is awk over spec files and stops at the first cycle.
  Rung 3, reusing the seam M5 found. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — What does the cycle's item recommend?** (a) Replanning the newest member, the build whose
  wait was declared last; (b) no recommendation, an owner-only kind. (b) parks a build at every
  silent cycle, where replanning the newest undoes the least work. Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · §2 S2, S5, S7, §3 Edges · a parent's state read through the loop kit's
  `position.py <slug> --json` and the move recorded through `loop_transition.py record`, each a
  subprocess, per the parents' cross-check `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`,
  rows 126 and 127.
- rev-3 · 2026-12-03 · §7 Gates · the legs `codebase-map gate coverage`, `codebase-map kit selftest` and
  `drift-audit selftest` join the leg line, tripped by `tools/memory-tree/backlog.py`, which §4 Files
  touched names, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/wait_graph.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are `_scan_cycles` (`tools/memory-tree/backlog.py:1271`), extracted into a shared
block at its second instance; TOOL-dWellOiledMachine-18's sweep and wait records; TOOL-dDeclaredLoop-15's
`route` and `read_withdrawn_parents`; KICK-dKeptSession-5's mailbox read; and
TOOL-dWellOiledMachine-48's owner item. The probe `python tools/codebase-map/reuse_lookup.py "find a
cycle of builds waiting on each other"` ranked `build`, `build_commit` and `build_grammar` by the stem
`build` and surfaced no cycle walk; `git grep -n "def .*cycle" -- tools` found `_scan_cycles`, the seam
this unit extends, which the lookup's name-stem ranking did not reach. Scout D's row names
`scan_consumes_cycles` and says it read the name, not the body; read here, it walks one build's spec
edges and stops at the first cycle, so it is not this relation.

Recall terms used: `python tools/memory-recall/query.py "how does gov notice two builds waiting on
each other" --terms "wait graph cycle builds half deadline parent hold interface lease mailbox
question deps.on-parent-withdrawn incomplete"`
