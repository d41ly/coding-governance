# TOOL-dWellOiledMachine-34 — `gov trace <key>` and `gov why <key>` over the tracked records, one timeline engine bounded by `trace.rows`, and the health and stall logs folded into the journal grammar

**Status:** CLOSED · rev-9 · 2026-12-13 · node a · Tier-2 · base 0689e7fa · streams tooling · order 32 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0312@60d68fcb whole
**Carries:** node:policy-key.trace.rows

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-34-deviation-341.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-34-deviation-341.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-34-deviation-342.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-34-deviation-342.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-34-deviation-343.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-34-deviation-343.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-34-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-34-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1414.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1414.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1415.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1415.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1416.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1416.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1417.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1417.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1418.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-34-deviation-1418.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-34-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-34-1-spec-reviewer.md) | journal | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-3-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-3-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-4-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-4-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-handback-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-handback-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-34-rev9-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-34-rev9-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

No record carries a key to its cause and no verb walks one: four past events each took six sources
and eight or nine lookups to rebuild (gap-rt-25), and the health and stall logs carry no key at all,
so a reap joins its bar only by the matching second (gap-rt-27). This unit gives gov `gov trace <key>`
and `gov why <key>` over the tracked records, the commits, the journals and the act's transcript. It
keeps runlog's `build_run_model` and the trace on one timeline engine, bounds each timeline by
`trace.rows` with every row filled, `not-local: node <x>` or `pruned`, never empty, and folds the
health and stall logs into the journal grammar, keyed (P35).

## 2. Scope (IN)

- **S1** — The key's reader. `read_trace_rows(repo)` in the new `tools/runtime/trace.py` reads
  `trace.rows` (`tools/policy/catalogue.toml@e2b2532a:1771-1775`: `60`, `120` or `all`, default `120`)
  once per verb, through `python <prefix>/policy/policy.py get trace.rows` (I31) as a subprocess; a
  refused read takes 120 with one `trace — NOTE · <why>` line. Observed by AC2.
- **S2** — `gov trace <key>`, `python trace.py trace <key>`, a `[[command]]` row of
  `tools/runtime/kit.toml` (`verb = "trace"`, `terminal = true`, a read naming no next step). The key
  is an act id (`act-<12 hex>`), a harness session id, a commit sha, a record id or an item instance
  key (I14). `read_trace_events(repo, key)` reads each source below once per verb and none through the
  record index (§8 F5). The walk follows `made-by`, `runs-in` and `caused-by` (PLAY-dOrderedCharter-28
  S1) one hop each way from the key and from the act it resolves to, so a trace runs at most two record
  greps. Observed by AC1, AC7.
  - The records naming the key: one `git grep -n -E` over the tracked `*.md` files for a head edge
    line naming the key as a whole token. The lines are the `**Caused-by:**`, `**Made-by:**` and
    `**Serves:**` header lines and the typed kinds' `- **Made-by:**` and `- **Caused-by:**` fields,
    the forms `tools/memory-tree/tree_lib.py#read_header_edges` reads, and the act record's `Act`,
    `Session`, `Cause` and `Transcript` fields (TOOL-dWellOiledMachine-32 S7). Each hit's time is the
    commit that added its path, read for every hit in one `git log --diff-filter=A` call.
  - The act's pending record, where the key is or resolves to an act id, through this kit's own
    `tools/runtime/act.py#read_act`, so an act whose record is not yet committed is traced on its node.
  - The commits whose `Gov-Act:` or `Gov-Session:` trailer names the key or its act
    (TOOL-dWellOiledMachine-33), through `tools/runtime/bindings.py#read_commits`
    (TOOL-dDeclaredLoop-23 S3) over `HEAD`, narrowed by `--grep` and `--fixed-strings` to the key; a
    commit-sha key reads that one commit.
  - The journal lines keyed `act=` or `session=` for it, through `read_journal`
    (TOOL-dWellOiledMachine-16 S1) over every producer file.
  - The act's transcript pointer `transcript=<harness>:<session>` (TOOL-dWellOiledMachine-32 S6),
    resolved on this node by the inline block `session_glob_py` (§8 F4). That block is the shape check,
    the one glob of `<projects_root>/*/<sid>.jsonl` and the inside-root refusal of
    `tools/runlog/extract.py#resolve_session_tree`, with `tools/runlog/extract.py#resolve_projects_root`.
    It is canonical in `extract.py`, which `resolve_session_tree` calls, and carried byte-identical by
    `trace.py` under a `session_glob_py` row of `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS`,
    since the runtime kit imports no sibling kit (TOOL-dGroundRules-1 §4; PLAY-dOrderedCharter-7
    :202-205).
- **S3** — Every row filled. `render_trace_row(event)` prints
  `<utc> · <source> · <kind> · <subject> · <detail>`; a cell whose source lives on another node
  reads `not-local: node <x>`, `x` the act record's `node` where it is not this node's fleet tag; a
  cell whose journal window `runtime.journal` has pruned reads `pruned`, judged by the producer
  file's oldest retained `t` being later than the event's time; and an empty cell raises, so no row
  prints with a hole. Observed by AC1.
- **S4** — One timeline engine. `derive_timeline(events, rows)` orders events by
  `(t, source, kind)`, the key `build_run_model` sorts by (`tools/runlog/model.py@07793aef:1861,1880`),
  keeps the newest `rows` under a number and every row S2 gathered under `all`, and prints
  `trace — <n> earlier row(s) beyond trace.rows <k>` when it cuts. It is the inline block
  `timeline_py`, canonical in `trace.py` and carried byte-identical by `tools/runlog/model.py` under a
  `timeline_py` row of `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS`, since runlog is
  copy-installed and imports no sibling kit (TOOL-dWellOiledMachine-16 §4). `build_run_model`'s two
  sorts call it with `all`. Observed by AC2, AC5.
- **S5** — `gov why <key>`, `python trace.py why <key>`, a second `[[command]]` row (`verb = "why"`,
  `terminal = true`). `derive_why_chain(repo, key)` walks `caused-by` upward, one hop per record, from
  the key to its act, the act's item instance key (`Cause`), its work order (`Work-order`), the unit's
  spec and the ask the spec's status tail names by `closes` or `advances`, until a record names no
  cause or a key repeats. Each hop finds its record through `read_record_path(repo, key)`, one
  `git ls-files` call over the key's two file-name forms: a record key's `<key>.md` anywhere in the
  tree, the stem rule `tools/memory-tree/record_causes.py#check_cause_target` resolves a cause by, and
  a unit id's spec `*-spec-<key>.md`. It reads that file's head in S2's line forms, and an act id's hop
  reads its pending record through `read_act` first. It prints `why — <hop> · <id> · <source>` per hop
  with S3's filling rule, and a key that no tracked file and no pending record holds ends the chain with
  `why — end · <id> · no record`. Observed by AC1, AC7.
- **S6** — `build_run_model` on the one engine, its record reads unchanged. Beyond S4's two sorts, no
  read of `build_run_model` goes through the record index. `tools/runlog/model.py#read_units` lists
  the build's specs from the filesystem, and `tools/runlog/model.py#read_ledger_lines` and
  `tools/runlog/model.py#read_review_records` read the paths the run's commits touched, as built. Its
  journals already go through the core grammar's inline `read_journal`
  (`tools/runlog/model.py#read_journals`), and its trailer reads, `tools/runlog/model.py#read_git_range`,
  are TOOL-dDeclaredLoop-23's to re-point onto `read_commits`, cited and never re-specced. So a
  copy-installed runlog with no memory-tree kit beside it builds the same model, and no reader meets
  `record find`'s 40-row cap. The run record built over a recorded run is unchanged field for field.
  Observed by AC5.
- **S7** — The stall log folded. `tools/unattended/stall-recorder.js` writes each stall through the
  journal writer's CLI, `python journal.py write stall session=<id> slug=<slug> error=<class>`
  (TOOL-dWellOiledMachine-16 S4), the class `stall` already one of `JOURNAL_CLASSES`, in place of its
  sidecar line. `journal.py` gains `read [--producer <p>] [--class <c>] [--key <k=v>]… [--since <epoch>]
  [--last <n>]`, printing the matching lines through `read_journal`, so no reader parses a line itself.
  The sidecar `<git-dir>/unattended/stall.<slug>.log` is retired as a write home.
  The sidecar's read sites at `dc630854` are the writer's header
  (`tools/unattended/stall-recorder.js@3b948df4:19-24`), `tools/unattended/README.md@daaf376d:303`,
  the `last-stall` read inside `tools/unattended/unattended.sh#derive_liveness`
  (`tools/unattended/unattended.sh@d8e29a4b:13131-13134`), re-pointed to S7's read verb filtered to the
  slug's last stall line, and the suites' cases (`tools/unattended/stall-recorder.test.sh@6fdfca08:331`,
  `tools/unattended/unattended.test.sh@322f13cc:11412-11415`).
  **Readers:** by name: `tools/unattended/stall-recorder.js`, `tools/unattended/README.md`,
  `tools/unattended/unattended.sh`, `tools/unattended/stall-recorder.test.sh` and
  `tools/unattended/unattended.test.sh`, each in this unit · by value: `print_liveness` in
  `tools/unattended/unattended.sh` prints the fact verbatim, and the liveness verdict decides nothing
  on it. Observed by AC3.
- **S8** — The health log folded. The `health_log_py` and `health_log_sh` blocks
  (`tools/lib/health_log.py`, `tools/lib/health-log.sh`) render each event as one grammar-v1 line,
  `v=1 t=<epoch> p=health ev=once class=<event> source=<source> <key> detail=<detail>`, TAB-separated,
  appended to `<git-common-dir>/runlog/health.log`, the key `act=<GOV_ACT>`, else
  `session=<CLAUDE_CODE_SESSION_ID>`, else `session=none`; `PRODUCER_FILES` gains
  `"health": "health.log"` inside `journal_grammar_py`, so `runtime.journal` prunes it too. The
  declaration case `tools/runlog/selftest.py#test_kit_declarations`, which compares `PRODUCER_FILES`
  whole with the four producers (`tools/runlog/selftest.py@bf742827:1233-1235`), gains
  `"health": "health.log"`. The producers paragraph of `tools/runtime/README.md`
  (`tools/runtime/README.md@2dc49329:51-53`), which names four files, names five, and says the pocket
  also holds the retired `health.v0.log` (§4 Migration), outside grammar v1 and read by nothing. The
  blocks keep their signatures, their trim at `HEALTH_LOG_CAP_LINES` and their never-raise rule, and
  stay byte-identical in every carrier. `<git-common-dir>/health.log` is retired as a write home.
  `tools/run-gates/run-gates.sh` gains `write_retired_health_log <common>`, run over `RG_COMMON`
  beside its `RG_HEALTH_LOG` derivation (`tools/run-gates/run-gates.sh@4b3a3a20:2448-2452`) and so
  before any leg. It moves a node's old `<common>/health.log` to `<common>/runlog/health.v0.log` when
  that name is free, and otherwise moves nothing (§4 Migration, §8 F7). The
  carriers are twelve (DERIVED: `git grep -l '^# >>> health_log_' -- tools skills`, the suites' plants
  aside): `tools/lib/health_log.py`, `tools/lib/health-log.sh`, `skills/session-kickoff/manifest-check.sh`,
  `tools/check-wiring.sh`, `tools/process-monitor/reap.py`, `tools/run-gates/run-gates.sh`,
  `tools/run-gates/post-merge.sh`, `tools/run-gates/run-selftests.sh`, `tools/push-main.sh`,
  `tools/memory-tree/gov-claim.sh`, `tools/runtime/bindings.sh` and `tools/unattended/lib-unattended.sh`.
  The old file's read sites at `dc630854` are `render_health_cell`, re-pointed to S7's read verb over
  the `health` producer through the kit resolver it carries, `resolve_kit_file`, and the suites reading
  the file at its old home or by TAB position, each re-pointed in this unit to the read verb's
  `--producer health` form (§8 F6): `skills/session-kickoff/manifest-check.test.sh@8c02cc93:2628-2647`,
  `skills/session-kickoff/card-store.fixture.sh@1193d213:1197-1198`,
  `tools/check-wiring.test.sh@0af365a9:518,1375,2096,2136,2217,2251,2345,2359`,
  `tools/unattended/unattended.test.sh@322f13cc:20775-20784,21029-21049,24019`,
  `tools/unattended/resume-tick.test.sh@b3acb16c:403-608`,
  `tools/run-gates/run-gates.test.sh@f010fc0e:3867-3888`,
  `tools/run-gates/run-gates.turnstile.test.sh@69667a23:505,848,1105,1294` and
  `tools/process-monitor/selftest.py@88271f63:1267-1276,2701-2712`.
  `tools/process-monitor/tether.py#resolve_home` takes its common dir from the folder holding the
  health log, and tether's registry `procmon/` and its `sweeps.log` live under that dir
  (`tools/process-monitor/tether.py@4db00d70:108-113,731-732,821-822`), so the move would carry both
  under `runlog/`. It is re-pointed to `tools/process-monitor/owner.py#derive_repo_common` of the
  root, through which `owner.py --print` already reads the same registry
  (`tools/process-monitor/owner.py@a75a7b4f:1054`). It keeps its `(common_dir, health_log)` return,
  still takes the log from `resolve_health_log`, and refuses where the common dir is empty. The
  process-monitor selftest's `test_tether_reads_an_ending_target_as_gone` opens `sweeps.log` under the
  health log's folder (`tools/process-monitor/selftest.py@88271f63:2763-2764`). It is re-pointed to the
  common dir that `git -C <repo> rev-parse --path-format=absolute --git-common-dir` prints, a read
  that shares nothing with `resolve_home`. The appenders that call `add_health_event` keep its
  signature and only append: `tools/check-wiring.sh`'s `CW_HEALTH_LOG` writers
  (`tools/check-wiring.sh@dd35ddf8:900,1015,1033,1938,2079`), `tools/lib/gov-feed.sh` and
  `tools/lib/owned-scratch.sh`; `tools/process-monitor/tether.py` appends the same way beside its
  re-pointed home.
  **Readers:** by name: `skills/session-kickoff/manifest-check.sh`,
  `skills/session-kickoff/manifest-check.test.sh`, `skills/session-kickoff/card-store.fixture.sh`,
  `tools/check-wiring.test.sh`, `tools/unattended/unattended.test.sh`,
  `tools/unattended/resume-tick.test.sh`, `tools/run-gates/run-gates.test.sh`,
  `tools/run-gates/run-gates.turnstile.test.sh`, `tools/process-monitor/selftest.py`,
  `tools/process-monitor/tether.py`, `tools/runlog/selftest.py`, `tools/runtime/README.md` and the
  twelve carriers, each in this unit · by value: `render_health_cell`, which counts events per source
  and event in a window, re-pointed above; `tools/memory-tree/record_kinds.py#check_pockets`, which
  lists the common dir's top entries and reds one no row homes, kept green by the narrowed
  `health-logs` row and `write_retired_health_log` (§4 Migration); and the appenders, which only
  append. Observed by AC4, AC8, AC9.
- **S9** — The page `help/runtime.md` gains the two verbs, their key forms, `trace.rows`, the
  filling rule and the folded logs, with the old health log's move to `health.v0.log` and its
  reverse. Observed by AC6.

## 3. Non-goals (OUT)

- The act record, its cost and its transcript pointer: TOOL-dWellOiledMachine-32. The `Gov-*`
  trailers: TOOL-dWellOiledMachine-33. The binding ref and `not-local` at the landing:
  TOOL-dWellOiledMachine-39.
- The one index, `record find` and `record show`: TOOL-dTotalRecall-9's, and not called by this unit
  (§8 F5). The cost of the served view's record scan belongs to the memory-tree kit's own build, and
  `tools/memory-tree/record_find.py` is not changed here.
- `read_git_range` onto `read_commits`: TOOL-dDeclaredLoop-23's consumer table.
- The journal grammar's move and retention: TOOL-dWellOiledMachine-16.
- The node-local grammars this clause does not name, the task ledger, the landed log and the recall
  queries: no clause of this unit moves them.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-16` — `write_journal_line` and `read_journal`, the lines `gov trace` reads by key and the writer the stall recorder calls
- **consumes-from** `TOOL-dWellOiledMachine-33` — `Gov-Act:`, the trailer `gov trace` walks from a commit to its act
- **consumes-from** `TOOL-dWellOiledMachine-32` — `act`, the act records and the pending record whose `node`, `cause` and `transcript=` the trace and the why chain read
- **consumes-from** external — TOOL-dDeclaredLoop-23's `read_commits`; PLAY-dOrderedCharter-28's edge types; TOOL-dTotalRecall-19's header edge forms, which the trace's record grep matches
- **hands-off** `TOOL-dWellOiledMachine-65` — S7's stall journal line and `journal.py read`, which that unit gives a `reset` key and points the limit hold at (finding 3)
- **hands-off** `TOOL-dWellOiledMachine-79` — `journal.py read` (finding 48), which the spec audit's minors batch repairs; this unit re-points the four health suites first (§8 F6)
- **hands-off** `TOOL-dWellOiledMachine-90` — `journal.py read --producer health`, through which the four suites read the health events (findings 25, 44, 67); this unit re-points them first (§8 F6)

## 4. Design

### Evidence

- One timeline engine exists, runlog's `RunModel` (`tools/runlog/model.py#RunModel`), built by
  `tools/runlog/model.py#build_run_model` for one run of one build; its callers are
  `tools/runlog/runlog.py@4a2b6670:507,536` and `tools/runlog/record.py@aebb4e89:1465`. There is no
  trace or why verb and no row cap.
- The health log's line is four TAB fields with no key (`tools/lib/health_log.py@e7a54961:10-13`); the
  stall sidecar's line is `<utc> <session> <class> <payload>` under `<git-dir>/unattended/`
  (`tools/unattended/stall-recorder.js@3b948df4:19-24`).
- One unattended run alone held 259 model events (v2:1396, the owner's AP-23), which `trace.rows`
  bounds.
- The record index cannot carry a per-verb read. `gov_record.py find` and `show` crash at `dc630854`
  in `tools/playbook/tag_index.py#load_extractors`, the defect TOOL-dWellOiledMachine-977 repairs. With
  that repair applied in memory, one `gov_record.py show TOOL-dWellOiledMachine-34` ran past a 900 s (PINNED 2026-12-13)
  timeout inside `tools/memory-tree/record_find.py#scan_records`, which
  `tools/memory-tree/record_find.py#read_section` runs over every record of the served view before it
  filters by key (PINNED 2026-12-13, run wf_9c9b7cbd-244). And `find` stops at `FIND_CAP` rows, 40
  (`tools/memory-tree/record_find.py@d746c45f:60`), against this build's 140 spec files (DERIVED:
  `ls memory/builds/dWellOiledMachine/spec | wc -l`).
- The git reads S2 and S5 use in its place cost about a second (§5).

### A trace, by example

```
$ python trace.py trace act-0123456789ab
2026-10-26T09:00:01Z · act · launch · act-0123456789ab · item build.unit@1·1#TOOL-fx-2 · node a
2026-10-26T09:04:10Z · journal · refusal · act-0123456789ab · rule fx-guard/locked-file
2026-10-26T09:09:55Z · git · commit · 3f9c2a71 · Gov-Act act-0123456789ab · Pass TOOL-fx-2
2026-10-26T09:10:02Z · transcript · session · 5f0c… · not-local: node b
2026-10-12T08:00:00Z · journal · stall · act-0123456789ab · pruned
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `read_trace_rows`, `read_trace_events`, `read_record_path`, `render_trace_row`, `derive_why_chain` | Python functions in `trace.py` | `read`, `render`, `derive`, OK |
| `derive_timeline` | Python function, inline block `timeline_py` | `derive`, OK |
| `trace`, `why` | `[[command]]` verbs of the runtime kit | none |
| `read` | `journal.py` verb | none |
| `write_retired_health_log` | shell function in `run-gates.sh` | `write`, OK |
| `health` | journal producer | none |
| `health.v0.log` | the retired health log's name under `runlog/` | none |
| `trace —`, `why —` | output lines | none |

Each Python function name was asked of `python tools/lexicon/lexicon.py --suggest <name> --as
py.function`, and `write_retired_health_log` of the same command `--as sh.function`; each printed OK.

### Migration

The two logs are node-local and capped, so no line is carried into a new file: the first write after
the unit lands starts it. The stall sidecar is left where it is, read by nothing, and the help page
says it may be deleted.

The old health log is not left in place. The pocket arm of the `record-kinds` leg,
`tools/memory-tree/record_kinds.py#check_pockets`, reds each top-level entry of the common dir that
no row's home matches, and this node's common dir holds `health.log` (PINNED 2026-12-13:
`ls "$(git rev-parse --git-common-dir)"`). So the `health-logs` row of
`tools/memory-tree/record-kinds.toml` is narrowed, not re-homed (§8 F7). Its home
(`tools/memory-tree/record-kinds.toml@69c3d683:620-632`) becomes `<git-common-dir>/procmon-stamp`
alone, and its writer becomes `procmon-hook.js`, the stamp's writer
(`tools/process-monitor/procmon-hook.js@eea5d911:118`). The `runlog-journal` row's
`<git-common-dir>/runlog/*` (`tools/memory-tree/record-kinds.toml@69c3d683:564-576`) already homes
`<git-common-dir>/runlog/health.log` and `<git-common-dir>/runlog/health.v0.log`, so no second row
names either.
`python tools/memory-tree/record_kinds.py --write` re-renders the row in the `gen:record-kinds` region
of `tools/memory-tree/HYGIENE.template.md` (`tools/memory-tree/HYGIENE.template.md@eb1b16f1:901`).
`memory/HYGIENE.md`, the kit's rendered copy of that template
(`tools/memory-tree/kit.toml@a629e6b9:68-71`), takes the same line (`memory/HYGIENE.md@f073ab53:901`).

The up step is `write_retired_health_log` (S8), which every bar run makes before its first leg: where
`<common>/health.log` exists and `<common>/runlog/health.v0.log` does not, it moves the first to the
second. The old lines are kept, homed by `runlog-journal`, and read by nothing, since every journal
reader opens a file by its `PRODUCER_FILES` name (DERIVED:
`git grep -n "PRODUCER_FILES\[" -- tools`). The down is the reverse move, which the help page names.

### Files touched (estimate)

- `tools/runtime/trace.py`
- `tools/runtime/journal.py`
- `tools/runtime/kit.toml`
- `tools/runlog/model.py`
- `tools/runlog/extract.py`: the `session_glob_py` block, which `resolve_session_tree` calls
- `tools/runlog/runlog_lib.py`
- `tools/lib/health_log.py`
- `tools/lib/health-log.sh`
- `tools/lib/resolve-python.test.sh`
- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/card-store.fixture.sh`
- `tools/check-wiring.sh`
- `tools/check-wiring.test.sh`
- `tools/process-monitor/reap.py`
- `tools/process-monitor/tether.py`
- `tools/process-monitor/selftest.py`
- `tools/runlog/selftest.py`
- `tools/runtime/README.md`
- `tools/memory-tree/record-kinds.toml`
- `tools/memory-tree/HYGIENE.template.md`: the `gen:record-kinds` region `record_kinds.py --write`
  renders
- `memory/HYGIENE.md`: the kit's rendered copy of that template
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/post-merge.sh`
- `tools/run-gates/run-selftests.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/run-gates.turnstile.test.sh`
- `tools/push-main.sh`
- `tools/memory-tree/gov-claim.sh`
- `tools/runtime/bindings.sh`
- `tools/unattended/lib-unattended.sh`
- `tools/unattended/stall-recorder.js`
- `tools/unattended/stall-recorder.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/resume-tick.test.sh`
- `tools/unattended/README.md`
- `help/runtime.md`

### Alternatives rejected

- **A second timeline engine in the runtime kit.** The clause asks for one; runlog cannot import the
  runtime kit, so the engine is one inline block under a parity row.
- **Mapping the two logs' old lines at read time.** Their lines carry no key, so a read-side fold
  joins nothing gap-rt-27 asks for.
- **Reading the records through `gov_record.py find` and `show`.** One `show` ran past 900 s (PINNED 2026-12-13) and
  `find` stops at 40 rows (§4 Evidence, §8 F5).
- **TOOL-dWellOiledMachine-32 §8 F6's uncapped `find --all`.** It is unbuilt
  (TOOL-dWellOiledMachine-32 §8 F8), and it runs the same whole-record scan.

## 5. Production-readiness checklist

- security — the verbs read only; a journal line passes the grammar's redaction at write; a
  transcript on another node is named by node, never fetched; the key reaches `git grep` and
  `git log` as one argument with `--fixed-strings` or an escaped pattern, never through a shell.
- perf / scale — measured at `dc630854` on this repository, three runs each (PINNED 2026-12-13): the
  edge-line `git grep` over 17,497 tracked `*.md` files took 359-372 ms; the adding-commit
  `git log --diff-filter=A` over its 11 hits for `TOOL-dWellOiledMachine-34` took 209 ms; the trailer
  `git log --grep --fixed-strings` over 13,461 commits (PINNED 2026-12-13) took 221-226 ms; and one `git ls-files` key
  lookup took 80-83 ms. A trace runs at most two record greps, one adding-commit log, one trailer log,
  the node's journal files and one transcript glob, about 1.2 s of git. A why chain runs one
  `git ls-files` and one file read per hop, and stops at a repeated key. AC7 holds both verbs under
  10 s (PINNED 2026-12-13) here. `build_run_model` gains no read.
- error / empty / loading states — an unknown key prints `trace — none · no record names <key>`; an
  unreadable key reads 120 with a NOTE; a why hop with no record ends the chain with `why — end`.
- observability — the cut line names how many rows `trace.rows` hid.
- risks — a carrier of the health block drifting from the others, which the parity row reds. The
  trace's edge-line pattern restates the header forms `tools/memory-tree/tree_lib.py#read_header_edges`
  reads, so a new form there is unseen by S2 until the pattern gains it. The trace does not see a
  record naming the key in its prose alone, or an untracked record. A node whose common dir holds
  both `health.log` and `<common>/runlog/health.v0.log` keeps the first in place, and its `record-kinds` leg
  reds with the pocket arm's own remedy line until the operator moves it. `write_retired_health_log`
  runs at a bar run alone, so `record_kinds.py --check` run by hand before a node's first bar run
  after the unit lands reds the same way.
- testing — the fixture cases AC1 to AC5, the repository read AC7, the probes AC8 and AC9, and the
  arms in §7.
- migration — §4 Migration.
- user docs — `help/runtime.md` (S9).

## 6. Acceptance criteria

The fixture `python trace.py --fixture` builds a scratch clone under `%TEMP%` with a short name and
replays four recorded events: an act's commit carrying `Gov-Act:`, a refusal journal line of that
act, an act whose record names node `b` and whose transcript lives there, and a stall line older than
`runtime.journal`'s cutoff.

- **AC1** — When the fixture runs, each of the four events is answered by one call of
  `python trace.py trace <key>` or `python trace.py why <key>`: the commit's trace names its act and
  session, the refusal's why chain reaches the act's item and unit, the other node's transcript row
  reads `not-local: node b`, the old stall row reads `pruned`, and no row carries an empty cell.
  Red when: any event needs a second query, or a row prints empty.
- **AC2** — When the planted policy file sets `trace.rows = 60` and the key names 75 events,
  `python trace.py trace <key>` prints 60 rows and `trace — 15 earlier row(s) beyond trace.rows 60`;
  under `all` it prints 75.
  Red when: the bound is ignored or the cut is silent.
- **AC3** — When `node stall-recorder.js` reads a planted `StopFailure` payload for a bound run,
  `runtime.log` gains a `class=stall` line keyed `session=`, no `stall.<slug>.log` is written, and
  `unattended.sh --liveness <slug>` prints that line's fields as `last-stall:`.
  Red when: the stall is written to its sidecar, or the liveness fact still reads the sidecar.
- **AC4** — When `add_health_event` runs under `GOV_ACT=act-0123456789ab`, the runlog folder's `health.log` gains
  one line `check_line` admits, carrying `p=health` and that `act`; with neither variable it carries
  `session=none`; and `manifest-check.sh --card --write` prints its `health —` cell from the new file.
  And `python -c` printing `sorted(PRODUCER_FILES)` from `journal.py` and from `runlog_lib.py` names
  five producers, `health` among them, and `grep -n "PRODUCER_FILES" tools/runtime/README.md` shows
  the paragraph naming five files and `health.v0.log`.
  Red when: a health line carries no key, fails the grammar, or the card reads the old file; or a
  `PRODUCER_FILES` copy or the README paragraph still names four.
- **AC5** — When `build_run_model` rebuilds a run from the runlog fixture's planted history, with no
  memory-tree kit beside the runlog kit, the output of `render_model_json` is byte-identical to the
  copy recorded before the unit, and the parity rows `timeline_py` and `session_glob_py` compare each
  block in `trace.py` with its copy in `model.py` and `extract.py`.
  Red when: the re-pointed engine moves a field, the model needs the memory-tree kit, or any two
  copies drift.
- **AC6** — When `grep -n "trace.rows"` runs over the runtime kit's page `runtime.md`, the section
  names both verbs, the three values, `not-local` and `pruned`, and `grep -n "health.v0.log"` over
  the page finds the move and its reverse.
  Red when: any of them is missing.
- **AC7** — When `python trace.py trace TOOL-dWellOiledMachine-34` and
  `python trace.py why TOOL-dWellOiledMachine-34` run in this repository, each exits 0
  within 10 s (PINNED 2026-12-13); the trace's rows name this unit's records, and the why chain's last hop names
  `TOOL-dWellOiledMachine-62`.
  Red when: either verb runs past 10 s (PINNED 2026-12-13), as a read through `gov_record.py show` does, or a row prints
  empty.
  figure: the 10 s ceiling is PINNED (2026-12-13) against about 1.2 s of git reads measured in §5.
- **AC8** — When `write_retired_health_log`, read out of S8's bar runner by its function lines and
  sourced, runs over a scratch common dir holding a planted old `health.log`, that file is at
  `<common>/runlog/health.v0.log` byte-identical and no `health.log` is left at the top; a second run, and a
  run over a dir holding both names, moves nothing. And `grep -n -A4 'name = "health-logs"'` over
  `record-kinds.toml` shows the row's home as `<git-common-dir>/procmon-stamp` alone and its writer
  `procmon-hook.js`; `python tools/memory-tree/record_kinds.py --write` then
  `git diff --exit-code -- tools/memory-tree/HYGIENE.template.md` exits 0; and the `health-logs` line
  of `memory/HYGIENE.md` equals the template's.
  Red when: the old file stays at the top or changes, a second run moves anything, the row still
  names `<git-common-dir>/health.log`, or either render differs from what `--write` writes.
- **AC9** — When the health block has written `<common>/runlog/health.log` in a scratch clone,
  `python -c` importing `tether` from `tools/process-monitor` prints `resolve_home(<clone>)[0]`, and it
  equals that clone's `git rev-parse --path-format=absolute --git-common-dir`, compared normcased and
  through `realpath`, never a dir ending in `runlog`.
  Red when: the home is taken from the health log's folder, so the registry or `sweeps.log` would
  land under `runlog/`.

## 7. Gates

`pre-push run-log line` · `runlog selftest` · `run-gates run-log line` · `policy fixtures` · `manifest-check self-test` · `scratch-guard self-test` · `runtime points registry` · `lexicon naming predicates` · `transition-audit arms` · `straggler-guard arms` · `measure-legs selftest` · `routed-commits selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `process-monitor census selftest` · `format-guard self-test` · `runtime selftest` · `runtime bindings fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `run-selftests self-test` · `record-kinds` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

New arm: tools/runtime/trace.py · covers AC1 AC2 AC3 · the four replayed events and a planted stall, staged against a trace that walks no edge, renders an absent source as an empty cell and a liveness verb still reading the sidecar · none
New arm: tools/lib/resolve-python.test.sh · covers AC4 AC5 · one byte changed in `model.py`'s `timeline_py` block, one in `extract.py`'s `session_glob_py` block, and a health line written without its key · none
New arm: tools/run-gates/run-gates.test.sh · covers AC8 · a planted old `health.log` in a scratch common dir, staged against a `write_retired_health_log` that leaves it at the top · none
New arm: tools/process-monitor/selftest.py · covers AC9 · the ending-target case's `sweeps.log` read at the common dir git prints, staged against a `resolve_home` that takes the health log's folder · none

## 8. Open questions

- **F1 — Where does the one timeline engine live?** (a) An inline block canonical in `trace.py`,
  carried by `model.py` under a parity row; (b) `build_run_model` itself, called by `trace.py`; (c)
  the runtime kit importing runlog. (b) and (c) make the core depend on an observability kit, which
  the layer rule refuses (TOOL-dWellOiledMachine-16 §4). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — What key does a health line raised outside any act or session carry?** (a) `session=none`,
  a declared absence; (b) no line at all; (c) a node key. (b) loses the node tick's own repairs, and
  (c) is a key the clause does not name. Rung 1, the clause's "journal lines keyed by act or session".
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Is the fold at the writers or at the reader?** (a) The writers write grammar-v1 lines, keyed;
  (b) the reader maps the old formats. (b) adds no key, so gap-rt-27's join stays impossible. Rung 1,
  gap-rt-27. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — How does `trace.py` find a transcript on this node?** (a) An inline block `session_glob_py`,
  canonical in runlog's `extract.py` and carried by `trace.py` under a parity row, as F1 places
  `timeline_py`; (b) a runlog verb that `trace.py` runs by subprocess; (c) `resolve_session_tree` called
  in process. Rung 1: a kit imports no sibling kit (TOOL-dGroundRules-1 §4; PLAY-dOrderedCharter-7
  :202-205), which rules out (c). (b) makes the core depend on an observability kit, which F1 refuses by
  the layer rule. RESOLVED (agent, 2026-10-28, delegated): (a). widens: none · relaxes: none
- **F5 — How do `gov trace` and `gov why` read the records, now that the index cannot carry them?**
  Options: (a) one `git grep` over the tracked Markdown for the head edge lines naming the key, one
  `git ls-files` per why hop for a key's file, and `read_act` for a pending act, with no index read;
  (b) `gov_record.py find` for the records naming the key and `show` once per hop, consuming
  TOOL-dWellOiledMachine-977's loader repair; (c) TOOL-dWellOiledMachine-32 §8 F6's uncapped
  `find --all`. (b) fails AC7, since one `show` ran past 900 s (PINNED 2026-12-13) and `find` stops at 40 rows (§4
  Evidence), veto 1. (c) is unbuilt (TOOL-dWellOiledMachine-32 §8 F8) and runs the same whole-record
  scan, veto 1. (a) survives. TOOL-dWellOiledMachine-32 §8 F6, the owner's pick of 2026-10-29, set aside
  a git listing past the index as a second reader of the records, and named this unit among the
  readers its ask serves. That ruling answers a reader that enumerates a kind's whole population, that
  unit's `Acts` table; this unit reads the lines naming one key and enumerates no kind, so the pick
  stands for that table and this unit no longer waits on it. No read of this unit goes through
  `tools/playbook/tag_index.py#load_extractors`, so this unit declares no edge onto
  TOOL-dWellOiledMachine-977, whose brief item asked for one only because rev-7's reads went through
  that loader, and its order stays 32. Recommendation (a). RESOLVED (agent, 2026-12-13, delegated):
  (a), by `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` and the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-34-handback-brief, whose items ask for a design that needs
  neither an uncapped find nor a per-record scan.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: TOOL-dWellOiledMachine-32 §8 F6's naming of this unit among the readers its ask serves
- **F6 — Who re-points the suites that read the health log at its old home or by TAB position?**
  Options: (a) this unit, every suite S8 names, since the merge bar runs them at this unit's close;
  (b) TOOL-dWellOiledMachine-79 S35 and TOOL-dWellOiledMachine-90 S21, S34 and S53, at order 54 or
  later, as rev-7 left it. (b) leaves `tools/process-monitor/selftest.py` and the run-gates and
  resume-tick suites reading a file S8 no longer writes, red from this unit's close until theirs, which
  fails §7, veto 1. Recommendation (a); those units' items then find the four suites re-pointed, and
  their specs are theirs to amend. RESOLVED (agent, 2026-12-13, delegated): (a), by
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` and the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-34-handback-brief.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F7 — Is the `health-logs` row re-homed or narrowed, and what becomes of a node's old
  `<git-common-dir>/health.log`?** Options: (a) narrow the row to `<git-common-dir>/procmon-stamp`, and
  `run-gates.sh` moves the old file to `<git-common-dir>/runlog/health.v0.log` before any leg, its
  down the reverse move; (b) narrow the row and leave the old file in place, as rev-8's Migration did;
  (c) re-home the row's `health.log` glob to `<git-common-dir>/runlog/health.log`; (d) leave the row as
  it stands; (e) narrow the row and delete the old file. (b) and (c) each leave the old file an entry
  no row homes, which `tools/memory-tree/record_kinds.py#check_pockets` reds on every node holding
  it, this one at the close included, veto 1; (c) also homes `runlog/health.log` in a second row.
  (d) keeps a row whose home no writer writes, a follow-up left open. (e) loses the old lines with no
  down step, which veto 3 refuses. (a) survives. Recommendation (a). RESOLVED (agent, 2026-12-13,
  delegated): (a), by `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`
  and the brief 2026-12-13-prompt-TOOL-dWellOiledMachine-34-rev9-brief, whose item asks §4 Migration
  to say whether the row is re-homed or narrowed.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-65, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · S2, S4, Files touched, AC5, the second `New arm:` line, §8 (F4 added) and §10 moved. `record find` is read within its 40-row cap, fields per key through `record show`, and a capped population is named, citing TOOL-dWellOiledMachine-32 §8 F6 (TOOL-dTotalRecall-9 S3). The transcript is found through an inline `session_glob_py` block under a parity row, not runlog's `resolve_session_tree` in process (TOOL-dGroundRules-1 §4; PLAY-dOrderedCharter-7 :202-205). Source: the parents cross-check record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 80 and 82.
- rev-5 · 2026-12-03 · §7 · the leg line gains the driver populations and `tier2-review self-test` legs (`tools/unattended/unattended.sh`), `process-monitor census selftest` (`tools/process-monitor/reap.py`) and `format-guard self-test` (`tools/runlog/extract.py`), whose guards the files touched trip, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief; the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck lists no row for this spec.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-13 · §7 · re-ordered from 53 to 32, so that TOOL-dWellOiledMachine-7, which reads this
  unit's `session_glob_py` block, can build at order 33 without moving its consumers; all this unit consumes
  (TOOL-dWellOiledMachine-16, -32, -33) is CLOSED and all that consumes it sits at order 54 or later. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief, folded by M3 at the main loop. §7 gains the runtime points registry leg `tools/runtime/trace.py` trips.
- rev-8 · 2026-12-13 · the title · §1 · §2 S1, S2, S4 to S8 · §3 · §3 Edges · §4 Evidence, Inventory,
  Files touched, Alternatives rejected · §5 · §6 AC5, AC7 (added) · §7 · §8 F5, F6 (added) · §10 · the
  builder of rev-7 (run wf_9c9b7cbd-244) handed it back: S2, S5 and S6 read through `gov_record.py find`
  and `show`, which crash at HEAD, stop at 40 rows and ran past 900 s (PINNED 2026-12-13) for one key. The trace and the why
  chain now read the tracked records through `git grep` and `git ls-files` and a pending act through
  `read_act`, and `build_run_model` keeps its filesystem reads, so no read goes through the index and no
  edge onto TOOL-dWellOiledMachine-977 is declared (F5); the order stays 32, ahead of
  TOOL-dWellOiledMachine-7 at 33. §5 pins the measured git costs, and AC7 bounds both verbs at 10 s (PINNED 2026-12-13). S8
  names the twelve carriers, and this unit re-points every suite reading the old health log (F6). Every
  bare line citation is re-cited by symbol or blob-pinned line, the `last-stall` reader, `trace.rows`,
  `render_health_cell` and the `model.py` readers among them. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-34-handback-brief.
- rev-9 · 2026-12-13 · §2 S8, S9 · §4 Inventory, Migration, Files touched · §5 · §6 AC4, AC6, AC8 and
  AC9 (added) · §7 · §8 F7 (added) · §10 · the builder of rev-8 (run wf_d22a7cd7-b51) handed it back
  over three gaps the move to `runlog/health.log` opens. `tether.py#resolve_home` took its common dir
  from the health log's folder, so it is re-pointed to `owner.py#derive_repo_common`, and the
  process-monitor selftest's `sweeps.log` read to the common dir git prints. The runlog selftest's
  declaration case and the runtime README gain the `health` producer. The `health-logs` row is
  narrowed to `procmon-stamp`, and the bar's first step moves a node's old file to
  `<git-common-dir>/runlog/health.v0.log`, since the pocket arm reds an unhomed common-dir entry (F7). S8 also cites the
  selftest's second TAB-position health read. §7 gains `record-kinds` and `kit/dogfood doc parity`,
  which grade the row and its render. Order stays 32. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-34-rev9-brief.

## 10. Reuse audit

The seams extended are runlog's timeline in `build_run_model` (`tools/runlog/model.py#build_run_model`,
its sorts at `tools/runlog/model.py@07793aef:1861,1880`), the journal grammar's `read_journal` and the
writer CLI (TOOL-dWellOiledMachine-16 S1, S4), the health-log blocks (`tools/lib/health_log.py`,
`tools/lib/health-log.sh`), the parity table `PARITY_ROWS` in `tools/lib/resolve-python.test.sh`,
`resolve_session_tree`'s glob (`tools/runlog/extract.py#resolve_session_tree`), carried as an inline
block, this kit's own pending-act reader `tools/runtime/act.py#read_act` and trailer reader
`tools/runtime/bindings.py#read_commits`, and the header edge forms of
`tools/memory-tree/tree_lib.py#read_header_edges`. Tether's home reuses
`tools/process-monitor/owner.py#derive_repo_common`, the common-dir reader `owner.py --print` already
reads the same registry through, and the narrowed row is rendered by the kit's own
`python tools/memory-tree/record_kinds.py --write`. The probe `python tools/codebase-map/reuse_lookup.py
"walk every record from a key to its cause and print a bounded timeline"` ranked `key`, `keys`,
`records`, `walk` (`tools/memory-tree/corpus_ids.py`) and `extract_records` by name stem; `walk` walks
the corpus for ids and joins no cause. The probe `python tools/codebase-map/reuse_lookup.py "find the
file of a record id by its file name and read its caused-by header"` ranked `read_text`, `read`,
`read_bytes` and `records` by name stem; by name, `tools/memory-tree/record_causes.py#read_record_paths`
lists every record and `tools/runlog/record.py#resolve_record_path` names a run record's write path,
and neither is reachable from the runtime kit, so no existing seam fits `read_record_path`. Scout C's
`build_run_model` callers and `read_git_range` line hold at this base; scout C's I3 health-log claim is
the four-field line confirmed at `tools/lib/health_log.py@e7a54961:10-13`. The recall query below
crashed at `dc630854` in `tools/playbook/tag_index.py#load_extractors`, TOOL-dWellOiledMachine-977's
defect, so it returned nothing; its terms are kept for M7's re-run.

Recall terms used: `python tools/memory-recall/query.py "how do gov trace and gov why read records by
key without the record index" --terms "gov trace gov why trace.rows git grep caused-by made-by read_act
record find show FIND_CAP scan_records"`
