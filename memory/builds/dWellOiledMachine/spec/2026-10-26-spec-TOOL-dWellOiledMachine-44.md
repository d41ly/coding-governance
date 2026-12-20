# TOOL-dWellOiledMachine-44 — the memory-mirror point: a stand-in adapter fed from the change feed, four reads that consult it, and every verdict computed locally

**Status:** CLOSED · rev-9 · 2026-12-16 · node a · Tier-2 · base 0689e7fa · streams tooling · order 57 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0322@a00b6c23 whole
**Carries:** node:point.memory-mirrors
**Carries:** node:policy-key.memory.mirror

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-44-deviation-441.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-44-deviation-441.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-44-deviation-442.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-44-deviation-442.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-44-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-44-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dWellOiledMachine-44-widen-55.md](../build/2026-12-16-build-TOOL-dWellOiledMachine-44-widen-55.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1459.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1459.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1460.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1460.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1461.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1461.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1462.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1462.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1463.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1463.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1464.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-44-deviation-1464.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-3-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-3-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-4-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-4-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief.md) | journal | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-44-payload-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-44-payload-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Multi-node concurrent builds have no real-time shared memory: a node sees another's records only
after a fetch at its read points, and nothing gives a real-time store a place to plug in
(gap-mem-46, `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-gap-register.md@cd15c089:229`).
The owner's NT-14 asks for that place now, git staying the store of record and every verdict computed
locally (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md@9bf3b4c9:1372`). This unit declares the memory-mirror point, its
adapter protocol and `memory.mirror`'s registered names; ships a stand-in adapter that receives the
change feed as it is written; extends four reads, `record show`, `record find`, the mail notice and
the card's pointers, to consult it where the local git lacks what it holds and to fall back to git
and the local index when it is absent; and holds every verdict, `next` answer, gate and transition
output byte-equal with the mirror on and off.

## 2. Scope (IN)

- **S1** — The point (I4): the `[[point]]` row `name = "point.memory-mirrors"` in
  `tools/runtime/points.toml`, `purpose` "a backend that receives the change feed in real time and
  answers other nodes' reads, git staying the store of record" (layer-runtime's `[extend]` row,
  `memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-runtime.md@c7422838:871`),
  `contract` the adapter protocol: an `[[adapter]]` row's `run` argv reads one JSON request per line
  on stdin and writes one JSON answer per line, for five verbs.
  - `put` carries one change-feed event, its six fields (TOOL-dPlacedRequest-13 S1), and its payload.
    For a `refs/gov/*` event the payload is `message`, the commit message as `git log -1
    --format=%B <commit>` prints it; a deletion, whose commit field is all zeros, carries an empty
    `message`.
  - For a `kind=record` event the payload is `path` and `bytes`. `path` is the record's tracked path,
    the first entry of `git ls-tree -r <commit>` under the memory root
    (`tools/lib/gov-feed.sh#read_record_root`) whose object is the event's blob; `bytes` is that
    blob's base64 bytes. A deletion, whose blob field is `-`, carries `path` `-` and empty `bytes`,
    and `-` lies under no path prefix.
  - `get <ref-prefix>` answers every held `refs/gov/*` event under the prefix in `seq` order.
  - `scan <path-prefix>` answers the newest held record event per path under the prefix.
  - `dump` answers every held event in `seq` order, and `reset` empties the store.
  Observed by AC1, AC2, AC8.
- **S2** — `memory.mirror` (`policy-key.memory.mirror`, the `memory.mirror` row of
  `tools/policy/catalogue.toml`, default `none`): the row keeps its values, default and owner, and its
  `registry` text becomes the point tag `point.memory-mirrors`, so `check_value`'s registry arm
  (TOOL-dWellOiledMachine-55 S7, `tools/policy/policy.py#check_value`) admits a name an `[[adapter]]`
  row at this point names and refuses any other. `mirror.py` reads it by running `<sys.executable>
  <policy kit>/policy.py get memory.mirror` as a bounded subprocess, the policy kit found through the
  inline `resolve_kit_dir` (canonical `tools/lib/resolve_kit_dir.py#resolve_kit_dir`), since a kit
  imports no sibling kit
  (`memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-7.md@7c352365:223`); a
  refusal, exit 2, reads as `none` and the reader prints ` · mirror absent (<the refusal>)`. Under
  `none` no read consults a mirror and nothing is relayed. Observed by AC1.
- **S3** — The stand-in adapter, `tools/runtime/mirror_standin.py`, registered as `name = "stand-in"`
  with `run = ["python", "mirror_standin.py"]`, `tenancy = "shared"`, `retention = "forever"`,
  `region = "local"` and `grant = { service = "local", scopes = [], secret = "anonymous" }`.
  `mirror.py` reads that argv from the row, swaps a leading `python` for `sys.executable`, and
  resolves `mirror_standin.py` beside the `points.toml` it read, since a bare `python` can be the
  MS-Store stub (`AGENTS.md`, its Toolchain fact). The stand-in keeps its store in the directory
  `GOV_MIRROR_DIR` names, else `<git-common-dir>/gov/mirror-standin/`, as an `events.jsonl` of the
  held events. It holds a `refs/gov/*` event once per `(ref, commit)` pair, and a record event in
  place of the one held for its path, so a repeated `put` changes nothing. Two clones pointed at one
  directory share it as two nodes share a hosted database. `--lose-every <n>` loses every n-th
  `put`, the lossy adapter AC2 plants. Observed by AC2, AC3.
- **S4** — The relay, `run_mirror_relay(repo)` in `tools/runtime/mirror.py`, run as `python mirror.py
  relay`. It reads `memory.mirror`; under `none` it clears the relay file `<git-common-dir>/gov/mirror.relay` and
  exits 0. Under a registered name it writes that file, holding this command's argv, and sends every
  feed event after the last one relayed, read through `unattended.sh --feed print --from <n>`
  (TOOL-dPlacedRequest-13 S8, `tools/lib/gov-feed.sh#print_feed`), `n` kept in
  `<git-common-dir>/gov/mirror.seq`. It sends both of the feed's populations: `add_feed_event`'s
  `refs/gov/*` events, and the record events `tools/lib/gov-feed.sh#add_record_events`
  (TOOL-dTotalRecall-24) appends, one per record blob under `refs/heads/<default>` at each landing.
  One relay runs at a time per node: it holds `<git-common-dir>/gov/mirror.lock` from its read of `n`
  to its last write of it, and a relay that finds the lock held waits at most 5 seconds (PINNED 2026-12-16), then reads
  from the `n` the holder left or exits 0, the tick catching up. Each event's payload, S1's, passes
  `tools/runtime/secret_scan.py#scan_payload` under the `mirror` population
  (TOOL-dWellOiledMachine-57 S3) before the `put`, over the message or the record bytes decoded as
  UTF-8 with replacement; `mirror.py` sits in the runtime kit beside `secret_scan.py`, so it imports
  the function. An event the scan returns a class id for is withheld, printing `mirror — withheld ·
  <key> · token-shape`, `<key>` its ref or a record event's path, and never sent. `n` moves past an
  event only once it is sent or withheld. Observed by AC2, AC6, AC8.
- **S5** — Real time. One guarded line goes in at two places of the `gov_feed_sh` block, whose
  opening marker is `tools/lib/gov-feed.sh@5894af67:13`: `add_feed_event`'s one success exit
  (TOOL-dPlacedRequest-13 S2, `tools/lib/gov-feed.sh#add_feed_event`, the `0)` arm after its
  `write_feed_lines` call), and `add_record_events`' success path
  (`tools/lib/gov-feed.sh#add_record_events`, the `0)` arm after its `write_feed_lines` call). Both
  go in every carrier of the block. The carriers are the seven files
  `tools/lib/resolve-python.test.sh#read_feed_carriers` finds by `git grep -l '^# >>> gov_feed_sh'`:
  the canonical `tools/lib/gov-feed.sh` and its inline copies in `tools/unattended/lib-unattended.sh`,
  `tools/memory-tree/gov-claim.sh`, `tools/push-main.sh`, `tools/runtime/bindings.sh`,
  `tools/run-gates/post-merge.sh` and `skills/session-kickoff/manifest-check.sh`, each held
  byte-identical by the `gov_feed_sh` parity row of `tools/lib/resolve-python.test.sh` and run alone
  by its carrier arm. The line: when `<git-common-dir>/gov/mirror.relay` exists it starts the argv the
  file holds detached, so a ref written on one node, and a landing's records, reach the mirror without
  waiting for a beat; no relay file, no start, so a node under `none` pays one file test per append.
  The node tick runs `python mirror.py relay` once per tick as the catch-up after a crash. Observed by
  AC3, AC8.
- **S6** — The reads, through `mirror.py`'s CLI `python mirror.py get <ref-prefix>` and `python
  mirror.py scan <path-prefix>`, which each reader outside the runtime kit runs as a bounded
  subprocess, the runtime kit found through its own inline `resolve_kit_dir`, since a kit imports no
  sibling kit (S2's citation); `read_mirrored(kind, key, repo)` is the CLI's function
  and is called only inside `mirror.py`. Each answer is used only where the local git lacks the
  answer's commit (`git cat-file -e`), so a mirror never overrides what the node holds. Under `none`,
  or when the adapter cannot start, exits non-zero or outlasts
  `MIRROR_BOUND_SECONDS`, it answers nothing and the reader prints ` · mirror absent (<why>)`. The four
  readers:
  - `record show <id>` (TOOL-dTotalRecall-9 S5) on its unknown-key exit, the `FindError` "key <id>
    names no record of the served view" that `tools/memory-tree/record_find.py#read_section` raises
    and `tools/memory-tree/gov_record.py#run_read_verb` prints as `refused show:`, asks `scan
    memory/` for a held record whose path's stem is the id before raising, and prints its decoded
    `bytes` with a last line `· via mirror <path>@<commit8>`;
  - `record find --build <slug>` (its S3) reads the `scan memory/` answers under
    `memory/builds/<slug>/` and counts each the local index lacks as one row inside its 40-row cap,
    its five fields TOOL-dTotalRecall-9's taken from the answer's `path` and `bytes`, and a last field
    `via mirror`, sorted with the local rows by build then key, so the total line stays the one line
    past the rows and counts them (TOOL-dTotalRecall-9 S3; `tools/memory-tree/record_find.py#run_find`);
  - the mail notice, `unattended.sh --mail notice <slug>` (KICK-dKeptSession-21 S1,
    `tools/unattended/unattended.sh#print_mail_notice`), adds one row per event `get refs/gov/mail/`
    holds whose commit the local git lacks, built from its held `message` parsed the way
    `tools/unattended/unattended.sh#read_mailbox` parses a mail commit's `%B`, and kept only where
    it is addressed to `<slug>`, as there; each id is marked `via mirror`;
  - the card's pointers, `manifest-check.sh --card --lookup --build <slug> --session <sid>`
    (TOOL-dPlacedRequest-2 S6; the verb requires `--session`, the session whose card the lookup
    re-keys the build card into), take the newest event `get refs/gov/builds/<slug>/card` holds when
    the local git lacks its commit, and read its `message` lines after the fifth, less the trailing blank
    lines, as `skills/session-kickoff/manifest-check.sh#resolve_build_card` reads the card ref's
    `%B`.
  Observed by AC3, AC4.
- **S7** — Rebuild and check. `python mirror.py rebuild` sends `reset` and then every feed event from
  `seq` 1 through S4's payload and scan, so a withheld event is withheld again. `python mirror.py
  check` compares the adapter's `dump` with the feed less each event the scan withholds. For
  `refs/gov/*` events it compares the set of `(ref, commit)` pairs held with the feed's, printing
  `missing <ref> <commit>` or `extra <ref> <commit>` per difference. For record events it compares the
  newest blob held per path with the feed's, each feed path found as S1 finds it, printing `missing
  <path> <blob>` or `extra <path> <blob>` per difference. It exits 1 on any difference. Observed by
  AC2, AC6, AC8.
- **S8** — No verdict reads the mirror. `check_mirror_readers(root)` in `mirror.py`, run as `python
  mirror.py --check-readers`, finds in tracked code every call of `read_mirrored` outside `mirror.py`
  and every run of `mirror.py get` or `scan` outside `MIRROR_READERS`, the four readers' files, and
  reds each, naming its path and line; it prints `<n> mirror read(s) in <m> file(s)`, and zero reads
  print `unarmed`. Beside it, the
  fixture's verdict probe runs each command of `MIRROR_VERDICTS`, the position, plan, status and lease
  reads, under `none` and under a registered mirror holding what the local git lacks, and compares the
  outputs byte for byte. Observed by AC5.
- **S9** — The page `help/runtime.md` gains a section on the mirror: `memory.mirror`, the adapter
  protocol, the stand-in, the four reads and what never reads it. Observed by AC7.

## 3. Non-goals (OUT)

- The cloud relational database adapter. v2 plans it as an integration that "counts in no build's
  planned units", run against this unit's stand-in fixture
  (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md@9bf3b4c9:1892`
  to :1896); this unit ships the point, the protocol and the stand-in it conforms to.
- The change feed, its two appenders, its replay and its census: TOOL-dPlacedRequest-13, and
  TOOL-dTotalRecall-24 for the record events. S5 adds one guarded line at each appender's success
  path and nothing else.
- A record's history, and its deletion, in the mirror. The store keeps the newest record event per
  path (S1), so `record show` and `record find` see a record's newest landed version; an older one is
  git's. A deletion's record event carries `path` `-` (S1), so a record deleted on one node stays
  answerable from the mirror on another until that node fetches the deleting commit.
- The secret scan of a mirror payload: TOOL-dWellOiledMachine-57, whose `mirror` population S4 calls.
- The adapter's credential for a hosted store: `runtime.secret-home` and the grant, units 17 and 37.
- A mirror answer in any verdict: S8 refuses it by construction.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-20` — `points.toml`, where `point.memory-mirrors` and its stand-in adapter register
- **consumes-from** `TOOL-dWellOiledMachine-57` — `scan_payload`, which the relay runs under `mirror` before it sends an event
- **consumes-from** `TOOL-dWellOiledMachine-55` — `check_value`'s registry arm, which admits `memory.mirror`'s registered names once S2 names the point
- **consumes-from** external — TOOL-dPlacedRequest-13's `add_feed_event` and `--feed print`, TOOL-dTotalRecall-9's `record show` and `record find`, KICK-dKeptSession-21's `--mail notice` and TOOL-dPlacedRequest-2's `--card --lookup --session`, each specced and unbuilt at base `0689e7fa`
- **hands-off** `TOOL-dWellOiledMachine-79` — its catalogue edit (finding 56), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- layer-runtime's `[extend]` table declares the point and its contract
  (`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-runtime.md@c7422838:871`);
  its `[current]` rows say integrations fill the memory-mirror adapters and nothing uses the point yet
  (the same blob, :940 and :941).
- `memory.mirror` is a one-member enum whose `registry` text names "a registered memory-mirror adapter"
  (the `memory.mirror` row of `tools/policy/catalogue.toml`), and `check_value` refuses every name
  outside `of` that no registry arm admits (`tools/policy/policy.py#check_value`): its arm reads a
  `registry` that is a point tag, which this text is not until S2 makes it one.
- The feed holds two populations: `add_feed_event`'s one line per governance write
  (`tools/lib/gov-feed.sh#add_feed_event`), and `add_record_events`' `kind=record` lines, one per
  record blob of a landed commit (`tools/lib/gov-feed.sh#add_record_events`). S4 relays both.
- Every governance commit holds its payload in its message over an empty tree, and the mail and card
  readers parse that message (§4's Alternatives rejected, S6), so a `put` carries the message.
- The feed is node-local and append-only, keyed by ref, blob and commit, with a replay from any `seq`
  (TOOL-dPlacedRequest-13 S1, S8): the one event source a mirror needs, and a rebuild source.

### The flow

```
node A: write_gov_ref ─▶ add_feed_event ──────┐
        landing ─▶ add_record_events ─────────┴─▶ (mirror.relay exists) ─▶ mirror.py relay
          ─▶ payload: message | path + bytes ─▶ scan_payload mirror ─▶ adapter put
node B: --mail notice / --card --lookup --session / record show / record find
          local git ──hit──▶ answer
             └─miss or older──▶ mirror.py get|scan ─▶ adapter ─▶ commit local lacks ─▶ answer · via mirror
                                       └─ none, failed, slow ─▶ local answer · mirror absent (<why>)
next / --plan / --status / gates / transitions ─▶ local git only (S8)
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `point.memory-mirrors` | `[[point]]` row | none |
| `put`, `get`, `scan`, `dump`, `reset` | adapter protocol verbs | none |
| `message`, `path`, `bytes` | `put` payload fields | none |
| `mirror.py` with `relay`, `get`, `scan`, `rebuild`, `check`, `--check-readers`, `--fixture` | runtime kit file | none |
| `mirror_standin.py` | stand-in adapter | none |
| `run_mirror_relay`, `read_mirrored`, `check_mirror_readers` | Python functions | `py.function`, OK |
| `MIRROR_READERS`, `MIRROR_VERDICTS`, `MIRROR_BOUND_SECONDS` | constants, `mirror.py` | none |
| `<git-common-dir>/gov/mirror.relay`, `mirror.seq`, `mirror.lock` | node-local files | none |

`MIRROR_BOUND_SECONDS` is PINNED at 5, the bound a read waits before it answers from git alone, so a
slow store never slows a read past a fetch.

### Files touched (estimate)

- `tools/runtime/mirror.py`
- `tools/runtime/mirror_standin.py`
- `tools/runtime/points.toml`: the point row and the stand-in's adapter row
- `tools/policy/catalogue.toml`: `memory.mirror`'s `registry` text
- `tools/lib/gov-feed.sh`: S5's two lines in the canonical `gov_feed_sh` block
- `tools/unattended/lib-unattended.sh`: S5's two lines in its inline `gov_feed_sh` copy
- `tools/memory-tree/gov-claim.sh`: S5's two lines in its inline `gov_feed_sh` copy
- `tools/push-main.sh`: S5's two lines in its inline `gov_feed_sh` copy
- `tools/runtime/bindings.sh`: S5's two lines in its inline `gov_feed_sh` copy
- `tools/run-gates/post-merge.sh`: S5's two lines in its inline `gov_feed_sh` copy
- `skills/session-kickoff/manifest-check.sh`: S5's two lines in its inline `gov_feed_sh` copy, and the
  card lookup's mirror read
- `tools/unattended/unattended.sh`: the mail notice's mirror read in `print_mail_notice`, no
  `gov_feed_sh` copy
- `tools/unattended/resume-tick.sh`: the node tick's relay call
- `tools/memory-tree/record_find.py`: the two record reads, `read_section` and `run_find`
- `help/runtime.md`

### Alternatives rejected

- **A relay on the supervisor's beat alone.** It bounds the delay at a minute on a node running a
  supervisor and ten on any other, which is not the clause's real time; the beat survives as S5's
  catch-up.
- **The mirror answering first, git second.** A store that lost an event would hide a record the node
  holds; S6 uses an answer only where the local git lacks its commit.
- **One verdict check per command.** S8 grades the class, every call site of the mirror read, so a new
  verdict command cannot start reading it unseen.
- **A `put` carrying the files of the event's commit tree.** Every governance commit is built over
  an empty tree: `tools/unattended/unattended.sh#build_gov_commit` runs `git mktree` over no input
  and writes the payload as the commit message. A `files` field would carry nothing a reader parses
  or the scan reads; S1's `put` carries the message, or a record's `path` and `bytes`.
- **Skipping record events**, rev-8's design. No `refs/gov/*` commit holds a file, so under the skip
  `record show` and `record find` would read a mirror that never holds a record, and two of §1's four
  reads would have nothing to read. S1's `path` and `bytes` carry them.

## 5. Production-readiness checklist

- security — every relayed payload passes the `mirror` scan first and a refused one is withheld; the
  stand-in's grant is anonymous and local; a hosted adapter's credential is read by reference only
  (unit 17); `mirror.relay` holds an argv gov wrote under the git common dir, never a secret.
- perf / scale — one file test per feed append under `none`; one detached relay per append under a
  name, one at a time per node under `mirror.lock`; a read waits at most `MIRROR_BOUND_SECONDS` on the adapter.
- error / empty / loading states — an absent, failing or slow adapter degrades every read to git and
  the local index, named on the read's line; an empty store answers misses.
- observability — `mirror.py check` names every pair and path the store lacks or holds extra; each withheld event
  prints one line.
- risks — relays from two appends would overlap; `mirror.lock` runs them one at a time per node, a
  repeated `put` changes nothing (S3), and `check` names any gap.
- testing — the fixture plants under §6 and the arm in §7.
- migration — none: `none` is the default, under which nothing changes.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

The fixture is `python mirror.py --fixture --plant <case>`: a bare remote and two clones, A and B,
under `%TEMP%` with short names, both pointed at one stand-in directory, `memory.mirror` set to
`stand-in` unless the case says `none`, and the feed, mailbox and card verbs of their parents.

- **AC1** — When `python policy.py get memory.mirror` reads `stand-in` with the stand-in's row
  registered it prints `stand-in`, and with the row removed it refuses naming `point.memory-mirrors`;
  `python points.py check` over the registry is clean.
  Red when: an unregistered name is admitted.
- **AC2** — When `--plant lossy` relays ten mail events on one session's mail ref through the
  stand-in with `--lose-every 2`, `python mirror.py check` exits 1 naming the five dropped `(ref,
  commit)` pairs `missing`; after `python mirror.py rebuild` it exits 0 and the store's `dump` holds
  ten events, one per `(ref, commit)` pair of the feed.
  Red when: the rebuild leaves a pair missing, `check` passes a store that dropped events, or the
  store holds one event per ref.
- **AC3** — When `--plant cross-node` posts a mail message on A, B's `unattended.sh --mail notice fx
  --local`, run before any fetch on B, names the message's id and subject marked `via mirror`; a card
  published on A is printed by B's `manifest-check.sh --card --lookup --build fx --session fx-b`
  before B fetches, re-keyed into the fixture session `fx-b`'s card.
  Red when: B names nothing until it fetches, or the relay waits for a tick.
- **AC4** — When `--plant absent` sets `memory.mirror` to `none`, and when `--plant broken` makes the
  adapter exit 1, B's notice and lookup print what B's git holds with ` · mirror absent (<why>)` and
  exit as they do with no mirror; with B fetched, every read prints the local answer and no `via
  mirror` mark.
  Red when: a read fails, hangs past `MIRROR_BOUND_SECONDS`, or prefers the mirror over a commit B
  holds.
- **AC5** — When `--plant verdicts` plants in the stand-in a record and a mail event B's git lacks and
  runs each of `MIRROR_VERDICTS`, `next.py fx`, `unattended.sh --plan fx`, `unattended.sh --status fx`
  and `unattended.sh --claims`, on B under `none` and under `stand-in`, the two outputs of each are
  byte-equal; `python mirror.py --check-readers` reds a planted `read_mirrored` call in a copy of
  `next.py` and passes the tree.
  Red when: any output differs with the mirror on and off, or the census misses the planted call.
- **AC6** — When `--plant token` relays a mail event whose message carries a planted token, the relay
  prints `withheld` with the ref, the stand-in's `dump` lacks the event, the next relay does not send
  it, and `python mirror.py check` exits 0.
  Red when: the planted token reaches the store, or `check` names the withheld event missing.
- **AC7** — When `grep -n "memory.mirror\|point.memory-mirrors" runtime.md` runs over the help page,
  both are named.
  Red when: the page omits the key or the point.
- **AC8** — When `python mirror.py --fixture --plant record-relay` lands on A a commit adding one
  record under `memory/builds/fx/`, whose landing appends one record line by `add_record_events`, B's
  `python gov_record.py show <the record's id>`, run before any fetch on B, prints the record's bytes
  with a last line `· via mirror <path>@<commit8>`; the stand-in's `dump` holds that record event
  with its `path` and `bytes`, `mirror.seq` names the record line's `seq`, and `python mirror.py
  check` exits 0.
  Red when: B's show refuses the key, the `dump` holds no record event, or the relay waits for a tick.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates` · `policy fixtures` · `manifest-check self-test` · `scratch-guard self-test` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `runtime selftest` · `runtime points registry` · `runtime bindings fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `routed-commits selftest`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/mirror.py · covers AC2 AC3 AC4 AC5 AC6 AC8 · each plant run by `--fixture`, staged against a `read_mirrored` that prefers the mirror over local git, a `check_mirror_readers` that admits every file, a relay that never sends a record event, and a `put` that carries no payload · none

## 8. Open questions

- **F1 — How does a feed event reach the mirror in real time?** (a) A guarded line at
  `add_feed_event`'s success exit starting the relay recorded in `mirror.relay`, with the node tick as
  catch-up; (b) a relay on the supervisor's beat and the tick only; (c) the readers pulling from the
  writer's node. (b) delays an event by up to a beat or a tick, short of "in real time"; (c) needs a
  node-to-node channel no clause builds. (a) touches a parity-held block by one guarded line and runs
  nothing under `none`. Rung 3, the most capable option. RESOLVED (agent, 2026-10-26, delegated): (a).
  widens: none · relaxes: none
- **F2 — When does a read take the mirror's answer?** (a) Only where the local git lacks the answer's
  commit; (b) whenever the mirror's event is newer by `seq`. `seq` is node-local
  (TOOL-dPlacedRequest-13 S1), so (b) compares two nodes' counters. Rung 1, git the store of record
  (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md@9bf3b4c9:1372`). RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Is "a cloud relational database first" this unit's adapter?** (a) No: the point, its protocol
  and a stand-in it conforms to, the hosted adapter being the integration v2 plans in no build's
  units; (b) this unit ships a hosted adapter. (b) is a new external dependency and a credentialed
  outbound surface, veto 2 and veto 3. Rung 1,
  `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md@9bf3b4c9:1892`
  to :1896. RESOLVED (agent, 2026-10-26,
  delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-28 · S2 · S6 · S8 · re-grounded on the cross-check record
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 109, 110 and 111: `record find`'s
  mirror rows count inside its 40-row cap; `record_find.py` and the other readers run `mirror.py
  get|scan` by subprocess; `memory.mirror` is read by a `policy.py get` subprocess.
- rev-4 · 2026-12-03 · S6, §7 · S6 cites TOOL-dTotalRecall-9 S3 by section and `tools/memory-tree/record_find.py#run_find` by symbol, in place of its moved lines; §7 gains the driver populations and `tier2-review self-test` legs, whose guards `tools/unattended/unattended.sh` trips, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief and the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 52.
- rev-5 · 2026-12-03 · §9 · the rev-4 line's `run_find` citation spelled with its tracked path, `tools/memory-tree/record_find.py#run_find`, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-24-gate-reds-brief.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/mirror.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-8 · 2026-12-16 · §1 · S1 · S2 · S4 · S5 · S6 · S7 · §3 · §4 · §6 · §7 · §8 · the builder handed rev-7 back unbuilt at HEAD `3554bad18`, by the brief 2026-12-16-prompt-TOOL-dWellOiledMachine-44-feed-carriers-brief: S5 and §4's Files touched name the seven `gov_feed_sh` carriers `tools/lib/resolve-python.test.sh#read_feed_carriers` finds, `tools/unattended/unattended.sh` no longer one since unit 83 moved the driver's copy into `tools/unattended/lib-unattended.sh`, and §7 names the four legs the new carriers trip, three by `tools/runtime/bindings.sh` and `routed-commits selftest` by `tools/unattended/lib-unattended.sh`; the fork the record events raised, resolved by the main loop under the build method's M3, is that the relay skips every `kind=record` event `tools/lib/gov-feed.sh#add_record_events` appends, written into §3, S4, S5, S7, §4's Alternatives rejected and the new AC8, the New arm covering it; AC3 and S6's fourth reader pass `--session`, the fixture session `fx-b`; every line cite moved to `path#symbol` or a blob-pinned line, `memory.mirror` cited by its key and record show's unknown-key exit by `tools/memory-tree/record_find.py#read_section` and `tools/memory-tree/gov_record.py#run_read_verb`.
- rev-9 · 2026-12-16 · S1 · S3 · S4 · S5 · S6 · S7 · §3 · §4 · §5 · §6 · §7 · the builder handed rev-8 back unbuilt at HEAD `1b93a1dea`, by the brief 2026-12-16-prompt-TOOL-dWellOiledMachine-44-payload-brief: every governance commit is built over an empty tree with its payload as the message (`tools/unattended/unattended.sh#build_gov_commit`), so rev-8's `put`, carrying the `files` of the event's commit tree, carried nothing `read_mailbox` or `resolve_build_card` parses; the fork, resolved by the main loop under the build method's M3 toward the option keeping git the store of record and all four reads of §1, gives S1's `put` a payload, `message` for a `refs/gov/*` event and `path` and `bytes` for a `kind=record` event, `get` answering every held event under a ref prefix and `scan` the newest record per path; the relay carries record events, reversing rev-8's skip, one relay at a time per node under `mirror.lock`, and calls `scan_payload` in-kit; S5's line also sits at `add_record_events`' success path; S6's readers parse the held message, the mail notice reading `get refs/gov/mail/` and keeping the rows addressed to the slug; S3's argv swaps a leading `python` for `sys.executable`; S7's check compares `(ref, commit)` pairs and the newest blob per path, less withheld events; AC2, AC3, AC6 and AC8 and the New arm rewritten to match.

## 10. Reuse audit

The seams extended are TOOL-dPlacedRequest-13's change feed, whose replay is the relay's source and
the rebuild's, and whose one append exit is where a write starts the relay; the point registry
`points.toml` and unit 55's registry arm, which together arm `memory.mirror`'s names; unit 57's
`mirror` scan population; and the four parent reads named in S6, each extended at its miss and never
copied. `python tools/codebase-map/reuse_lookup.py "mirror the change feed to a store other nodes
read"` ranked `read`, `read_text`, `changed`, `read_journal` and `read_host_name` by name stem; none
is a mirror or a feed relay, and no existing seam fits the adapter protocol, which the point's own
contract declares. Scout B's row names `record_find.py` as unbuilt at this base, which holds: it is
TOOL-dTotalRecall-9's file.

Recall terms used: `python tools/memory-recall/query.py "how does the memory mirror answer reads while every verdict stays local" --terms "memory mirror memory.mirror change feed record show record find stand-in adapter git store of record verdict"`
