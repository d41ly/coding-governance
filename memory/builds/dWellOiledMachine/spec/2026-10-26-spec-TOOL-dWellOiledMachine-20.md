# TOOL-dWellOiledMachine-20 — the `hook` and `point` tag namespaces, and the point registry they read

**Status:** CLOSED · rev-6 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 4 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0298@0b701ed6 whole
**Carries:** node:tag-namespace.hook
**Carries:** node:tag-namespace.point

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-20-deviation-201.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-20-deviation-201.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-20-deviation-202.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-20-deviation-202.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-20-deviation-203.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-20-deviation-203.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-10.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-10.md) | red-fix | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-8.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-8.md) | red-fix | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-9.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-red-fix-9.md) | red-fix | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-widen-5.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-widen-5.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-20-widen-6.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-20-widen-6.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-20-deviation-1350.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-20-deviation-1350.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-20-deviation-1351.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-20-deviation-1351.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-20-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-20-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-20-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-20-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-20-askfold-brief.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-20-askfold-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-20-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-20-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-20-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-20-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-20-3-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-20-3-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-20-divergence-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-20-divergence-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-20-gates-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-20-gates-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The systems record gives dWellOiledMachine two of the core's tag namespaces, `hook` and `point`
(systems `[design-tags]`, "dWellOiledMachine `hook` and `point`"), and no point has a registry
anywhere: layer-runtime `[extend]` names eleven extension points and the tree declares none
(scout B row 7). This unit registers both namespaces in the namespace registry the way
PLAY-dOrderedCharter-19 and -10 register theirs, each with its extractor, and lands the point
registry (I4) that the `point` extractor reads and every later point and adapter registers in.

## 2. Scope (IN)

- **S1** — The `hook` row in `tools/playbook/namespaces.toml`, with PLAY-dOrderedCharter-19 S2's
  fields: `ns = "hook"`, `owner = "dWellOiledMachine"`, `layer = "layer.runtime"`,
  `source` every tracked `*.fragment.json`, `extractor = "tag_index:extract_hook"`,
  `role = "describes"`, `purpose-source = "{prefix}/settings-merge.py"`, path-only, the fragment
  schema's reader (§8 F4), `join-armed-by = "dWellOiledMachine"`, and `minted = "anywhere"`, since
  every kit's own fragment mints its hook, an optional layer's kit among them (§8 F5). A path spells
  the tool root `{prefix}/`, as the registry's header states (`tools/playbook/namespaces.toml`).
  Observed by AC1.
- **S2** — `extract_hook` in `tools/playbook/tag_index.py`: one member per tracked fragment,
  `hook.<name>` from its `name` field, kind `tag`, the line of that field. Every tracked fragment
  carries a name in the tag segment shape, DERIVED by `git ls-files '*.fragment.json'` at the pass;
  `name` is a required key (`tools/settings-merge.py#_FRAGMENT_KEYS`). A fragment that does not
  parse as JSON yields no member, since `load_fragment` already refuses it at wiring
  (`tools/settings-merge.py#load_fragment`). Observed by AC1.
- **S3** — The `point` row: `ns = "point"`, `owner = "dWellOiledMachine"`,
  `layer = "layer.runtime"`, `source = "{prefix}/runtime/points.toml"`,
  `extractor = "tag_index:extract_point"`, `role = "describes"`,
  `purpose-source = "{prefix}/runtime/points.toml#purpose"`, `join-armed-by = "dWellOiledMachine"`;
  and `extract_point`, one `tag` member per `[[point]]` row of the registry, read through
  `_read_tool_file(ctx, path, "runtime", "points.toml")`, its `name` the tag, its `purpose` the
  member's field; and one `span` row per `declares` word of the `layers.toml` beside the namespace
  registry, read through `_read_kit_file(ctx, path, "layers.toml")`, at the word's line (§8 F3).
  `ROW_TAG_KEYS` in `tag_index.py` gains `"point": "name"`, so `derive_tag_rows` keys the rows on
  `name` and the purpose arm's `read_toml_field` finds each member's row: without it the arm reads
  every point member as lacking `purpose` (`tools/playbook/tag_index.py#read_toml_field`).
  Observed by AC2 and AC5.
- **S4** — The point registry (I4), `tools/runtime/points.toml`. `[[point]]` rows carry `name`
  (`point.<seg>` and further segments), `purpose` and `contract`. `[[adapter]]` rows carry `point`,
  naming a `[[point]]` row; `name`, a tag segment, unique within its point; `tenancy`, one of
  `local`, `project` and `shared`; `retention`, `none`, `forever` or `<days>d`; `region`, `local` or
  a lowercase token; `grant`, whose shape and check are TOOL-dWellOiledMachine-17's; and any further
  field the point's own unit declares and grades, as unit 13's `tick` and unit 14's `table` do.
  `read_points(path=None)` in `tools/runtime/points.py` returns the two row lists, and
  `check_points(points, adapters)` returns a finding for a malformed or duplicate point name, an
  empty `contract`, an adapter naming no point row, a duplicate adapter within a point, and a
  `tenancy`, `retention` or `region` outside its shape. `python points.py check` prints each
  finding and exits 1 on any, 0 on none. The leg `runtime points registry` runs it over the tree's
  registry: one `[[gate_leg]]` row of `tools/runtime/kit.toml` holding every manifest key, `enforces =
  ["principle.p16"]` (§8 F2), made by `python tools/run-gates/leg_factory.py new`, whose `--write` renders it into
  `tools/gate-legs.json` (TOOL-dWitnessedBar-11 S1 to S3; TOOL-dOrderedCharter-7 S3 reds a leg with no
  `enforces`). Observed by AC3, AC4 and AC7.
- **S5** — The seed rows. `point.spawn-backends` (TOOL-dWellOiledMachine-1 S9) and
  `point.journal-readers` (TOOL-dWellOiledMachine-16 S7), each with its `purpose` from
  layer-runtime `[extend]`'s "What registers there" column and its `contract` from its unit; and
  one row per `point.*` word a `declares` array of `tools/playbook/layers.toml` holds at the build
  run's base (PLAY-dOrderedCharter-16's stand-in words, "a later build registers a `point`
  namespace and the shape check joins it then"), its `contract` naming the layer row that declares
  it. Each seed row carries a `purpose`, so the purpose arm, which reds a member lacking its field
  (`tools/playbook/tag_index.py#check_namespace_purpose`), is green at this pass rather than at
  TOOL-dWellOiledMachine-22's: for a word the layer-expansions record's `[core-points]` table names,
  that row's "What registers there" cell
  (`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-layer-expansions.md`,
  `[core-points]`); for any other word, the sentence of the unit that declared it, which the
  `layers.toml` header names or, where it names none, `git log -S<word> -- tools/playbook/layers.toml`
  finds, the source of each written in this unit's acceptance ledger.
  `extract_point` reads each `declares` word as a `span` row (S3, §8 F3), so the `resolves` check
  joins it against a row; a `uses` word is not read, since `check_layers.py` already reds a `uses`
  word that no one core row declares (`tools/playbook/check_layers.py#check_point`). Observed by AC5.
- **S6** — The citations the registration arms. Registering `point` makes every `point.*` span of
  tracked Markdown, which `extract_citations` reads (`tools/playbook/tag_index.py#extract_citations`),
  and every `declares` word (S5), a citation the `resolves` check reads. The pass runs `gov_tag.py check` once after
  S5 and writes each unresolved `hook` or `point` citation into this unit's acceptance ledger with
  the unit of this build whose `[[point]]` row resolves it (13, 14, 6, 10, 19, 25, 44, 48, 55, 59),
  and the main loop files one ask in this build's `BACKLOG.md` naming any citation no unit of this
  build resolves. NOT OBSERVED by a criterion: its output is a ledger line and an ask, read at the
  close, when every listed unit has landed its row.

## 3. Non-goals (OUT)

- Each later point's `[[point]]` row and its adapters: the unit that owns the point writes them
  (units 6, 10, 13, 14, 19, 25, 44, 48, 55, 59).
- The `grant` field's shape and its check: TOOL-dWellOiledMachine-17.
- `check_value`'s `registry` arm resolving a registered name: the policy kit reading
  `points.toml` would require the runtime kit, which requires the policy kit; no clause of this
  unit states the arm.
- Hook purposes, and the review of every point purpose: TOOL-dWellOiledMachine-22, which adds
  `purpose` to the fragments and reviews every member's. S5's seed rows carry only the purposes
  their cited records already state.
- A `.json` arm in the purpose check, which a `#purpose` hook source would need (§8 F4).
- The agent-cap entry, wired by settings-merge's own block and by no fragment
  (`tools/govkit/entries/settings-merge.kit.toml:22`): it joins the `hook` namespace when unit 10
  makes it a pack.
- How the citation extractor bounds a token: PLAY-dOrderedCharter-19's, which the `kit` namespace's
  `kit.toml` meets as `hook.sh` meets this one; AC6 observes the result.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-1` — `point.spawn-backends`, whose contract S5 writes as a `[[point]]` row
- **consumes-from** `TOOL-dWellOiledMachine-16` — `point.journal-readers`, whose contract S5 writes as a `[[point]]` row
- **hands-off** `TOOL-dWellOiledMachine-22` — `points.toml`, whose `purpose` fields and the fragments' the review fills; the `hook` row's `purpose-source` is path-only (§8 F4), so the purpose arm grades no fragment's field until a unit moves it to `#purpose` with a `.json` arm
- **hands-off** `TOOL-dWellOiledMachine-17` — `points.toml`, whose `[[adapter]]` rows gain `grant` and its check
- **hands-off** `TOOL-dWellOiledMachine-14` — `points.toml`, where `point.harness-adapters` and its adapter rows register
- **hands-off** `TOOL-dWellOiledMachine-13` — `points.toml`, where `point.host-adapters` and its adapter rows register
- **hands-off** `TOOL-dWellOiledMachine-10` — `points.toml`, where `point.hook-packs` registers, and the `hook` namespace its packs are tagged in
- **hands-off** `TOOL-dWellOiledMachine-55` — `points.toml`, where the lease-store, doorbell and offer-source points register
- **hands-off** `TOOL-dWellOiledMachine-44` — `points.toml`, where `point.memory-mirrors` and its stand-in adapter register
- **hands-off** `TOOL-dWellOiledMachine-6` — `points.toml`, where `point.command-adapters` and its adapter rows register
- **consumes-from** external — PLAY-dOrderedCharter-19's `namespaces.toml`, `tag_index.py` and `gov_tag.py check`, and PLAY-dOrderedCharter-16's `layers.toml`; specced and unbuilt at this base

- **hands-off** `TOOL-dWellOiledMachine-19` — `points.toml`, where S3 adds the `point.role-harnesses` row and its three adapter rows
- **hands-off** `TOOL-dWellOiledMachine-25` — `points.toml`, where S6 adds the `point.actor-kinds` row
- **hands-off** `TOOL-dWellOiledMachine-48` — `points.toml`, where S7 adds the `point.notification-adapters` row
- **hands-off** `TOOL-dWellOiledMachine-59` — `points.toml`, where S1 adds the `point.cadence-items` row and its adapter rows register
- **hands-off** `TOOL-dWellOiledMachine-79` — the leg this unit adds (finding 55), which the spec audit's minors batch repairs
## 4. Design

### Data model

```toml
# tools/playbook/namespaces.toml, beside PLAY-dOrderedCharter-19's and -10's rows
[[namespace]]
ns = "hook"
owner = "dWellOiledMachine"
layer = "layer.runtime"
source = "every tracked *.fragment.json, hook.<name> at its name line"
extractor = "tag_index:extract_hook"
role = "describes"
purpose-source = "{prefix}/settings-merge.py"
join-armed-by = "dWellOiledMachine"
minted = "anywhere"

[[namespace]]
ns = "point"
owner = "dWellOiledMachine"
layer = "layer.runtime"
source = "{prefix}/runtime/points.toml"
extractor = "tag_index:extract_point"
role = "describes"
purpose-source = "{prefix}/runtime/points.toml#purpose"
join-armed-by = "dWellOiledMachine"
```

```toml
# tools/runtime/points.toml
[[point]]
name = "point.spawn-backends"
purpose = "a way to start a role agent"
contract = "a backend turns one single-agent act's work order into a launch whose process returns the act's return as structured_output (TOOL-dWellOiledMachine-1 S3)"

[[adapter]]
point = "point.host-adapters"
name = "os-scheduler"
tenancy = "local"
retention = "none"
region = "local"
grant = { service = "local", scopes = [], secret = "anonymous" }   # unit 17's field
```

### Why one registry for points

A point needs a contract, a purpose and its adapters (I4); a `layers.toml` `declares` word is a
name alone. Declaring a point once, in `points.toml`, and reading the layer's word as a citation of
it keeps one fact in one place and lets the existing `resolves` check be the join (§8 F1). The
`resolves` check grades `span` rows alone (`tools/playbook/tag_index.py#read_population`), and the
one extractor that writes them reads Markdown alone (`#extract_citations`), so no `declares` word is
a citation until `extract_point` writes it as a `span` row (§8 F3).

### The hazard measured

`git grep -ohE` over tracked `.md`, `.py`, `.sh`, `.js`, `.toml` and `.json`, 2026-10-26, finds 28
distinct `point.<seg>` tokens: 14 are this build's runtime points; 13 name layer points in other
builds' specs and records, which S5's seed covers where `layers.toml` declares them and S6 lists
where it does not; and one, `point.md`, is a file name, the AC6 hazard again. With
a word boundary before the namespace word only, `hook.` precedes file names (`hook.sh`,
`hook.fragment.json`) about 40 times and `hook.js` 139 times inside names like `procmon-hook.js`.
PINNED at that date; the pass re-derives both counts with the same grep before S6.

### Inventory

| Minted | Kind | Home |
|---|---|---|
| `hook`, `point` | namespace rows | `tools/playbook/namespaces.toml` |
| `extract_hook`, `extract_point` | extractors | `tools/playbook/tag_index.py` |
| `read_points`, `check_points` | functions | `tools/runtime/points.py` |
| `check` | CLI verb | `points.py` |
| `local`, `project`, `shared` | `tenancy` values | `tools/runtime/points.py` |
| `hook-member`, `point-member`, `layer-point`, `hook-filename` | fixture plants | `tools/playbook/gov_tag.py` |
| `runtime points registry` | gate leg | `[[gate_leg]]` row of `tools/runtime/kit.toml` |

### Files touched (estimate)

- `tools/playbook/namespaces.toml` — S1, S3
- `tools/playbook/tag_index.py` — S2, S3, `ROW_TAG_KEYS`
- `tools/playbook/gov_tag.py` — the four fixture plants
- `tools/playbook/adopt-playbook.sh` — the four plants' rows, which §7's first `New arm:` line names
- `tools/runtime/points.toml` — S4, S5 (new)
- `tools/runtime/points.py` — S4 (new)
- `tools/runtime/selftest.py` — the arm in §7
- `tools/runtime/kit.toml` — the `runtime points registry` leg's declaration
- `tools/runtime/README.md`, `help/tags.md` — the two namespaces and the registry

`tools/gate-legs.json` is the factory's render of the leg's declaration (S4).

### Alternatives rejected

- **The extractor declaring points from both `points.toml` and `layers.toml`.** Two declaring
  sources for one namespace, and a `layers.toml` word has no field for the purpose
  PLAY-dOrderedCharter-22 S2 grades. `extract_point` does read `layers.toml` (§8 F3), but only for
  `span` rows, which are citations and never declarations; its `tag` rows, the declarations, come from
  `points.toml` alone, so the namespace keeps one declaring source.
- **Runtime points written into `layer.runtime`'s `declares`.** The array holds names only, so the
  contract and adapters would still need a second home.

## 5. Production-readiness checklist

- security — the registry holds names, shapes and `grant` references, never a secret value; unit
  17 grades the reference.
- perf / scale — two extractors over a dozen fragments and one small TOML file.
- error / empty / loading states — an empty namespace prints `unarmed`, as every namespace does
  (PLAY-dOrderedCharter-10 S4); a malformed registry row is a finding naming it.
- observability — `points.py check` lines; the namespaces' counts in `gov_tag.py check`'s summary.
- risks — citations of points whose rows land later read red until their units land (S6); a
  token-boundary rule that reads `hook.sh` as a citation reds AC6.
- testing — the criteria of §6 and the arms in §7.
- migration — none: a new file and two new rows.
- user docs — `help/tags.md` gains the two namespaces and where a point registers.

## 6. Acceptance criteria

- **AC1** — When `python gov_tag.py --fixture --plant hook-member` runs, a fixture fragment named
  `scratch-guard` yields `hook.scratch-guard`, and `show hook.scratch-guard` returns its row at the
  fragment's path; a second fixture fragment, under a kit whose `kit.toml` names the fixture's
  expansion layer `layer.exp`, yields its member while the fixture's `hook` row names the core
  `layer.instruction` with `minted = "anywhere"`, and `check` prints no `owned` line for it; and no
  `tags: purpose` red names the `hook` namespace.
  Red when: `extract_hook` yields nothing and the empty namespace reads green, or the second
  fragment's member draws an `owned` red, or the hook row's `purpose-source` draws a `purpose` red.
- **AC2** — When `--plant point-member` runs, `show point.spawn-backends` returns the fixture
  registry's row, a tracked document citing `point.nowhere` makes `check` exit 1 naming it, and no
  `tags: purpose` red names `point.spawn-backends`, whose fixture row carries a `purpose`.
  Red when: the unregistered citation passes, or the purpose arm reads the row as lacking `purpose`.
- **AC3** — When `python points.py check` runs over this tree's `points.toml` it exits 0; over a
  copy whose adapter names `point.nowhere`, and over one holding `point.spawn-backends` twice, it
  exits 1 naming the row each time.
  Red when: either copy exits 0.
- **AC4** — When `points.py check` runs over copies whose adapter carries `tenancy = "global"`,
  `retention = "30"` or `region = "EU West"`, each exits 1 naming the field.
  Red when: any of the three exits 0.
- **AC5** — When `--plant layer-point` runs, a fixture `layers.toml` beside the fixture registry,
  declaring `point.memory.record-home` on a core row, makes `check` exit 1 naming it at that
  file's `declares` line while the points registry lacks its row, and exit 0 once the row is added;
  a `uses` word naming `point.memory.nowhere` on the fixture's expansion row `layer.exp` adds no `point` red.
  Red when: the declared word with no row passes, or the `uses` word is graded.
- **AC6** — When `--plant hook-filename` runs, a tracked document naming `procmon-hook.js` and
  `hook.sh` in prose and in backticks adds no unresolved citation in the `hook` namespace.
  Red when: a file name is read as a `hook` citation.
- **AC7** — When `grep -n -A16 "runtime points registry"` runs over the runtime kit's `kit.toml`, it
  prints a `[[gate_leg]]` row whose `enforces` holds `principle.p16`; and `python leg_factory.py --check`
  exits 0 with that row declared.
  Red when: the leg is in the manifest with no declaration, or its declaration carries no `enforces`.

## 7. Gates

`govkit acceptance matrix` · `playbook render selftest` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `runtime selftest`

The broad guard `{prefix}/` leaves the line by the checker's floor; the bar at the close runs it.

New arm: tools/playbook/adopt-playbook.sh · covers AC1 AC2 AC5 AC6 · the playbook-render selftest runs `gov_tag.py --fixture` under the four new plants · none
New arm: tools/runtime/selftest.py · covers AC3 AC4 · registry copies with a dangling adapter, a duplicate point and each malformed adapter field · none
New arm: tools/runtime/points.py check · covers AC3 · the `runtime points registry` leg over the tree's own registry, staged by a dangling adapter row · none

## 8. Open questions

- **F1 — Where is a point declared?** (a) In `tools/runtime/points.toml` alone, a `layers.toml`
  `declares` word seeded as a row and read as a citation of it, through the reader F3 names; (b) the `point` extractor reading
  both files; (c) runtime points added to `layer.runtime`'s `declares`. (b) gives one namespace two
  declaring sources and leaves layer points with no purpose field, which PLAY-dOrderedCharter-22 S2
  reds; (c) still needs a second home for contracts and adapters. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, the most capable option: one declaration per point, its contract,
  purpose and adapters together, and the existing `resolves` check joining the layer words.
  widens: none · relaxes: none
- **F2 — Which principle does `runtime points registry` enforce?** No v2 `[enforcement]` row names
  `cl-dClosedLoop-0298`, so the tag cannot be read off the clause. Options: (a) `principle.p16`,
  extension kinds a closed set with a gate over each one's whole population, which the registry check
  over every point and adapter row is; (b) `principle.p36`, harness adapters registered with capability
  rows, which covers only the harness points. (b) is one population of several the leg grades.
  Recommendation: (a). RESOLVED (owner, 2026-10-29): (a) `principle.p16`.
- **F3 — Which reader turns a `layers.toml` `declares` word into a citation?** F1 assumed the
  `resolves` check joins the words. It does not: `check_resolves` and `check_namespace_joins` grade
  the `span` rows `read_population` selects (`tools/playbook/tag_index.py#read_population`), whose
  one writer, `extract_citations`, reads nothing outside `.md` (`#extract_citations`), and
  `check_layers.py` never reads `namespaces.toml`. Options: (a) `extract_point` yields one `span`
  row per `declares` word of the `layers.toml` beside the registry, at the word's line, besides its
  `tag` rows from `points.toml`; (b) a TOML arm in `extract_citations` for that file, which breaks
  its stated contract that nothing outside `.md` is read; (c) `extract_layer`, the `layer`
  namespace's extractor, which already reads the file (`#extract_layer`), yields the spans, so a
  PLAY-dOrderedCharter extractor's rows move for a namespace this unit registers. All three meet
  AC5, and all three re-parse the same blobs, since every extractor of `tag_index.py` takes one
  module version (`#derive_extractor_versions`). `uses` words are read under none: `check_point`
  already reds a `uses` word that no one core row declares (`tools/playbook/check_layers.py#check_point`),
  so a `uses` word joins a row through its `declares` word, and reading it would grade one fact
  twice. Recommendation: (a). It squares with §4 "Alternatives rejected": the declaring source stays
  `points.toml` alone, and `layers.toml` gives citations, never declarations. RESOLVED (agent,
  2026-12-05, delegated): (a), rung 3, the tie-break: no open question, and the change stays in this
  unit's own extractor, reusing `_read_kit_file`, where (b) reopens another build's stated contract
  and (c) another build's extractor. widens: none · relaxes: none
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Where does the `hook` row read its members' purpose?** S1 named
  `tools/settings-merge.py#purpose`. A `<path>#<field>` source grades only the members at that path
  and reds one whose members all sit elsewhere ("holds none of its members"), and every hook member
  sits at a `*.fragment.json` path; a `#<field>` source reds a member in any file other than `.toml`,
  `.py` or `.md` (`tools/playbook/tag_index.py#check_namespace_purpose`). Options: (a) the plain path
  `{prefix}/settings-merge.py`, the fragment schema's reader, printed path-only and never red;
  (b) `#purpose` with a `.json` arm in the purpose check reading each fragment's top-level
  `purpose`, which reds all the fragments until TOOL-dWellOiledMachine-22 writes the fields,
  unless this unit writes them, §3's non-goal; (c) the source as S1 spelled it, red at once, and
  still red after unit 22, since no arm reads a `.json` field. (b) and (c) fail the `tags (the
  resolver's checks)` leg at this unit's pass, M3's veto 1, so neither is admitted. RESOLVED (agent,
  2026-12-05, delegated): (a), rung 1, the one option left by veto 1; a `.json` arm and the move
  to `#purpose` can land with or after unit 22, which fills the fields (Edges).
  widens: none · relaxes: S1's hook purposes, which no arm of this unit grades
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F5 — Which layer owns the `hook` namespace's members?** S1 puts `hook` on `layer.runtime`, a core
  layer whose definition names the hooks (`tools/playbook/layers.toml`), and `check_owned` reds a tag
  of a core namespace minted by a source in a kit whose descriptor names an optional or expansion
  layer (`tools/playbook/tag_index.py#check_owned`). `tools/memory-recall/recall-opened.fragment.json`
  sits in a kit on the optional `layer.memory.recall`, so the arm reds permanently. Options:
  (a) `minted = "anywhere"` on the row, TOOL-dTotalRecall-114 S26's provision, which the registry's
  header documents and the `feature` and `marker` rows use: any kit's fragment mints its own hook,
  which is what a fragment is; (b) that fragment excluded from `extract_hook`, which drops a real
  hook, leaves its citations unresolved, and reads an exemption as coverage; (c) a non-core layer for
  the row, which the arm never grades but which misstates the hooks' layer, where any other core
  layer reds the same. (b) fails S2's one
  member per tracked fragment. RESOLVED (agent, 2026-12-05, delegated): (a), rung 1, the registry's
  own provision for a namespace any kit mints, and the two rows that already use it; the `owned`
  arm passes over `hook`, which loses nothing it could grade, since every layer's kit ships hooks.
  widens: none · relaxes: the `owned` arm over the `hook` namespace
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-28 · §2 S4, §4 Inventory and Files touched, §6 AC7, §8 F2 · the leg is declared once
  with `enforces` (F2, open) and the manifest rendered from it, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 57.
- rev-4 · 2026-10-29 · §2 S4 · §6 AC7 · §8 F2 · F2 resolved by the owner to (a), `principle.p16`, by the brief
  `prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md`; the tag is written into the
  leg's `[[gate_leg]]` row and AC7.
- rev-5 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-6 · 2026-12-05 · §2 S1 S2 S3 S4 S5 S6 · §3 · Edges · §4 Data model, Why one registry for points, Files touched, Alternatives rejected · §6 AC1 AC2 AC5 · §8 F1 F3 F4 F5 · §10 · the builder's divergence at 341f2725d: F3 names `extract_point`'s `span` rows as the reader of a `declares` word, F4 makes the hook purpose source path-only, F5 puts `minted = "anywhere"` on the hook row; `ROW_TAG_KEYS` gains `point`, the fragment count is DERIVED, a hook member's kind is `tag`, the stale `leg_factory.py` fallback goes, the seed rows carry cited purposes, and `adopt-playbook.sh` joins the files touched, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-20-divergence-brief.

## 10. Reuse audit

The seams extended: PLAY-dOrderedCharter-19's registry, extractor table and `check` verb, and its
fixture's plant list as PLAY-dOrderedCharter-10 S8 extends it; the fragment reader's field set
(`tools/settings-merge.py#load_fragment`, `#_FRAGMENT_KEYS`); layer-runtime `[extend]`'s table and
the layer-expansions record's `[core-points]` table for the seed rows' purposes; the registry's
`minted` key (`tools/playbook/tag_index.py#check_owned`), `ROW_TAG_KEYS`, and the path helpers
`_read_kit_file` and `_read_tool_file` the other extractors read their files through; and
`check_layers.py`'s `check_point`, which already joins each `uses` word to its `declares` word. `python tools/codebase-map/reuse_lookup.py "register a tag namespace and extract its
members from fragment files"` ranked `extract` (`tools/lexicon/lexicon.py`), `extract_row`,
`extract_run_facts` and other `extract`-stem names: none reads fragments or tags, and no point
registry exists in source or in any spec (scout B: `grep "points.toml\|[[point]]"` over every spec
returned nothing), so no existing seam fits the registry itself. Where scout and source differ:
scout B's I4 leaves the adapter fields' shapes open; S4 fixes them, and units 13 and 14 already
write `tenancy`, `retention` and `region` "as I4 spells them".

Recall terms used: `python tools/memory-recall/query.py "how is a tag namespace registered with its extractor" --terms "tag namespace registry namespaces.toml extractor hook point fragment name gov_tag citation shape check"`
