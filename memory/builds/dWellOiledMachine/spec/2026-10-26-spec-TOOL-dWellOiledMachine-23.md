# TOOL-dWellOiledMachine-23 — the session-start hook loading the set `memory.default-load` names, ending with `next`'s line, held under the hook channel's measured cap

**Status:** CLOSED · rev-10 · 2026-12-07 · node a · Tier-2 · base 0689e7fa · streams tooling · order 19 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0301@29109ea6 whole
**Carries:** node:policy-key.memory.default-load

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-23-deviation-231.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-23-deviation-231.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-23-deviation-232.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-23-deviation-232.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-23-deviation-233.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-23-deviation-233.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-23-deviation-234.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-23-deviation-234.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-23-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-23-acceptance-ledger.md) | journal | — |
| [2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-42.md](../build/2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-42.md) | red-fix | — |
| [2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-43.md](../build/2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-43.md) | red-fix | — |
| [2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-44.md](../build/2026-12-07-build-TOOL-dWellOiledMachine-23-red-fix-44.md) | red-fix | — |
| [2026-12-07-build-TOOL-dWellOiledMachine-23-widen-26.md](../build/2026-12-07-build-TOOL-dWellOiledMachine-23-widen-26.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1360.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1360.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1361.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1361.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1362.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1362.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1363.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1363.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1364.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-23-deviation-1364.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-23-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-23-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-23-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-23-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-23-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-23-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-23-handback-brief.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-23-handback-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The compaction replay carries the card alone: the level-0 map returns only when a session regenerates
and reads it by hand, and the first position a session reads after a reset is a summary's, not a
derived one (gap-orient-18, gap-rt-01). The owner's session loads the set `memory.default-load` names,
the card and the map by default (PM-7), at startup, at resume and at a compaction, and the load ends
with `next`'s line computed at that moment (P22). The hook channel's output cap is measured with a
32 KiB map before the default is armed, and a size check reds a set over the measured cap rather than
letting the harness cut it silently (night pass, point 5).

## 2. Scope (IN)

- **S1** — The key's reader. `manifest-check.sh` reads `memory.default-load` once per hook run through
  its one policy reader, `read_card_policy` (`skills/session-kickoff/manifest-check.sh#read_card_policy`),
  which this unit extends with the key's default and closed set: the `[[key]]` row `memory.default-load`
  of `tools/policy/catalogue.toml`, values `card`, `card-and-live`, `card-and-map`, default
  `card-and-map` (I31). A refused read, `read_card_policy`'s exit 1, loads `card` and prints
  `load — card only: memory.default-load refused`; no policy kit beside the engine reads the default, as
  every key of that reader does. Observed by AC1.
- **S2** — The set. `card` is the card the hook already prints. `card-and-map` adds the level-0 map:
  the engine finds the renderer by `resolve_kit_file memory-tree gov_map.py`
  (`skills/session-kickoff/manifest-check.sh#resolve_kit_file`), runs it with no argument under the
  interpreter `resolve_python` answers (`skills/session-kickoff/manifest-check.sh#resolve_python`), so
  it prints level 0 and reads its own cache (TOOL-dTotalRecall-14 S2, S7), and prints its stdout. The
  run is bounded by the new `CARD_LOAD_BOUND`, 5 s, in the `timeout -k 2` form `derive_map_block` runs
  the instruction map in (`skills/session-kickoff/manifest-check.sh#derive_map_block`); the engine
  opens no cache file of its own. The 5 s is PINNED 2026-12-07, unmeasured with no renderer to time:
  `CARD_MEMORY_BOUND`'s figure (`skills/session-kickoff/manifest-check.sh#CARD_MEMORY_BOUND`). A renderer that exits non-zero,
  outlasts the bound, or cannot be bounded on a node with no working `timeout -k` loads `card` and
  prints `load — card only: the map renderer did not answer`. `card-and-live` adds the generated
  `memory/LIVE.md`. The extra is printed under one line `load — <value> · <bytes> bytes` after the card.
  As built, TOOL-dTotalRecall-14 is DEFERRED and held under ask TOOL-dTotalRecall-111, OPEN, after two
  lost map replays: `gov_map.py`, its cache and any reader of `memory.map-budget` are not in the tree
  (`git ls-files` names no `gov_map.py` at `247c59d4e`, PINNED 2026-12-07). While `resolve_kit_file`
  answers nothing for it, `card-and-map` loads `card` and prints `load — card only: no map renderer`,
  the form S1's refused read prints, judged before S7's cap (§8 F5); the map half arms when a renderer
  lands, on that ask's outcome. The level-0 map is not the instruction map `derive_map_block`
  already prints first in a replay, whose
  `map —` line this unit leaves as it is. Observed by AC1 and AC9.
- **S3** — Who loads it. Only a session whose binding (I17, TOOL-dWellOiledMachine-12) reads
  `owner: yes`; an act session loads its work order and gets no extra. Observed by AC2.
- **S4** — When. The same load runs inside `--card --write` at `startup` and `clear`, the
  `orientation-card` pack's run of `write_card`
  (`skills/session-kickoff/manifest-check.sh#write_card`), and inside `--card --replay` at `resume`,
  `compact` and `fork`, the `orientation-replay` pack's run of `print_replay`
  (`skills/session-kickoff/manifest-check.sh#print_replay`), whose matcher TOOL-dWellOiledMachine-12
  S3 widens to `fork`. So the three moments the clause names, startup, resume and compaction, print one
  shape. Observed by AC1 and AC3.
- **S5** — The last line. Every run of S4 ends with the one `next —` line (I13) that
  TOOL-dWellOiledMachine-2's `next` verb prints for the binding's build at that moment, printed after
  `print_card_said` (`skills/session-kickoff/manifest-check.sh#print_card_said`) in both the `write`
  and the `replay` branch of the card verbs, so at a replay it follows the `now —` line `print_replay`
  ends with, and the replay order its comment states (I10) gains `next —` as its last line. With no
  build named, or a verb that does not answer inside 10 s, it prints I13's terminal
  `next — none · <reason>`. Nothing is printed after it. Observed by AC3.
- **S6** — The cap, measured, by the harness conformance fixture TOOL-dWellOiledMachine-36 built (§8
  F6). `run_live_record` (`tools/runtime/conformance.py#run_live_record`) gains one probe case,
  `session-start-cap`, launched as every case is through `run_probe`
  (`tools/runtime/conformance.py#run_probe`) and so through `launch_act`
  (`tools/runtime/launch.py#launch_act`, I2, TOOL-dWellOiledMachine-1). Its probe settings, written
  beside `render_probe_settings`' (`tools/runtime/conformance.py#render_probe_settings`), carry a
  SessionStart hook printing a 32768-byte numbered map in the shape the dispatcher delivers a pack's
  text, `hookSpecificOutput.additionalContext` (`tools/runtime/dispatch.js#renderOutput`); the case
  directory keeps the session's transcript, found by its session id under the harness's transcript
  home (`tools/runtime/conformance.py#TRANSCRIPT_DIRS`). `derive_conformance_rows`
  (`tools/runtime/conformance.py#derive_conformance_rows`) derives the row `session-start-output-cap`
  from that transcript's `attachment` record whose `attachment.type` is `hook_additional_context` and
  `attachment.hookEvent` is `SessionStart`, its `attachment.content` a list of strings: `value` the
  delivered byte count, the sum of the UTF-8 bytes of that list's strings, and the extra `cut` =
  `"yes"` when it fell short of 32768, else `"no"`. The `hook_success` attachment beside it carries
  the hook's raw stdout, the JSON envelope, and is not the delivered text, so it is never counted. A
  record with no such case, or a transcript with no such attachment, reads `unmeasured`, never a value
  of 0. Shape read in a claude-code 2.1.330 transcript on this node, the `hook_additional_context`
  attachment keyed `content`, `hookEvent`, `hookName`, `toolUseID`, `type` (PINNED 2026-12-07). `conformance.py run --live
  --write` writes the row through `write_capability_rows`
  (`tools/runtime/harness.py#write_capability_rows`) to `tools/runtime/harnesses/claude-code.toml`
  (I7, TOOL-dWellOiledMachine-14), dated and versioned as every row it writes, and `run --replay <dir>`
  derives it from recorded records offline (`tools/runtime/conformance.py#run_conformance`). This unit
  adds `session-start-output-cap` to `tools/runtime/harness.py#CAPABILITY_NAMES`, since
  `check_capability_rows` (`tools/runtime/harness.py#check_capability_rows`) refuses a row of any other
  name. Observed by AC4 and AC5.
- **S7** — Armed only once measured. The hook reads the cap by
  `harness.py capability claude-code session-start-output-cap` (exit 0 measured, 1 `unmeasured`), the
  runtime kit found by `resolve_kit_file`
  (`skills/session-kickoff/manifest-check.sh#resolve_kit_file`), as unit 12 S10 reads its row. While it
  answers `unmeasured`, or no runtime kit resolves, `card-and-map` and `card-and-live` load `card` only
  and print `load — card only: the hook output cap is unmeasured for <harness>`. Observed by AC6.
- **S8** — The size check. Before printing, the hook sums the bytes of everything this run prints: the
  card, the extra, the `next —` line and, at a replay, every line `print_replay` prints in its I10
  order, the instruction map, the card's `card —` line from `resolve_build_card`
  (`skills/session-kickoff/manifest-check.sh#resolve_build_card`), the `route —`, `resume —` and
  `partial —` lines, the `position —`, `lead —` and `context —` lines and the `now —` line, and the
  door lines `print_card_said` prints. Over the measured cap it withholds the extra and prints
  `load — over cap · <n> bytes · cap <c> · withheld <map|live>`; when the card and the closing lines
  alone are over, it prints only that line, the `now —` line and the `next —` line. The run exits 0
  either way, since the dispatcher reads a pack's text into the session only from an exit-0 run, a
  `record` pack's exit 2 said on stderr alone (`tools/runtime/dispatch.js#runPacks`), and never prints more than the cap.
  What S8 does not sum: the text the event's later packs, `check-wiring` and `procmon-session`, add to
  the one joined context after this pack's (§8 F7). Observed by AC7.
- **S9** — The fixture arms live in `skills/session-kickoff/manifest-check.test.sh` with a planted
  policy file, a planted capability table under `GOV_HARNESS_TABLES` and a stub `next` verb; three
  synthetic conformance records under the new `tools/runtime/fixtures/hook-cap/`, each holding a
  `session-start-cap` case and a `[claims]` row for `session-start-output-cap`, are read by
  `conformance.py run --replay`, which exits 1 on a row that differs from its claim. The leg
  `runtime hook-cap fixtures` runs that replay, and is one `[[exempt_leg]]` row of the deployer's
  registry `tools/govkit/registry.toml`, beside the `runtime selftest` row, never a `[[gate_leg]]` of
  `tools/runtime/kit.toml`: that descriptor withholds `fixtures/` with `role = "project-owned"` and
  says a leg running a withheld path is a registry row (`tools/runtime/kit.toml@1e3fcb1fcc82:27`), and
  `govkit selfcheck` reds a descriptor leg whose argv names a path no rule writes
  (`tools/govkit/govkit.py#silenced_legs`), so every adopter's `apply` would withhold it. The row is made by

  ```
  python tools/run-gates/leg_factory.py new "runtime hook-cap fixtures" --exempt "<why>" \
    --argv '["python", "{prefix}/runtime/conformance.py", "run", "--replay", "{prefix}/runtime/fixtures/hook-cap"]' \
    --subject kit --purpose "replays the hook-cap records against their claims" \
    --enforces principle.p27 --tests feature.runtime --stage step.test --chunk selftests --ceiling 60
  ```

  with the flags `main` parses and `run_new` checks (`tools/run-gates/leg_factory.py#main`,
  `tools/run-gates/leg_factory.py#run_new`): `--exempt`, named in place of `--kit`, carries the
  non-empty `why` and sends the row to the registry, `--chunk` and `--ceiling` landing in it; `new` then
  runs `--write`, rendering `tools/gate-legs.json` (TOOL-dWitnessedBar-11 S1 to S3). The `why` says the
  leg replays fixtures the kit withholds, as the sibling row's does; `principle.p27` is §8 F4's pick,
  and `tests`, `stage` and `chunk` are the sibling's. The ceiling of 60 s is PINNED 2026-12-07 and not measured, a third of the sibling's
  180 for an offline replay of three records. The fixture files stay in the kit descriptor's
  `project-owned` list, naming each, which the runtime self-test's fixture-list arm requires: shipping
  them instead breaks that arm's equality of the list with the files under `fixtures/`. Observed by
  AC1 to AC9.

## 3. Non-goals (OUT)

- The `next` verb and its line: TOOL-dWellOiledMachine-2. This unit calls it.
- The level-0 map's renderer, budget and cache: TOOL-dTotalRecall-14.
- The binding and the card's re-attachment cap: TOOL-dWellOiledMachine-12. The card's home:
  TOOL-dWellOiledMachine-38.
- The instruction map in the replay: PLAY-dOrderedCharter-4, `derive_map_block`. Its bytes count toward
  S8's sum.
- A second harness's cap: each adapter's row is measured on that harness when its adapter lands.
- A cap over the event's whole joined context in the dispatcher (§8 F7).

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-12` — `session-bindings`: the binding's `owner` and `build` decide who loads the set and which build `next` answers for
- **consumes-from** `TOOL-dWellOiledMachine-14` — `tools/runtime/harness.py#CAPABILITY_NAMES`, which S6 adds `session-start-output-cap` to, `tools/runtime/harness.py#write_capability_rows`, through which the row is written, and `tools/runtime/harness.py#read_capability`, which `harness.py capability` answers S7 and S8 from
- **consumes-from** `TOOL-dWellOiledMachine-2` — the `next —` line the load ends with, and its terminal form
- **consumes-from** `TOOL-dWellOiledMachine-1` — `tools/runtime/launch.py#launch_act`, the one launcher the live measurement's probe session starts through, by `run_probe`
- **consumes-from** external — `gov_map.py`'s level-0 print, which reads its own cache (TOOL-dTotalRecall-14 S2, S7)
- **hands-off** `TOOL-dWellOiledMachine-79` — the session-start fallback and the hook-cap measurement (findings 23, 41, 57), which the spec audit's minors batch repairs
- **hands-off** `TOOL-dWellOiledMachine-90` — the map extra keyed on `owner`, which treats `machine` as `yes` (finding 38)

## 4. Design

### Evidence

SessionStart runs as one settings entry, `node tools/runtime/dispatch.js SessionStart`, over the packs
`.claude/hook-packs.json` orders: `orientation-card` (`startup|clear`) runs `manifest-check.sh --card
--write` and `orientation-replay` (`resume|compact`) runs `--card --replay`, each a `record` pack with a
`budget-ms` of 60000 (`skills/session-kickoff/orientation-card.fragment.json`,
`skills/session-kickoff/orientation-replay.fragment.json`), then `check-wiring` and `procmon-session`.
`runPacks` joins every pack's text into one `additionalContext` (`tools/runtime/dispatch.js#runPacks`).
At this base the write prints the card and the door lines, and the replay prints the instruction map,
the stored card, which since TOOL-dWellOiledMachine-38 (`ecdd65510`) is the session binding's card
view that `read_card_view` reads through `session_binding.py read <sid> --card`
(`skills/session-kickoff/manifest-check.sh#read_card_view`), the build's `card —` line, the resume, position, lead and context lines and one `now —`
line (`skills/session-kickoff/manifest-check.sh#print_replay`); neither prints a level-0 map or a
`next —` line, or checks a size against any harness figure. The card's own cap is `CARD_CAP_BYTES`
(`skills/session-kickoff/manifest-check.sh#CARD_CAP_BYTES`), a byte figure of the card alone. The one
documented hook channel figure in the tree is `ROUTE_CONTEXT_CAP`, 10000
(`tools/hooks/scratch-guard.js#ROUTE_CONTEXT_CAP`), the harness's documented cap for a SubagentStart
context, not a measured SessionStart one. No `[[capability]]` row of the claude-code table names a
SessionStart output cap, and `CAPABILITY_NAMES` admits none. The map's default budget is `32k`
(TOOL-dTotalRecall-14 S6), which is why the measurement uses a 32 KiB map: the default load is sized to
come back whole only if that much survives the channel.

### One run's output, `card-and-map`, under the cap

```
orientation — … (the card)
…
load — card-and-map · 18211 bytes
<the level-0 map>
now — HEAD 0689e7fa · branch … · clean
next — item.build.unit · actor builder · key item.build.unit@1·2#9b1c
```

### The measurement

The probe case's hook prints lines `map-line-<n>` padded to 64 bytes, 512 lines, as one
`additionalContext`, so the delivered count and the last line seen both say where a cut fell. The
derivation takes S6's `hook_additional_context` attachment from the transcript the case keeps; a transcript
with no such attachment reads `unmeasured`, as a launch a record lacks reads in every conformance row,
never a row of 0. The row is PINNED to its `binary-version`, and a later harness version re-runs
`conformance.py run --live --write`.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `session-start-output-cap` | capability name and row | `tools/runtime/harness.py#CAPABILITY_NAMES`, `tools/runtime/harnesses/claude-code.toml` |
| `session-start-cap` | conformance probe case | `tools/runtime/conformance.py` |
| `memory.default-load` | a key `read_card_policy` reads | `skills/session-kickoff/manifest-check.sh` |
| `load —` | output line | `skills/session-kickoff/manifest-check.sh` |
| `runtime hook-cap fixtures` | gate leg | `[[exempt_leg]]` row of `tools/govkit/registry.toml` |
| `CARD_LOAD_BOUND` | bound on the map run, seconds | `skills/session-kickoff/manifest-check.sh` |

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`: S1 to S8
- `skills/session-kickoff/manifest-check.test.sh`: the arm in §7
- `skills/session-kickoff/SKILL.md`: the session-start paragraph
- `tools/runtime/conformance.py`: the `session-start-cap` case and its row
- `tools/runtime/harness.py`: `session-start-output-cap` in `CAPABILITY_NAMES`
- `tools/runtime/fixtures/hook-cap/` (new): the three synthetic records
- `tools/govkit/registry.toml`: the leg's `[[exempt_leg]]` row
- `tools/runtime/kit.toml`: the fixture files in its `project-owned` list, and nothing else
- `tools/runtime/harnesses/claude-code.toml`: the row AC5's live run writes
- `help/orientation-card.md`: the default load and its `load —` line
- `tools/gate-legs.json` (rendered by `leg_factory.py --write`, never edited)
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md` and
  `memory/map/generated/symbols.json` (re-rendered at the close for the new functions)
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md`: moved by
  closing this spec

### Alternatives rejected

- **Arm the map on the documented 10,000-character figure.** It is the SubagentStart figure, and the
  clause asks for a measured SessionStart cap before the default is armed.
- **Truncate the set to the cap.** A cut map reads as a whole one; withholding it and saying so is the
  clause's "rather than letting the harness cut it silently".
- **A separate SessionStart pack for the load.** The dispatcher runs one event's packs in table order
  and joins their text, so a second pack's bytes would not be summed with the card's, and its output
  would follow the card pack's `next —` line.
- **A measuring script of its own beside the conformance fixture.** §8 F6.

## 5. Production-readiness checklist

- security — reads only the tree's own generated map, `memory/LIVE.md` and the policy key; the live
  measurement runs in the conformance fixture's scratch repository through the one launcher.
- perf / scale — the map is one `gov_map.py` run bounded by `CARD_LOAD_BOUND`, which reads its own
  cache; one `next` call bounded at 10 s; both inside the pack's 60000 ms budget; the sum is over bytes already rendered.
- error / empty / loading states — a refused key, an unmeasured cap, a missing map and a silent `next`
  verb each print a `load —` or `next — none` line and the card still arrives.
- observability — the `load —` line names the value, the bytes and any withholding.
- risks — a cap measured on one binary version may shrink on another; the row's `binary-version` says
  which, and S7 holds the default off where no measured row exists. The later packs' text is not summed
  (§8 F7).
- testing — the arms in §7 and AC1 to AC9.
- migration — none; the default is held off until the row exists.
- user docs — `help/orientation-card.md` and `skills/session-kickoff/SKILL.md`'s session-start
  paragraph name the load and its line.

## 6. Acceptance criteria

The fixture is a scratch repository with the kickoff kit, unit 12's binding with `owner: yes` and
`build: fx`, a planted `.governance/policy.toml`, a planted capability table under
`GOV_HARNESS_TABLES`, a stub `tools/memory-tree/gov_map.py` tracked in the scratch tree, so
`resolve_kit_file memory-tree gov_map.py` finds it, printing a planted map, and a stub `next` verb printing
`next — item.build.unit · actor builder · key k1`.

- **AC1** — When `bash manifest-check.sh --card --write --session t1` runs under each planted value of
  `memory.default-load`, `card` prints no `load —` extra, `card-and-map` prints the stub renderer's
  stdout, run through `resolve_kit_file memory-tree gov_map.py`, after a `load — card-and-map` line,
  and `card-and-live` prints `memory/LIVE.md`'s bytes.
  Red when: a value loads the wrong set.
- **AC2** — When the same command runs with the binding reading `owner: act-0123456789ab` and the value
  `card-and-map`, no map is printed.
  Red when: an act session loads the owner's set.
- **AC3** — When `bash manifest-check.sh --card --replay --session t1` runs with source `compact`, the
  last line of its output is `next — item.build.unit · actor builder · key k1`, after the `now —` line;
  with the stub verb sleeping 15 s it is `next — none · next verb did not answer`.
  Red when: any line follows the `next —` line, or the replay ends without one.
- **AC4** — When `python tools/runtime/conformance.py run --replay tools/runtime/fixtures/hook-cap`
  reads its three records, one whose transcript holds the whole attachment, one cut at 10000 bytes and
  one with no hook attachment, it prints `session-start-output-cap · 32768`, `· 10000` and
  `· unmeasured` for them, each its record's claim, and exits 0; the cut record's row carries
  `cut = "yes"`.
  Red when: a cut transcript reads as whole, or the missing attachment reads as a value.
- **AC5** — When `python tools/runtime/conformance.py run --live --write` runs on a node with the pinned
  harness binary, the table gains a `session-start-output-cap` row naming that `binary-version` and
  the delivered bytes, and `python tools/runtime/harness.py --check` exits 0.
  Red when: the row's value is not what the transcript shows delivered.
  cost: one headless session per probe case, a few minutes for the whole fixture.
  permission: a live harness launch, which a spec pass may not run; the build run's main loop runs it.
  fixture: the pinned binary is the one the conformance fixture discovers; the tree holds no row.
- **AC6** — When the planted table holds no measured `session-start-output-cap` row and the value is
  `card-and-map`, the write prints `load — card only: the hook output cap is unmeasured for
  claude-code` and no map.
  Red when: the map is loaded with the cap unmeasured.
- **AC7** — When the planted row says 6000 and the stub map is 8000 bytes, the replay prints
  `load — over cap`, withholds the map, ends with the `next —` line, prints at most 6000 bytes and
  exits 0; with the row at 400 it prints only the over-cap, `now —` and `next —` lines.
  Red when: output over the cap is printed, or the run exits non-zero.
- **AC8** — When `grep -n -B1 -A14 'name = "runtime hook-cap fixtures"' tools/govkit/registry.toml`
  runs, it prints `[[exempt_leg]]` on the line before the name and, inside the row, a `why`,
  `subject = "kit"`, `enforces = ["principle.p27"]` and the argv naming
  `{prefix}/runtime/fixtures/hook-cap`; `grep -rn -B1 'name = "runtime hook-cap fixtures"' tools
  --include=kit.toml` prints nothing; and `python tools/run-gates/leg_factory.py --check` exits 0.
  Red when: the registry holds no such row, or a `[[gate_leg]]` row names the leg.
- **AC9** — When the scratch tree holds no `gov_map.py` and the value is `card-and-map`, `bash
  manifest-check.sh --card --write --session t1` prints `load — card only: no map renderer` and no map,
  and its last line is still the `next —` line; with a stub renderer that sleeps past
  `CARD_LOAD_BOUND=1`, it prints `load — card only: the map renderer did not answer` and no map.
  Red when: a map, an empty extra or no `load —` line is printed with no renderer, or the run waits on
  a silent one past the bound.

## 7. Gates

`manifest-check self-test` · `scratch-guard self-test` · `lexicon naming predicates` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `memory hygiene` · `runtime selftest` · `runtime points registry` · `check-wiring self-test` · `install-prefix self-test` · `push-main self-test` · `settings-merge selftest` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `leak shapes (every leftover ends within its bound)` · `run-gates evidence` · `recall floor` · `recall floor arms` · `runtime session-binding fixtures` · `govkit selftest` · `govkit acceptance matrix` · `govkit refusal join`

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 AC2 AC3 AC6 AC7 AC9 · each value, an act binding, a silent `next` verb, an unmeasured cap, an over-cap map and an absent or silent renderer, staged by the base script, which loads the card alone and prints no `next —` line · none
New arm: tools/runtime/conformance.py · covers AC4 · the cut and attachment-less records, staged against a derivation that takes the transcript's length as delivered · none

## 8. Open questions

- **F1 — What happens to a set over the cap?** (a) Withhold the extra and print the over-cap line, the
  card and `next —` kept; (b) truncate the map to fit; (c) exit non-zero. (b) is the silent cut the
  clause forbids, and (c) delivers nothing to the session. Rung 1, the clause's "rather than letting the
  harness cut it silently". RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — What loads before the cap is measured?** (a) The card alone, named; (b) the key's value
  unchecked. (b) arms the default before the measurement, against the clause. Rung 1. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Where does the load run?** (a) Inside the card's own hook command, so its bytes are summed and
  ordered with the card's; (b) a second SessionStart entry. (b) runs in parallel with the card hook, so
  no order or sum holds. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
  Amended 2026-12-06: at this base the dispatcher runs one event's packs in table order rather than in
  parallel (`tools/runtime/dispatch.js#runPacks`); (b) still sums no bytes with the card's and would
  print after the card pack's `next —` line, so (a) stands.
- **F4 — Which principle does `runtime hook-cap fixtures` enforce?** No v2 `[enforcement]` row names
  `cl-dClosedLoop-0301`, so the tag cannot be read off the clause. Options: (a) `principle.p27`, every
  load point loading its reader's units within a declared budget, which the measured cap and the size
  check are; (b) `principle.p22`, position derived, which only S5's closing `next —` line is. (b)
  covers one case of seven, (a) what the leg checks across them. Recommendation: (a). RESOLVED
  (owner, 2026-10-29): (a) `principle.p27`.

- **F5 — What does `card-and-map`, the default, load while no map renderer exists?** TOOL-dTotalRecall-14
  is DEFERRED under ask TOOL-dTotalRecall-111, which decides retire or re-run, and `gov_map.py` is not
  in the tree. Options: (a) `card-and-map` loads `card` and prints `load — card only: no map
  renderer`, the form S1's refused read already prints, until a renderer lands; (b) hold this unit
  with TOOL-dTotalRecall-14 until ask TOOL-dTotalRecall-111 is answered; (c) ask for the catalogue
  default to become `card` while the map is held. Recommendation: (a): the cap, the owner scoping and
  the `next —` tail build now, AC1's map case runs against its stub cache as written, and the line
  says what was withheld; (b) holds the unit's other halves on an unrelated ask, and (c) changes a
  parent's default for a temporary gap. RESOLVED (agent, 2026-12-04, delegated): (a), rung 3. (b) holds
  a unit the build run must build, deferring none again (README build-level rules), so AC1 to AC8 go
  unobserved (veto 1). (c) changes the policy catalogue's default, a governance carrier no `may:` grant
  names (veto 2). (a) builds every half that does not need the map, says what it withheld, and arms the
  map when a renderer lands. widens: none · relaxes: none
- **F6 — What measures `session-start-output-cap`?** The spec named a new `measure_hook_cap.py`
  with `--live`, `--transcript` and `--fixture`. At this base TOOL-dWellOiledMachine-36 built the
  harness conformance fixture, which launches probe sessions through `launch_act`, derives each
  capability row from a kept record, replays recorded records offline, and writes through the table's
  one writer (`tools/runtime/conformance.py#run_conformance`). Options: (a) one probe case and one row
  in that fixture, as S6 states; (b) the separate script as rev-8 had it. (b) is a second live
  launcher, record reader and table writer for one row, which the charter's reuse rule refuses.
  RESOLVED (agent, 2026-12-06, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief; a record lacking the attachment reads
  `unmeasured`, the fixture's rule for a launch a record lacks, where rev-8 refused with exit 2.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F7 — Whose bytes does S8 sum?** The dispatcher joins every SessionStart pack's text into one
  `additionalContext` (`tools/runtime/dispatch.js#runPacks`), and `check-wiring` and `procmon-session`
  run after the card's pack. Options: (a) the card pack sums what it prints and names the later packs'
  text as unchecked; (b) the dispatcher caps the joined context. (b) puts the check where no extra can
  be withheld, so it could only cut a pack's text, the silent cut F1 discards. RESOLVED (agent,
  2026-12-06, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · §2 S9, §4 Inventory and Files touched, §6 AC8, §8 F4 · the leg is declared
  once with `enforces` (F4, open) and the manifest rendered from it, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 59.
- rev-5 · 2026-10-29 · §2 S9 · §6 AC8 · §8 F4 · F4 resolved by the owner to (a), `principle.p27`, by the brief
  `prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md`; the tag is written into the
  leg's `[[gate_leg]]` row and AC8.
- rev-6 · 2026-12-03 · §2 S2 · §8 F5 · S2 states that TOOL-dTotalRecall-14 is DEFERRED under ask
  TOOL-dTotalRecall-111 with no `gov_map.py` in the tree, and F5 opens what `card-and-map` loads
  meanwhile, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-1-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 29.
- rev-7 · 2026-12-04 · §2 S2 · §6 fixture, AC9 · §7 · §8 F5 · F5 resolved (agent, delegated) to (a): with no `gov_map.py` in the tree, `card-and-map` loads the card and names what it withheld, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-8 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-9 · 2026-12-06 · §2 S1, S4 to S9 · §3 · §4 · §5 · §6 AC4 to AC6, AC8 · §7 · §8 F3, F6, F7 ·
  §10 · aligned with the base units 1, 10, 14 and 36 built: S1 reads the key through the engine's one
  policy reader `read_card_policy`; the measurement is a probe case and a row of unit 36's conformance
  fixture, not a script of its own (F6), its missing attachment reading `unmeasured`; the row's name
  joins `CAPABILITY_NAMES` and is read by `harness.py capability`; S5 and S8 name the built write and
  replay lines and the dispatcher that joins the event's packs (F7, F3 amended), units 10's and 36's
  symbols cited in S6 and S8 where those closed specs carry no edge back; S9 uses
  `leg_factory.py`, now in the tree, over three replay records; Files
  touched names the help page, fixtures, renders and index files; §7 is re-derived by `--legs-for`;
  every bare line citation is re-cited by symbol; by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.
- rev-10 · 2026-12-07 · §2 S2, S6, S9 · §3 Edges · §4 Evidence, The measurement, Inventory, Files
  touched · §5 · §6 fixture, AC1, AC8, AC9 · §7 · §10 · after the builder's hand-back: the leg is an
  `[[exempt_leg]]` registry row, the fixtures staying `project-owned`; the hook runs `gov_map.py`
  through `resolve_kit_file` under `CARD_LOAD_BOUND`; S6 measures the `hook_additional_context`
  attachment; the stored card is cited as unit 38's binding card view; §7 gains the legs the registry
  and `manifest-check.sh` trip; by the brief 2026-12-07-prompt-TOOL-dWellOiledMachine-23-handback-brief.

## 10. Reuse audit

The seams extended are the kickoff kit's SessionStart pair, `write_card` and `print_replay`
(`skills/session-kickoff/manifest-check.sh#write_card`,
`skills/session-kickoff/manifest-check.sh#print_replay`), which the dispatcher already runs at every
source this unit names; the engine's one policy reader `read_card_policy` and kit finder
`resolve_kit_file`, which also finds `gov_map.py`, run in `derive_map_block`'s bounded form; the
registry's `[[exempt_leg]]` rows, as `runtime selftest`'s; and unit 36's conformance fixture for the measurement (§8 F6), whose probe runs
through unit 1's `launch_act` and whose row lands in unit 14's table through `write_capability_rows`.
The map is TOOL-dTotalRecall-14's renderer and cache, and the `next —` line unit 2's verb.
`python tools/codebase-map/reuse_lookup.py "print the default memory load at session start under a size
cap"` ranked `load`, `load_conf`, `resolve_caps` and `load_map_tree` by name stem; `resolve_caps`
(`tools/policy/budgets.py#resolve_caps`) resolves budget keys and measures no harness channel. Scout B's
row, re-read at this base: the SessionStart hooks are now dispatcher packs, the key's catalogue row
holds, and `ROUTE_CONTEXT_CAP` (`tools/hooks/scratch-guard.js#ROUTE_CONTEXT_CAP`) is, as it says, a
documented SubagentStart value.

Recall terms used: `python tools/memory-recall/query.py "what loads at session start by default and how
big may it be" --terms "memory.default-load card map level-0 replay SessionStart hook output cap 32 KiB
next line"`
