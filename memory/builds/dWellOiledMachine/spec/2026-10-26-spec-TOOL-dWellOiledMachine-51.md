# TOOL-dWellOiledMachine-51 — each build's spend derived from its `trace.cost` rows and trended, `build.spend-cap` measured by default and set from that evidence, and a build reaching a set cap ending as `flow.on-exhausted` says

**Status:** CLOSED · rev-7 · 2026-12-16 · node a · Tier-2 · base 0689e7fa · streams tooling · order 54 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0329@4e8f519b whole
**Carries:** node:policy-key.build.spend-cap

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-61 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-51-deviation-511.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-51-deviation-511.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-51-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-51-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dWellOiledMachine-51-widen-51.md](../build/2026-12-16-build-TOOL-dWellOiledMachine-51-widen-51.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1489.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1489.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1490.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1490.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1491.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1491.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1492.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1492.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1493.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-51-deviation-1493.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-51-1-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-51-1-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-51-2-spec-writer.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-51-2-spec-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-51-spend-cap-brief.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-51-spend-cap-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

An act records no cost or duration, and committed cost covers review acts' output tokens only
(gap-rt-26), so no build's spend is known and no bound can be set from evidence. This unit derives
each build's spend from its acts' `trace.cost` rows and trends it across builds, keeps
`build.spend-cap` at `measured` until the owner sets it from that evidence, as `memory.item-budget`
was measured first, refuses a build's close while any of its acts' spend is unrecorded, and ends a
build that reaches a set cap as `flow.on-exhausted` says, never running on (P39; the owner's SL-8;
the parked debt's review).

## 2. Scope (IN)

- **S1** — The key's reader. `read_spend_cap(repo)` in the new `tools/runtime/spend.py` reads
  `build.spend-cap` (the `build.spend-cap` row of `tools/policy/catalogue.toml`: `measured`, or a
  count of tokens, the default `measured` in every preset, v2:1621) through
  `python <prefix>/policy/policy.py get build.spend-cap` (I31) as a subprocess; a refused read takes
  `measured` with one `spend — NOTE · <why>` line, so a read failure never invents a cap. Observed by
  AC1, AC3.
- **S2** — A build's spend, derived and never typed. `derive_build_spend(root, slug)` sums
  `Tokens-in` plus `Tokens-out`, and `Wall`, over the build's act records, kind `act`
  (TOOL-dWellOiledMachine-32 S7, S8), read through `read_act_records(root, slug)`
  (TOOL-dWellOiledMachine-53 S4), which runs `record find --kind act --build <slug>`
  (TOOL-dTotalRecall-9 S3) split by `--paths` until no query prints the 40-row cap's total line, and
  reads each act's fields through `record show` (its S5), so a build past 40 acts is summed whole; it
  returns the totals with the acts that went unrecorded: an act record whose token fields read
  `withheld` or are absent, and an act whose node-local pending record reads `state: ended` through
  `read_act` (TOOL-dWellOiledMachine-32 S2) with no act record written. Observed by AC1, AC2.
- **S3** — The trend. `python spend.py trend` prints one `spend — <slug> · <tokens> tokens · <wall> ·
  <n> act(s)` row per build with act records, then over the closed builds, those the build index
  derives `CLOSED`, one `spend — trend · <n> closed build(s) · p50 <x> · p90 <y>` line and, while
  the key reads `measured`, `build.spend-cap — measured · the evidence suggests <p90>; the owner sets
  it`. Setting the key stays the owner's write to the guarded policy file. It is a `[[command]]` row
  of `tools/runtime/kit.toml`, `verb = "spend"`, `terminal = true`. Observed by AC1.
- **S4** — Unrecorded spend refused at the close. `python spend.py check <slug>`, `check_spend_recorded`,
  prints one `spend — unrecorded · <act> · <why>` line per S2 act and exits 1, and exits 1 with
  `spend — cap unenforceable · trace.cost none` when a cap is set while `trace.cost`
  (the `trace.cost` row of `tools/policy/catalogue.toml`) reads `none`; under `none` with the key at `measured` it prints
  `spend — not recorded · trace.cost none` and exits 0, the owner's choice. `verb_close`
  (`tools/unattended/unattended.sh#verb_close`) runs it before it closes and refuses on exit 1, naming the
  lines. Observed by AC2.
- **S5** — A set cap ends the build. `check_spend_cap(root, slug)` runs after every act record
  `write_act_record` (TOOL-dWellOiledMachine-32 S7) writes: under a count, when the build's spend
  reaches it, it prints `spend — cap reached · <slug> · <tokens> of <cap>` and runs
  `unattended.sh --exhausted <slug> --by spend-cap`. That form is TOOL-dWellOiledMachine-990's,
  ordered before this unit on top of TOOL-dDeclaredLoop-31 S3's verb: it is admitted while rework
  budget remains, reads `flow.on-exhausted`, picks the ending through `derive_ending` (its S2) and
  writes the exhaustion record naming the cause `spend-cap` (§8 F1). This unit calls the form and
  never builds it. Under `measured` it does nothing. Observed by AC3.
- **S6** — The page `help/runtime.md` gains the spend: how it is derived, the trend and its
  suggestion, the close refusal, and the cap's ending. Observed by AC4.

## 3. Non-goals (OUT)

- The act record, its token and wall fields and `trace.cost`: TOOL-dWellOiledMachine-32.
- The endings and the exhaustion record: TOOL-dDeclaredLoop-31, called and never re-specced. The
  rework budget: TOOL-dDeclaredLoop-30.
- Setting the cap: the owner's, at a terminal, through the guarded policy file.
- A money figure: spend is tokens and wall time, as `trace.cost` records them; no price table.
- A cadence run's own budget: TOOL-dWellOiledMachine-59.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-32` — `act`, the act records whose `Tokens-in`, `Tokens-out` and `Wall` the spend sums, and `write_act_record`, after which the cap is checked
- **consumes-from** `TOOL-dWellOiledMachine-53` — `read_act_records`, the one read of act records, over `record find` and `record show`
- **consumes-from** `TOOL-dWellOiledMachine-990` — `--exhausted <slug> --by spend-cap`, the ending S5 runs while rework budget remains; without it AC3 cannot be observed
- **consumes-from** external — TOOL-dTotalRecall-9's `record find` and `record show`; TOOL-dDeclaredLoop-31's `--exhausted` and `derive_ending`; the unattended kit's `verb_close`

## 4. Design

### Evidence

- Today's spend measure is the run record's `usage main/agent/workflow`
  (`tools/runlog/record.py:237-239`), built by `build_run_usage` (`tools/runlog/model.py:1055`) over a
  run window, not a build's acts; scout D cites it as the only measure at this base.
- `measured` before a set value is `memory.item-budget`'s rule: it reads a stated figure until a role
  has 30 measured work orders (TOOL-dTotalRecall-9 S6).
- `--exhausted <slug>` (`tools/unattended/unattended.sh#run_exhausted`) takes only a slug and
  refuses with fail 37 unless `budget.py ending` reads `spent`, so a cap reached with rework budget
  left cannot reach an ending through it unchanged; TOOL-dWellOiledMachine-990 adds the `--by` form.

### The trend, by example

```
spend — fx · 41200 tokens · 1h12m · 9 act(s)
spend — gy · 88010 tokens · 2h40m · 17 act(s)
spend — trend · 2 closed build(s) · p50 41200 · p90 88010
build.spend-cap — measured · the evidence suggests 88010; the owner sets it
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `read_spend_cap`, `derive_build_spend`, `derive_spend_trend`, `check_spend_recorded`, `check_spend_cap` | Python functions in `spend.py` | `read`, `derive`, `check`, OK |
| `spend` | `[[command]]` verb of the runtime kit | none |
| `spend —`, `build.spend-cap — measured` | output lines | none |

Each function name was asked of `python tools/lexicon/lexicon.py --suggest <name> --as py.function`;
each printed OK.

### Migration

None: the key's catalogue row exists at `measured`, and a build with no act records derives a spend
of zero acts, which the close admits.

### Files touched (estimate)

- `tools/runtime/spend.py`
- `tools/runtime/act.py`
- `tools/runtime/kit.toml`
- `tools/unattended/unattended.sh`
- `help/runtime.md`

### Alternatives rejected

- **A spend row written per act into the transition record.** The act record already holds the
  figures; a second copy is a fact twice (charter `[one-fact]`), so the spend is derived.
- **Checking the cap before each launch.** The launch is TOOL-dWellOiledMachine-1's and runs before
  the act's cost exists; the act record is where the spend moves.

## 5. Production-readiness checklist

- security — reads only; the cap is the owner's guarded write; the ending goes through the parent's
  verb.
- perf / scale — one `find` per 40 acts and one `show` per act of the build, per act exit; the trend reads every build once.
- error / empty / loading states — a build with no act prints `0 act(s)`; an unreadable key reads
  `measured` with a NOTE.
- observability — `spend —` lines per build, per unrecorded act and at the cap.
- risks — the cap is checked after the act that crosses it, so a build overruns by at most one act.
- testing — the fixture cases AC1 to AC3 and the arm in §7.
- migration — none.
- user docs — `help/runtime.md` (S6).

## 6. Acceptance criteria

The fixture `python spend.py --fixture` builds a scratch clone under `%TEMP%` with a short name, the
runtime, policy, memory-tree and unattended kits installed, closed builds `fx` and `gy` and an open
build `hz`, each with planted act records.

- **AC1** — When `python spend.py trend` runs under `build.spend-cap = "measured"`, it prints one row
  per build with its summed tokens and acts, the `p50` and `p90` of `fx` and `gy` only, and the
  `measured` suggestion line.
  Red when: an open build enters the trend, a sum is off, or the suggestion is missing.
- **AC2** — When `hz` holds an act record whose `Tokens-in` reads `withheld` under
  `trace.cost = "tokens+wall"` and an ended pending act with no record, `python spend.py check hz`
  prints two `spend — unrecorded` lines and exits 1, and `unattended.sh --close hz` refuses naming
  them; with a cap set and `trace.cost = "none"` it prints `cap unenforceable` and exits 1.
  Red when: a build whose spend goes unrecorded closes.
- **AC3** — When `build.spend-cap = 5000` and `hz`'s acts sum 4000, writing a further act record of
  1500 tokens through `write_act_record` prints `spend — cap reached · hz · 5500 of 5000` and the
  build's exhaustion record names `flow.on-exhausted` and its ending; under `measured` the same write
  ends nothing.
  Red when: a build crosses a set cap and runs on.
- **AC4** — When `grep -n "spend-cap"` runs over the runtime kit's page `runtime.md`, the section
  names `measured`, the trend's suggestion, the close refusal and the cap's ending.
  Red when: any of the four is missing.

## 7. Gates

`policy check` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `runtime selftest` · `runtime points registry` · `commit-keys selftest`

New arm: tools/runtime/spend.py · covers AC1 AC2 AC3 · each plant staged against a spend that counts withheld fields as zero and a cap check that never runs `--exhausted` · none

## 8. Open questions

- **F1 — How does a reached cap reach an ending while rework budget remains?**
  `tools/unattended/unattended.sh#run_exhausted` refuses with fail 37 unless `budget.py ending` reads
  `spent`, and its owner TOOL-dDeclaredLoop-31 is CLOSED, so the form is a new unit on top (M4). The
  ask TOOL-dDeclaredLoop-124 asks for `--exhausted <slug> --by spend-cap`, admitted while rework
  budget remains, its exhaustion record naming `flow.on-exhausted`, its ending and the cause
  `spend-cap`, with the bare form still refusing with fail 37. Unit TOOL-dWellOiledMachine-990,
  ordered before this unit, builds the form and closes the ask. Rung 3: editing a CLOSED parent spec
  is refused. RESOLVED (agent, 2026-12-15, delegated): S5 calls the form unit TOOL-dWellOiledMachine-990 builds, against ask TOOL-dDeclaredLoop-124. widens: none · relaxes: none
- **F2 — What does "spend" count?** (a) Tokens in plus out, with wall time beside them; (b) a money
  figure from a price table. (b) needs a price source no clause names and changes with the provider.
  Rung 1, v2:1394's `trace.cost` values, tokens and wall. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Where is an unrecorded spend seen red?** (a) At the build's close, which refuses; (b) a new
  gate leg over every build. (b) reds every historic build, none of which has act records. Rung 3,
  the most capable option that needs no cutoff. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · §2 S2, §3 Edges, §5, §10 · the act records read through
  TOOL-dWellOiledMachine-53's `read_act_records`, past `record find`'s 40-row cap and through `record
  show`, per the parents' cross-check `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`,
  row 131.
- rev-3 · 2026-12-03 · §7 Gates · the legs
  `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`,
  `scratch-guard self-test` and `tier2-review self-test` join the leg line, tripped by
  `tools/unattended/unattended.sh`, which §4 Files touched names, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-07 · S2, §3 Edges and AC2, §7 · the consumed act record fields respelled as TOOL-dWellOiledMachine-32 rev-12 writes them inside `FIELD_KEY`, `Tokens-in` and `Tokens-out`, and §7 names the runtime points registry leg its files touched trip, by the brief 2026-12-07-prompt-TOOL-dWellOiledMachine-32-handback-brief.
- rev-6 · 2026-12-14 · §7 · names the commit-keys selftest leg that §4's `tools/runtime/act.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-7 · 2026-12-15 · §2 S1 S4 S5, §3 Edges, §4 Evidence, §8 F1, §10 · S5 calls `--exhausted <slug> --by spend-cap` as unit TOOL-dWellOiledMachine-990 builds it, ordered before this unit, whose order is below this spec's `order 54`; §8 F1 re-resolved to name unit 990 and ask TOOL-dDeclaredLoop-124 in place of the unfiled ask; `unattended.sh` cited by `path#symbol` and `tools/policy/catalogue.toml` by row key, by the brief 2026-12-15-prompt-TOOL-dWellOiledMachine-51-spend-cap-brief.

## 10. Reuse audit

The seams extended are the act record and its writer `write_act_record` (TOOL-dWellOiledMachine-32
S7, S8), the act read `read_act_records` (TOOL-dWellOiledMachine-53 S4) over the index's `record find`
and `record show` (TOOL-dTotalRecall-9 S3, S5), the ending verb `--exhausted` and
`derive_ending` (TOOL-dDeclaredLoop-31 S2, S3), and the close `verb_close`
(`tools/unattended/unattended.sh#verb_close`). The probe `python tools/codebase-map/reuse_lookup.py "sum
each build's token spend from act records and end the build at a cap"` ranked `sum`, `build`,
`records` and `resolve_caps` (`tools/policy/budgets.py`) by name stem; `resolve_caps` answers byte
size caps from the cap census and reads no spend. Scout D's `build_run_usage`
(`tools/runlog/model.py:1055`) and record lines (`tools/runlog/record.py:237-239`) hold at this base;
they measure a run window's usage from transcripts, which this unit leaves to the run record.

Recall terms used: `python tools/memory-recall/query.py "how is a build's spend measured and capped"
--terms "build.spend-cap trace.cost spend trend measured cap flow.on-exhausted item-budget act record
tokens wall"`
