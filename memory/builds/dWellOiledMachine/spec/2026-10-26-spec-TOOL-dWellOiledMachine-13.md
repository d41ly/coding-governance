# TOOL-dWellOiledMachine-13 — the scheduler's host adapters, the OS scheduler first, and per-period cadence witnesses

**Status:** CLOSED · rev-4 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 8 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0291@80055ca5 whole
**Carries:** node:point.host-adapters

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-61 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-13-deviation-131.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-13-deviation-131.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-13-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-13-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-13-deviation-1321.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-13-deviation-1321.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-13-deviation-1322.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-13-deviation-1322.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-13-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-13-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The scheduler has one host today, the node tick an adopter registers by hand as `gov-resume-tick`,
and nothing names it as a host: `run.host` lists literal names (the catalogue key `run.host`)
that no registry backs, and a cadence item keyed by its period has no witness, so a node that wakes
late cannot tell that another already ran the period (gap-rt-15, gap-register:280). This unit
registers the host adapters at `point.host-adapters`, the OS scheduler first, and gives every cadence
period a witness on its lease ref that is read before the lease is taken and again after.

## 2. Scope (IN)

- **S1** — The point (I4): the `[[point]]` row `name = "point.host-adapters"` in
  `tools/runtime/points.toml`, `purpose` "where the supervisor and its sessions run" (layer-runtime
  `[extend]`), a string of one line, within the 120-byte bound
  `tools/runtime/points.py#check_points` enforces through `PURPOSE_MAX_BYTES`, `contract` this spec's S2
  and S3. Observed by AC1.
- **S2** — The two host adapter rows, `[[adapter]]` with `point = "point.host-adapters"`:
  `os-scheduler` and `requesting-node`, both the node tick (layer-runtime `[schedule]`, "os-scheduler
  and requesting-node are the node tick"). Each carries `tick = "gov-resume-tick"`, the task name the
  tick is registered under (`tools/unattended/README.md#the-resume-tick--registration-is-the-owners`); `remote-time`, how a node reads the
  remote host's clock through this adapter, one of the closed list `REMOTE_TIME_READERS` in
  `tools/runtime/hosts.py`, `http-date` or `none`, both rows `http-date`; `grant = { service = "local",
  scopes = [], secret = "anonymous" }`; and `tenancy`, `retention` and `region` as I4 spells them.
  Both rows pass `tools/runtime/grants.py#check_adapter_grant` as written: an `anonymous` secret with no
  scopes declares no probe. Observed by AC1.
- **S3** — The row check, `check_host_row(row)` in `hosts.py`: it refuses a host row with no `tick`, a
  `remote-time` outside `REMOTE_TIME_READERS`, and any string field in which `tools/runtime/redaction.py#scan_secrets` finds a
  span, so a host whose URL or command carries a credential is refused at registration. `python
  hosts.py --check` runs it, and TOOL-dWellOiledMachine-17's `tools/runtime/grants.py#check_adapter_grant`, over every host
  row, exit 1 on a refusal naming the row. Observed by AC2.
- **S4** — Readiness: `python hosts.py ready <name>` asks the one tick probe, `read_tick_registration`
  (`tools/unattended/lib-unattended.sh#read_tick_registration`), through `bash`, and prints `host — <name> · ready`
  (exit 0), `host — <name> · not registered` (exit 1) or `host — <name> · could not ask · <TR_WHY>` (exit
  2). It never reads "could not ask" as either answer. A name with no row exits 2 naming the registry.
  Observed by AC3.
- **S5** — The period key, `derive_period(kind, at)` in `tools/runtime/cadence.py`: `weekly` gives the
  ISO week, `2026-W44`, through `date.isocalendar()`, `daily` the ISO date, `2026-10-26`, both of the
  UTC instant `at` (layer-runtime `[schedule]`, "ISO week or date"). The key is the `<period>` segment of
  `refs/gov/leases/run/<cadence>/<period>` (TOOL-dPlacedRequest-1 S1, TOOL-dPlacedRequest-18 S1).
  Observed by AC4.
- **S6** — The per-period witness, `run_cadence_period(cadence, period, argv)` in `cadence.py`, run as
  `python cadence.py run <cadence> --period <key> -- <argv>`. The witness is the lease record on
  `refs/gov/leases/run/<cadence>/<period>` whose status reads `landed`. In order: (1) read the lease
  through `unattended.sh --claims`; a `landed` record prints `cadence — <cadence> <period> ·
  witnessed by <fleet-tag>` and runs nothing; (2) take it with `unattended.sh --lease acquire run
  <cadence> <period>` (TOOL-dPlacedRequest-1 S5); a refusal or a lost compare-and-swap prints
  `cadence — <cadence> <period> · held by <holder>` and runs nothing; (3) read again: when the record
  the take parented on reads `landed`, a witness appeared between the read and the take, so it
  releases `--as landed`, keeping the witness, and runs nothing; (4) run `argv`; (5) on exit 0 release
  `--as landed`, the period's witness; on any other exit release with no `--as`, a hand-over, so the
  next wake runs the period again. Observed by AC5, AC6 and AC7.
- **S7** — `help/runtime.md` gains a section on host adapters, `hosts.py ready` and the cadence witness
  lines. Observed by AC8.

## 3. Non-goals (OUT)

- The `run.host` key's reader and the launch it steers: TOOL-dWellOiledMachine-6 owns
  `policy-key.run.host`; this unit registers the names its catalogue row's `registry` admits.
- `session-start`, which `maintain.host` and `kits.host` name, and `cloud-routine`, an integrations
  adapter used once a routine shows a green bar (layer-runtime `[schedule]`): the builds owning those
  keys, dTendedCadence and dShippedRelease, register them at this point.
- Whether a host can write custom refs and which auth class it needs: TOOL-dWellOiledMachine-55 adds
  `custom-refs`, `auth-class` and `fallback` to host rows and to `check_host_row`.
- The cadence items themselves, their point and their budget: TOOL-dWellOiledMachine-59. This unit
  runs one period of one argv; which items run at the tick is that point's.
- Reading the remote host's time: TOOL-dWellOiledMachine-15 implements the `http-date` reader S2's rows
  name.
- An event wait woken by its record (layer-runtime `[schedule]`, "An item can wait on an event"):
  TOOL-dWellOiledMachine-18.
- Retiring in-session cron: TOOL-dWellOiledMachine-28 dissolves the unattended kit's keepalive.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-20` — `points.toml` and its check `tools/runtime/points.py#check_points`, where S1 and S2 add the `point.host-adapters` rows; built
- **consumes-from** `TOOL-dWellOiledMachine-17` — `tools/runtime/grants.py#check_adapter_grant`, which S3 runs over every host row, and the redaction table under `tools/runtime/redaction.py#scan_secrets`, which refuses a host adapter row carrying a token-shaped field; built
- **hands-off** `TOOL-dWellOiledMachine-15` — `point.host-adapters`, whose rows' `remote-time` reader that unit implements
- **hands-off** `TOOL-dWellOiledMachine-59` — `point.host-adapters`, the hosts a cadence item's host key names
- **hands-off** `TOOL-dWellOiledMachine-55` — `point.host-adapters`, whose host rows and `check_host_row` that unit extends with a host's ref and auth fields
- **hands-off** `TOOL-dWellOiledMachine-6` — `point.host-adapters`, whose `hosts.py ready` the supervisor asks for the host `run.host` names
- **hands-off** `TOOL-dWellOiledMachine-79` — `cadence.py`'s `derive_period` (finding 26), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- The tick probe asks `schtasks //query //tn gov-resume-tick` under MSYS and the crontab listing
  elsewhere, and returns 0, 1 or 2 with `TR_WHY` (`tools/unattended/lib-unattended.sh#read_tick_registration`).
- `run.host` admits `requesting-node`, `os-scheduler` and `cloud-routine` and names "another registered
  host" as a registry no reader consults (the catalogue key `run.host`,
  `tools/policy/policy.py#check_value`).
- The run lease's grammar is `refs/gov/leases/run/<cadence>/<period>`, any tag-grammar cadence
  (TOOL-dPlacedRequest-1 S1, TOOL-dPlacedRequest-18 S1), and a cadence run lease keeps today's terminal
  take rather than reading as a tombstone (TOOL-dPlacedRequest-16 S3), so the witness must be read
  before the take: the lease verbs alone would take a `landed` period and run it again.
- The only heartbeat audit is per slug, not per period (`tools/unattended/unattended.sh#print_task_audit`).

### The witness run

```
read lease run/<c>/<p> ── landed ──▶ witnessed, run nothing
        │ none, released or stale
acquire (CAS, epoch+1) ── refused or lost ──▶ held, run nothing
        │ taken
parent landed? ── yes ──▶ release --as landed, run nothing
        │ no
run argv ── exit 0 ──▶ release --as landed      (the period's witness)
        └── else ────▶ release                  (hand-over; the next wake runs it)
```

Two supervisors released together on one period: the compare-and-swap lets one take; the other's step
2 loses, or its step 3 finds the landed parent. One run, one witness.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_host_row` | function, `tools/runtime/hosts.py` | `py.function`, `check`, OK |
| `check_host_ready` | function, `hosts.py`, the `ready` subcommand | `py.function`, `check`, OK |
| `REMOTE_TIME_READERS` | constant, `hosts.py` | none |
| `derive_period` | function, `tools/runtime/cadence.py` | `py.function`, `derive`, OK |
| `run_cadence_period` | function, `cadence.py`, the `run` subcommand | `py.function`, `run`, OK |
| `tick`, `remote-time` | host `[[adapter]]` row fields | none |

### Migration

None: no host row and no cadence lease exist at HEAD, and the hand-registered `gov-resume-tick` task
is the tick both rows name, unchanged.

### Files touched (estimate)

- `tools/runtime/hosts.py` — S2's list, S3, S4 (new)
- `tools/runtime/cadence.py` — S5, S6 (new)
- `tools/runtime/points.toml` — S1, S2
- `tools/runtime/selftest.py` — the arms in §7
- `help/runtime.md` — S7

### Alternatives rejected

- **A separate witness ref beside the lease.** It doubles the writes and needs its own compare-and-swap;
  the lease's terminal record already says the period ran, at the epoch the take fenced.
- **Reading a `landed` cadence lease as a tombstone.** TOOL-dPlacedRequest-16 S3 keeps the terminal
  take for run leases on purpose; S6 reads the witness instead of changing a parent's rule.
- **Week numbers through `strftime("%U")`.** It counts Sunday weeks from 00; the design names ISO
  weeks.

## 5. Production-readiness checklist

- security — host rows are scanned for credential shapes at registration (S3); rows are `anonymous`.
- perf / scale — one lease read, one compare-and-swap and one release per period per node.
- error / empty / loading states — "could not ask" is its own exit; a run that fails hands the period
  over rather than witnessing it.
- observability — each outcome prints one `cadence —` or `host —` line naming the period and holder.
- risks — the period is read on this node's clock, so two nodes skewed across a period boundary may
  key one wake to two periods; TOOL-dWellOiledMachine-15's offset narrows it, and the witness keeps
  either period to one run.
- testing — the arms in §7, the cadence cases over two fixture clones of one bare remote.
- migration — none.
- user docs — `help/runtime.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `grep -c 'point = "point.host-adapters"'` runs over the runtime kit's `points.toml` it
  prints `2`, and the file holds the `[[point]]` row `name = "point.host-adapters"`.
  Red when: either host row or the point row is absent.
- **AC2** — When `python hosts.py --check` runs over the shipped rows it exits 0; over a fixture row
  with no `tick`, one whose `remote-time` reads `ntp`, and one whose `tick` carries a generated
  `https://user:<token>@host` shape, it prints three refusals and exits 1.
  Red when: the credential-shaped row passes.
- **AC3** — When `python hosts.py ready os-scheduler` runs with a stub `crontab` on PATH listing
  `resume-tick` it prints `ready`; with the stub listing nothing, `not registered` and exit 1; with no
  `crontab` and no `schtasks` on PATH, `could not ask` and exit 2.
  Red when: the missing command reads `not registered`.
- **AC4** — When `python cadence.py period weekly --at 2026-10-26T00:00:00Z` runs it prints
  `2026-W44`; with `--at 2026-12-31T12:00:00Z` it prints `2026-W53`; `daily` at the first instant
  prints `2026-10-26`.
  Red when: the week is counted from Sunday or from 00.
- **AC5** — When clone A runs `python cadence.py run nightly-audit --period 2026-W44 -- <stub>` against
  a fixture bare remote, the stub's marker file gains one line and the remote's
  `refs/gov/leases/run/nightly-audit/2026-W44` reads `landed`; when clone B then runs the same command,
  it prints `witnessed` and the marker file still holds one line.
  Red when: B runs the stub a second time.
- **AC6** — When clone B reads the lease before A releases it and takes it after, B's step 3 finds the
  landed parent and prints `witnessed`, the marker holding one line; when two clones start together,
  one run and one `landed` record result.
  Red when: the marker holds two lines.
- **AC7** — When no record exists for `2026-W45`, the first wake runs the stub; when the stub exits 1,
  the lease reads `released`, and the next wake runs it again.
  Red when: an absent record reads `witnessed`, or a failed run is witnessed.
- **AC8** — When `grep -n "point.host-adapters"` runs over the runtime kit's help page, `runtime.md`,
  it finds S7's section.
  Red when: the page does not name the point.

## 7. Gates

`lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/selftest.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 · two fixture clones of one bare remote under the system temp dir, a stub argv writing a marker, staged against a `run_cadence_period` stubbed to skip its first read and its parent check · none

## 8. Open questions

- **F1 — What is the per-period witness?** Options: (a) a separate witness ref written after each run;
  (b) the lease record's own terminal status on the period's lease ref, read before the take and
  again after. (a) adds a second write and a second fence to keep consistent. Recommendation: (b).
  RESOLVED (agent, 2026-10-26, delegated): (b), rung 1, layer-runtime `[schedule]` ("The supervisor
  consults that witness before it takes the cadence lease, and again after") with the brief's
  "per-period cadence witnesses on `refs/gov/leases/run/<cadence>/<period>`".
- **F2 — Which host adapters register in this build?** Layer-runtime `[schedule]` names four:
  os-scheduler, requesting-node, session-start and cloud-routine. session-start needs a session's
  binding (TOOL-dWellOiledMachine-12, order 17) and serves only `maintain.host` and `kits.host`, both
  later builds' keys; cloud-routine is an integrations adapter. Recommendation: the two node-tick
  hosts, `run.host`'s own. RESOLVED (agent, 2026-10-26, delegated): os-scheduler and requesting-node,
  rung 3, the brief's "the OS scheduler first"; the other two register with their keys' builds.

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-05 · §1, §2 S1, S2, S3, S4, §3 Edges, §4, §7, §10 · re-cited at the built base: S1's purpose within `check_points`' byte bound, S2's rows passing `check_adapter_grant`, `scan_secrets` in `redaction.py`, the edges on TOOL-dWellOiledMachine-20 and TOOL-dWellOiledMachine-17 built, every bare line citation as a symbol, heading anchor or catalogue key, and the `runtime points registry` leg, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.

## 10. Reuse audit

The seams extended are the tick probe `read_tick_registration`
(`tools/unattended/lib-unattended.sh#read_tick_registration`), which S4 asks rather than re-deriving, and the lease
verbs of TOOL-dPlacedRequest-1 S5, which S6 calls rather than writing a ref itself. `python
tools/codebase-map/reuse_lookup.py "a scheduler host adapter and a per-period cadence witness"`
ranked `read_host_name`, `run_ask_witness` and affordance prose by name stem; none keys a run by its
period, so no existing seam fits the witness, the evidence being that list and `print_task_audit`'s
per-slug audit (`tools/unattended/unattended.sh#print_task_audit`). Where scout D's row and source disagree: none; its
`read_tick_registration` and README lines hold at HEAD.

Recall terms used: `python tools/memory-recall/query.py "how does a cadence run know another node
already ran its period" --terms "cadence lease period witness os-scheduler gov-resume-tick host adapter
node tick run.host schtasks crontab"`
