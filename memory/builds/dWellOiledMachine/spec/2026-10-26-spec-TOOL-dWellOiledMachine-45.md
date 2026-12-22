# TOOL-dWellOiledMachine-45 — the admission queue: every spawn and Workflow call waits its turn under `runtime.agents-in-flight`, clamped to the share it can hold, and handed to the executor past the hook's hold

**Status:** CLOSED · rev-6 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 37 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0323@eafe421b whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-56 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-45-deviation-451.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-45-deviation-451.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-45-deviation-452.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-45-deviation-452.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-45-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-45-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1465.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1465.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1466.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1466.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1467.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-45-deviation-1467.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-45-2-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-45-2-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-45-3-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-45-3-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-45-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-45-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-45-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-45-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-45-rev6-brief.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-45-rev6-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

A direct spawn over the agent limit is refused by the harness with "Do not retry", and only the
agents inside one Workflow run queue, by the harness's own per-run setting (gap-rt-36). The
in-flight ledger (TOOL-dWellOiledMachine-43) and the supervisor's reservations
(TOOL-dWellOiledMachine-9) count every agent, but each caller re-asks for room on its own: nothing
keeps them in order, a cap larger than any share waits for room it can never have, and a call that
outlives the hook's hold is denied. This unit is Runtime's admission queue (I24): every agent spawn
and Workflow call a driver, an executor or an attended session makes takes a FIFO ticket and starts,
in order, when the agents in flight and the outstanding reservations leave room for its reservation
under `runtime.agents-in-flight`, the in-flight ledger's one admission rule; it is never refused for
want of a slot, never starts over the limit, and past the hold is carried to the executor, its return
carried back (the owner's NT-28, the answers' review).

## 2. Scope (IN)

- **S1** — The one admission call (I24), `admit(call, reservation, wait_s=None, ticket=None)` in
  `tools/runtime/admission.py`. `call` names its `kind` (`agent` or `workflow`), its `owner`
  (`session:<id>`, or `act:pending` as the supervisor reserves, S6), its `run`, its `ttl`, its `origin`
  (`hook`, `driver` or `executor`) and, from a hook, its hook payload. It takes a ticket (S2), or
  resumes the `ticket` it is handed (§8 F4), then polls every `ADMIT_POLL_SECONDS` (1): only the head
  ticket asks for room. For a `session:` owner each attempt first runs the in-flight ledger's own
  per-poll step, as `tools/runtime/inflight.py#run_spawn_hold` runs it today:
  `tools/runtime/inflight.py#remove_saved_runs`, then under `split`
  `tools/runtime/inflight.py#check_split_held` over the call's payload, which keeps it waiting while it
  names a reason. It then asks `tools/runtime/slots.py#add_reservation` (TOOL-dWellOiledMachine-9 S3)
  for its clamped size (S3). The mode is the one every pack reads,
  `tools/runtime/inflight.py#read_inflight_mode` over the tracked `inflight.mode` that
  `tools/runtime/inflight.py#derive_inflight_mode` derives (TOOL-dWellOiledMachine-43 S1, S9).
  Admitted, it gives up its ticket and returns `("admitted", res)`;
  `tools/runtime/slots.py#SlotsShort` keeps it waiting; with `wait_s` set it returns
  `("held", ticket)` at that bound, its ticket kept. It never returns a refusal for want of a slot, and
  nobody overtakes, so a cap-one call behind a cap-four call starts after it. The limit is re-read at
  each attempt by `tools/runtime/slots.py#read_slot_limit`, which runs the policy kit's
  `policy.py get runtime.agents-in-flight` as a bounded subprocess found through the inline
  `tools/runtime/launch.py#resolve_kit_dir`, and on a refusal takes `LIMIT_DEFAULT` and prints why;
  `add_reservation` makes the same read for its own count. Observed by AC1, AC2, AC3.
- **S2** — The tickets, the FIFO the turnstile already keeps (`tools/run-gates/run-gates.sh@0689e7fa:1474-1515`,
  "only the ticket that sorts first may claim"), extracted beside I22's slots at their second instance:
  `add_ticket(ledger, owner, run, size, pid)`, `read_queue(ledger)` and `remove_ticket(ledger,
  ticket)` in `tools/runtime/slots.py` (TOOL-dWellOiledMachine-9), each ticket a file
  `queue/<epoch ns>-<nonce>` under the ledger holding `owner`, `run`, `size`, `pid` and `kind`, and
  `remove_stale_tickets(ledger)` clearing every ticket whose `pid` has exited, by
  `tools/runtime/act.py#check_alive` as `tools/runtime/slots.py#remove_graveyard_entries` judges a
  reaper, and as `tools/run-gates/run-gates.sh#ts_sweep_queue` sweeps a dead waiter. A ticket's name
  is unique to it and never reused, so the clear unlinks it. A slot's reap by rename,
  `tools/runtime/slots.py#remove_guarded` (TOOL-dWellOiledMachine-70), through which
  `tools/runtime/slots.py#remove_stale_slots` and `tools/runtime/slots.py#remove_reservation` clear,
  guards an index a successor may claim again and restores into `slot.<k>`
  (`tools/runtime/slots.py#add_slot_back`), so it takes no ticket. Observed by AC2, AC3.
- **S3** — The clamp, `derive_reservation(call, cap, limit, mode)`: an `Agent` call reserves 1; a
  `Workflow` call its declared cap, the largest stage `cap`, the most of a stage's agents in flight at
  once (TOOL-dBoundRoles-22 section 4 "The row"), read as TOOL-dWellOiledMachine-43 S2 reads it, by
  `tools/runtime/inflight.py#read_stage_cap` over `handoff.py stage-rows <script stem>`
  (`tools/roles/handoff.py#print_stage_rows`, built by TOOL-dWellOiledMachine-975 at
  TOOL-dWellOiledMachine-43 §8 F3's owner pick), 1 where the verb refuses or names none. When the cap
  is larger, the call reserves the largest share it can ever hold: the limit under `ledger`, the
  Workflow share `L - ceil(L / 2)` under `split`, so no call waits on room it can never have. That
  share is 0 only at a limit of 1, and there the spawn guard's rule 7 refuses every `Agent` and
  `Workflow` call before admission runs, so this unit adds no floor for it (§4 Evidence). The harness's
  per-run setting, which `tools/policy/policy.py#derive_settings_values` renders at the key under
  `ledger` and at the Workflow share under `split` (TOOL-dWellOiledMachine-43 S9), throttles the
  clamped run's agents to it, and the harness's own settings stay the backstop above the queue.
  Observed by AC3, AC5.
- **S4** — The attended entry. The in-flight ledger's hold, `tools/runtime/inflight.py#run_spawn_hold`
  (TOOL-dWellOiledMachine-43 S3), waits through `admit` with `wait_s` the answer of
  `tools/runtime/inflight.py#read_hold_seconds`, the claude-code adapter's `hook-hold-seconds` row
  (TOOL-dWellOiledMachine-1 S5) less `HOLD_MARGIN` (10 s), so held calls start in their order; its own
  poll loop and `POLL_SECONDS` leave with it. Admitted, it writes the slot fields it writes today,
  through `tools/runtime/inflight.py#write_reservation_fields`. Past the hold it denies as built, exit 2
  with I24's notice, the hold it outlived and the rule line `rule — held-past-hold` last, which
  `tools/runtime/dispatch.js#resolveRefusal` reads. Before denying, the pack hands the call to the
  executor: it writes the call's hook payload, its tool input with it, beside its ticket as
  `<git-common-dir>/gov/admission/handed/<ticket>.json`, starts this session's executor where it hosts
  none, and adds, above the rule line, `handed to this session's executor as ticket <ticket>; its
  return: python admission.py wait <ticket>`. Observed by AC4.
- **S5** — The executor. `python supervise.py serve --session <id>` (I21's file,
  TOOL-dWellOiledMachine-6), its pid at `<git-common-dir>/gov/supervisors/session-<id>.pid`, the path
  `tools/runtime/supervise.py#resolve_pid_path` gives for that name. For each handed ticket of its
  session, in order, it calls `admit` with no bound and that `ticket`, then launches the call as one act
  session as `Supervisor.run_launch_reserved` does: `tools/runtime/act.py#build_act_launch` mints the act
  and calls `tools/runtime/launch.py#launch_act` (I2), which builds `(argv, env, backend)` and starts
  nothing, and the executor starts that argv. An `Agent` call is a work order whose `role` is its
  `subagent_type` and whose text is its `prompt`; a `Workflow` call is one of its script and clamped
  cap. A `subagent_type` naming no role is refused by `tools/runtime/launch.py#read_role_act`, and
  that `LaunchRefused` line is the ticket's failure. At the act's exit the executor writes the
  session result's `structured_output`, read by `tools/runtime/supervise.py#read_last_result` as
  `Supervisor.write_headless_return` reads it, or the failure, into the ticket's `return`, and calls
  `tools/runtime/slots.py#remove_reservation`. It prints I24's notice while a ticket waits and exits
  after `EXECUTOR_IDLE_SECONDS` (300) with none. `python admission.py wait <ticket>` blocks until
  `return` is written and prints it, exit 0, or prints `admission — <ticket> · failed · <reason>`,
  exit 1. So no held call is silently denied, none starts over the limit, and its return reaches the
  session. Observed by AC4.
- **S6** — The driver's calls. `tools/runtime/supervise.py#Supervisor.run_launch`
  (TOOL-dWellOiledMachine-9 S5) reaps by `remove_stale_slots`, then reserves by `add_reservation` under
  owner and run `act:pending`, since the act id is minted only after, in `Supervisor.run_launch_reserved`,
  whose `set_reservation_act` rewrites both. On `SlotsShort` it prints its `slots — <slug> · short`
  line and launches nothing that beat. That reservation goes through `admit(call, size, wait_s=0)`,
  owner and run `act:pending`. The supervisor keeps each held ticket by the position item's instance
  key `nxt["key"]` and hands it back to `admit` at the next beat (§8 F4), so an act that found no room
  keeps its place and is launched, in order, at the first beat with room. Observed by AC6.
- **S7** — The notice, I24's spelling, `admission — waiting · <n> in flight · <m> reserved · limit <k>`,
  rendered by the in-flight ledger's `tools/runtime/inflight.py#render_admission_notice`, which already
  spells it for the hold's deny. The executor and the supervisor print it while a call waits, and so does
  `python admission.py status`, which adds one `ticket <t> · <owner> · <kind> · size <r>` line per
  waiting ticket, exit 0. Observed by AC7.
- **S8** — The entry's timeout. `tools/settings-merge.py#render_dispatch_entries` writes `"timeout"`
  on each dispatcher entry whose packs' largest `budget-ms` exceeds 60000, as that budget in seconds
  rounded up, so the `PreToolUse` entry holding a call is not cut short by the harness's default
  (UNVERIFIED: the harness's default hook timeout, 60 s, PINNED 2026-12-14). It writes none today. `inflight-admit`'s
  600000 (`tools/runtime/inflight-admit.fragment.json`) renders 600. Observed by AC8.
- **S9** — The pages: `help/agent-limit.md` gains the queue, its order, the clamp, the executor and the
  `wait` remedy; `help/runtime.md` gains `admission.py` and its verbs. Observed by AC9.

## 3. Non-goals (OUT)

- The ledger's arming, its claims and releases at SubagentStart and SubagentStop, the split, the sweep
  keyed to the session's liveness and the per-run setting's render: TOOL-dWellOiledMachine-43. This
  unit orders the asking and clamps the size; the room rule stays that unit's.
- A limit of 1 under `split`: rule 7 refuses every call there (S3, §4 Evidence), TOOL-dWellOiledMachine-43's
  stated residual.
- The slots themselves and the supervisor's reservation size: TOOL-dWellOiledMachine-9.
- The node's plan and hardware ledgers and `runtime.admission-scope`: TOOL-dWellOiledMachine-53,
  which grows `admit`.
- Hold ceilings and the deadlines of waits: TOOL-dWellOiledMachine-47.
- Showing the notice inside the harness while a hook still runs: whether a running hook's standard
  error is shown is the harness's, UNVERIFIED at this base; the notice reaches the deny, `status` and
  the executor's output.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-1` — `hook-hold-seconds`, the longest the hook may hold a call before handing it on
- **consumes-from** `TOOL-dWellOiledMachine-9` — `slots.py`, whose slots `admit` reserves and beside which the tickets live
- **consumes-from** `TOOL-dWellOiledMachine-43` — `run_spawn_hold`, whose hold is taken into `admit`, the room rule `admit` asks in each mode (`read_inflight_mode`, `remove_saved_runs`, `check_split_held`), and `read_stage_cap` and `render_admission_notice`, which S3 and S7 reuse
- **consumes-from** `TOOL-dWellOiledMachine-10` — `dispatch.js`, whose entries' timeout S8 renders from the packs' `budget-ms`
- **consumes-from** `TOOL-dWellOiledMachine-6` — `supervise.py`, which gains the session executor and whose launches go through `admit`
- **hands-off** `TOOL-dWellOiledMachine-53` — `admit`, which that unit grows with the node ledgers' charge and the scope's checks
- **hands-off** `TOOL-dWellOiledMachine-47` — `admit`, whose held calls that unit gives a deadline and an outcome
- **consumes-from** external — TOOL-dBoundRoles-22's `[[workflow.stages]]` `cap`, the declared cap a Workflow call reserves, read through `handoff.py stage-rows`
- **hands-off** `TOOL-dWellOiledMachine-79` — `slots.py`'s tickets and the entry timeout (findings 39, 65), which the spec audit's minors batch repairs

## 4. Design

### Evidence

Read at HEAD `84ae83d43`.

- `tools/runtime/slots.py#add_reservation` reads the limit itself through
  `tools/runtime/slots.py#read_slot_limit` and raises `SlotsShort` where the slots present plus `size`
  pass it; it takes no mode, so under `split` the in-flight ledger asks
  `tools/runtime/inflight.py#check_split_held` first, inside `run_spawn_hold`'s loop.
- `tools/runtime/inflight.py#run_spawn_hold` re-asks every `POLL_SECONDS` (2) for at most
  `read_hold_seconds`, then denies, exit 2, its stderr `render_admission_notice`'s line, the hold it
  outlived and `rule — held-past-hold` last.
- Under `split` at a limit of 1, `tools/roles/spawn-guard.js#deriveSettingsBounds` bounds
  `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` at 0, and `tools/roles/spawn-guard.js#checkSettingsInForce`
  admits only a whole value from 1 up to its bound, so it refuses every `Agent` and `Workflow` call.
  `tools/policy/policy.py#derive_settings_values` names that case as what it does not check. The
  dispatcher ends at the first refusal (`tools/runtime/dispatch.js#runPacks`), and where both packs are
  wired the spawn guard's row sorts before `inflight-admit`'s by fragment path
  (`tools/settings-merge.py#set_pack_rows`). So the rule that decides the case is rule 7, bounded by
  TOOL-dWellOiledMachine-43 S9's split (TOOL-dBoundRoles-25 S2), and admission never sees the call.
- `tools/runtime/supervise.py#Supervisor.run_launch` reserves under `act:pending` with `ttl` three
  beats before `Supervisor.run_launch_reserved` mints the act through `tools/runtime/act.py#build_act_launch`.
- `tools/runtime/launch.py#launch_act` builds `(argv, env, backend)` and starts nothing.
- `tools/settings-merge.py#render_dispatch_entries` renders one entry per event with no `timeout`.
- The pack table `.claude/hook-packs.json` holds no `inflight-*` row. TOOL-dWellOiledMachine-43's
  acceptance ledger records that its pass did not declare that path. Whether this unit wires the four
  packs is §8 F3.

### The queue

```
admit(call, reservation, wait_s, ticket=None)
  t = ticket or add_ticket(ledger, call.owner, call.run, reservation, pid)
  loop every ADMIT_POLL_SECONDS:
    remove_stale_tickets(ledger)
    mode = read_inflight_mode()                           (inflight.py)
    limit = read_slot_limit(repo, here)                   (slots.py; refused: LIMIT_DEFAULT, said)
    r = derive_reservation(call, reservation, limit, mode)
    t is head of read_queue(ledger):
      session owner: remove_saved_runs; under split, check_split_held names a reason -> wait
      try add_reservation(ledger, owner, run, r, pid, call.ttl, repo, here) -> remove_ticket; admitted
      except SlotsShort -> wait
    wait_s and waited >= wait_s -> held (ticket kept)
```

| Mode (`read_inflight_mode`) | An `Agent` call's room | A `Workflow` call's room | A `Workflow` call's clamp |
|---|---|---|---|
| `ledger` | slots held + 1 ≤ `L` | slots held + r ≤ `L` | the limit |
| `split` | the session's direct slots + 1 ≤ `ceil(L / 2)`, and slots held + 1 ≤ `L` | no other run of the session without its saved result, and slots held + r ≤ `L` | `L − ceil(L / 2)` |

### The attended path past the hold

```
PreToolUse Agent|Workflow -> dispatch.js -> inflight-admit (TOOL-dWellOiledMachine-43)
  run_spawn_hold -> admit(call, r, wait_s = read_hold_seconds())
    admitted -> write_reservation_fields ; allow
    held     -> handed/<ticket>.json ; supervise.py serve --session <id> unless live
             -> deny, exit 2: I24 notice, the hold line,
                "handed … ticket <t>; its return: python admission.py wait <t>", rule — held-past-hold
supervise.py serve: admit(no bound, ticket) -> build_act_launch -> start -> return into the ticket
                    -> remove_reservation
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `admit` | function, `tools/runtime/admission.py` | I24's spelling; `admit` is no declared verb, one `VERB_OFFENDER_PIN` arrival in `.lexicon.conf`, as TOOL-dWellOiledMachine-1 kept `launch_act` |
| `derive_reservation` | function, `admission.py` | `derive`, OK |
| `add_ticket`, `read_queue`, `remove_ticket`, `remove_stale_tickets` | functions, `tools/runtime/slots.py` | `add`, `read`, `remove`, OK |
| `wait`, `status`, `fixture` | `admission.py` verbs | none |
| `serve --session` | `supervise.py` verb | none |
| `ADMIT_POLL_SECONDS`, `EXECUTOR_IDLE_SECONDS` | constants | none |

### Files touched (estimate)

- `tools/runtime/admission.py` — S1, S3, S7 (new)
- `tools/runtime/slots.py` — S2
- `tools/runtime/inflight.py` — S4
- `tools/runtime/supervise.py` — S5, S6
- `tools/settings-merge.py` — S8
- `tools/runtime/selftest.py` — the arm in §7
- `.lexicon.conf` — the pin
- `help/agent-limit.md`, `help/runtime.md` — S9

### Alternatives rejected

- **A second admission pack beside `inflight-admit`.** Two `PreToolUse` packs would each count and hold
  the same call; the queue orders the one pack's asking instead.
- **Refusing past the hold with a retry hint.** The clause forbids a silent denial and a refusal for want
  of a slot; a retry hint leaves the model to poll, the refusal by another name.
- **The executor as a new process kind.** I21 is the executor; a session-keyed `serve` verb reuses its
  launch and its pid file, where a second launcher would duplicate both.
- **A second notice renderer in `admission.py`.** `render_admission_notice` already spells I24's line
  for the hold's deny; a second would be one string in two places.

## 5. Production-readiness checklist

- security — no new write surface beyond node-local tickets under the git common dir; a handed call
  runs as an act session through the one launcher, under its preflight (TOOL-dWellOiledMachine-37).
- perf / scale — one poll a second per waiting call; the hold is bounded by the measured hook hold.
- error / empty / loading states — an `unmeasured` hold hands off at once, since `read_hold_seconds`
  answers 0; a dead waiter's ticket is swept so it blocks nobody; a failed act writes its failure into
  the ticket.
- observability — the notice from the deny, `status`, the executor and the supervisor.
- risks — a clamped Workflow run relies on the per-run setting to throttle its agents; a session
  started before a render keeps its settings (UNVERIFIED, `tools/roles/spawn-guard.js#checkSettingsInForce`);
  a dead waiter's pid reused by a live process keeps its ticket at the head until that process exits,
  as the turnstile's queue does.
- testing — the criteria of §6 and the arms in §7.
- migration — none: an empty queue admits as the ledger does today.
- user docs — `help/agent-limit.md` and `help/runtime.md` (S9).

## 6. Acceptance criteria

Each fixture case runs `python admission.py fixture --case <name>` from the runtime kit directory
over a scratch git common dir, with `inflight.mode` and `runtime.agents-in-flight` planted as the case
names and SubagentStart and SubagentStop simulated through the ledger's own claim and release.

- **AC1** — When `--case seventh` runs with the limit at 6 and six agents in flight across three
  direct spawns and a three-agent Workflow run, a seventh direct `Agent` call and a seventh
  `Workflow` call each print `held`, never `refused`, and each prints `started` only after a planted
  SubagentStop frees a slot.
  Red when: `--case seventh --plant no-queue` passes both calls straight to the simulated harness,
  which prints `refused · direct spawn over 6`.
- **AC2** — When `--case two-cap-four` submits two cap-four `Workflow` calls under a limit of 6
  before the first run's first SubagentStart, the first prints `started · size 4` and the second
  `held`, and the second prints `started` only after the first run's four slots free.
  Red when: the second starts while the first holds its four, eight against six.
- **AC3** — When `--case clamp` enqueues a cap-four call under a limit of 3 with three agents in
  flight, then a cap-one call behind it, the first prints `size 3 · clamped from 4` and starts when
  the three free, and the cap-one call starts after it.
  Red when: the cap-four call waits past the fixture's bound for room of four, or the cap-one call
  starts first.
- **AC4** — When `--case outlives-hold` plants `hook-hold-seconds` at 12 and a first agent that
  outlives the hold, the held call's deny names its ticket, I24's notice and `admission.py wait`, the
  executor stub starts it only once a slot frees, and `wait` prints its return.
  Red when: the held call starts over the limit, or is denied with no reason line.
- **AC5** — When `--case split` plants `inflight.mode` as `split` under a limit of 6, a cap-five
  `Workflow` call prints `size 3 · clamped from 5`, and a fourth direct spawn prints `held` while the
  Workflow share stands free.
  Red when: the Workflow call reserves five, or the fourth direct spawn starts.
- **AC6** — When `--case driver` gives the supervisor a second fan-two act under a limit of 3 with a
  fan-two act in flight, the first beat prints I24's notice and keeps the act's ticket, and the beat
  after the first act's exit launches it ahead of a later act queued behind it.
  Red when: the waiting act loses its place to the later one.
- **AC7** — When `python admission.py status` runs during `--case seventh --pause-held`, it prints
  `admission — waiting · 6 in flight · 0 reserved · limit 6` and one `ticket` line per held call.
  Red when: a waiting ticket prints no notice.
- **AC8** — When `python tools/settings-merge.py` renders a pack table holding a `PreToolUse` pack
  of `budget-ms` 600000, the dispatcher entry carries `"timeout": 600`, and an event whose packs stay
  under 60000 carries none.
  Red when: the holding entry carries no timeout, or one below the pack's budget.
- **AC9** — When `grep -n "admission.py wait" help/agent-limit.md` runs, it names the remedy, and
  `grep -n "admission.py" runtime.md` over the runtime help page names its three verbs.
  Red when: either page omits them.

## 7. Gates

`govkit selftest` · `govkit acceptance matrix` · `straggler-guard arms` · `lexicon naming predicates` · `memory hygiene` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/selftest.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 · each fixture case, staged by its planted break: the queue passed through, a second call started early, an unclamped size, a held call started with no room, the split read as `ledger`, a ticket dropped across beats · none
New arm: tools/settings-merge.py · covers AC8 · its `--selftest` pack table with `budget-ms` 600000, staged by the timeout write removed · none

## 8. Open questions

- **F1 — How does a held call's return reach the session past the hold?** Options: (a) the deny names
  the ticket and the remedy `admission.py wait <ticket>`, which prints the return the executor wrote;
  (b) a Stop pack refusing the session's stop while a handed ticket is open; (c) the return injected at
  the session's next prompt. (b) adds a second refusal surface to every session and (c) delivers it a
  turn late. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the fewest new surfaces with the
  return delivered on the session's own call. widens: none · relaxes: none
- **F2 — Where do the tickets live?** Options: (a) beside I22's slots in `slots.py`, the turnstile's
  queue extracted at its second instance; (b) a queue of `admission.py`'s own. (b) is a second
  counting store beside the ledger the room is judged on, so a ticket and a slot could disagree.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the reuse rule's factory at the second
  instance. widens: none · relaxes: none
- **F3 — Does this unit wire TOOL-dWellOiledMachine-43's four packs into this repository's
  dispatcher?** As built, the pack table holds no `inflight-*` row (§4 Evidence), and rev-5's scope
  wires none: S4 and S8 are observed over fixtures (AC4, AC8), never the live table. A pack is wired
  by `python tools/settings-merge.py --fragment <fragment>` (`tools/settings-merge.py#main`,
  `tools/settings-merge.py#run`), which writes the table and regenerates the settings file's
  dispatcher entries through `tools/settings-merge.py#render_dispatch_entries`. Options: (a) this unit
  wires the four once S4 and S8 are in, the pack table joining §4 Files touched and the settings file
  named as the render that regenerates, never declared, so S4 is also observed live; (b) a follow-up
  unit wires them once this unit is CLOSED, so the hold lands dark, as charter `[small]` asks of risky
  behaviour, and one small unit switches it on; (c) they stay unwired here, and only an adopter wires
  them. (c) leaves this repository not dogfooding a kit it ships. (a) arms a hold on every `Agent` and
  `Workflow` call of this repository's sessions inside a revision whose brief keeps the design
  unchanged, and it edits the hook settings, which M3's veto 2 may read as a governance carrier.
  Recommendation (b). RESOLVED (agent, 2026-12-14, delegated): (b), by M3's rungs. (a) is vetoed: wiring
  the four inside the unattended run that builds them arms a hold on that run's own `Agent` and `Workflow`
  calls, and it edits the hook settings, a governance carrier (veto 2). (c) fails charter P8, every adopter
  an adopter, gov included. The follow-up is ask TOOL-dWellOiledMachine-983 in this build's `BACKLOG.md`,
  switched on once this build lands. widens: none · relaxes: none
- **F4 — How does a held call keep its ticket into its next `admit`?** Rev-5's `admit` always took a
  new ticket, so a call held at `wait_s` and asked again would queue behind itself, its kept ticket
  left at the head and blocking every later call. S5's executor resumes a handed ticket, and S6's
  supervisor asks again each beat, under owner `act:pending` since the act id does not exist yet
  (§4 Evidence). Options: (a) `admit` takes an optional `ticket` and resumes it, the executor passing
  the ticket S4 handed it by name and the supervisor keeping `{instance key: ticket}` in memory across
  beats; (b) the ticket file carries the caller's key, and `add_ticket` returns the caller's live
  ticket of that owner and key; (c) a fresh ticket at each call, the kept one dropped. (c) fails AC6,
  since the act loses its place (veto 1). (a) and (b) each meet every criterion; (a) leaves fewer open
  questions, since S4 already names the ticket and a supervisor restart sweeps its dead pid's tickets
  under either. Recommendation (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), by M3's rungs: (c) falls to veto 1, neither survivor
  trips veto 2 or veto 3, and (a) wins the tie-break on fewer open questions.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-28 · §1 · S1 · S3 · S5 · §3 · §4 · AC2 · AC3 · AC5 · re-grounded on the cross-check
  record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 112 and 113: a Workflow
  call reserves its largest stage `cap`, read through TOOL-dWellOiledMachine-43 §8 F3's open verb, and
  the limit is read by a `policy.py get` subprocess.
- rev-4 · 2026-12-03 · §2 S3 · the stage `cap` re-cited from `TOOL-dBoundRoles-22:108-109` to
  TOOL-dBoundRoles-22 section 4 "The row", by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 53.
- rev-5 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-6 · 2026-12-14 · §2 S1 to S8 · §3 Non-goals, Edges · §4 Evidence, The queue, Inventory, Files
  touched, Alternatives rejected · §5 · §7 · §8 F3, F4 · §10 · re-read against
  TOOL-dWellOiledMachine-9 (CLOSED at `488c3e20e`), TOOL-dWellOiledMachine-43 (CLOSED at `03c15b1df`),
  TOOL-dWellOiledMachine-70 (CLOSED at `84ae83d43`) and TOOL-dWellOiledMachine-975 (CLOSED at
  `65638be24`). The criteria and order are unchanged. Every name S1 to S8 reads now points to its
  symbol as built. S1's limit is `read_slot_limit`'s read, not a subprocess of its own, and its mode is
  `read_inflight_mode`'s. Under `split` it runs 43's per-poll step, `remove_saved_runs` then
  `check_split_held`, and §4's table reads that room rule. S2's ticket clear is an unlink, since
  `remove_guarded` restores only into `slot.<k>`. S3 reads the cap through `read_stage_cap` over
  `handoff.py stage-rows` and drops "a share of 0 reading as 1": that share arises only at a limit of 1,
  where rule 7 refuses every call first, which is 43's residual and gets a §3 non-goal. S4 hands the
  hook payload and keeps the rule line last. S5 launches through `build_act_launch` over `launch_act`,
  which starts nothing. S6 reserves under `act:pending`. S7 reuses `render_admission_notice` in place of
  a minted `render_wait_notice`. S8 names `render_dispatch_entries`. §4 Files touched maps
  `admission.py` to S1 and `slots.py` to S2. Stale citations are re-pointed or pinned:
  `tools/hooks/agent-cap.js:1775` to `checkSettingsInForce`, `tools/policy/policy.py:912` to
  `SETTINGS_VARS` and `derive_settings_values`, `run-gates.sh`'s FIFO pinned to `0689e7fa`, `:1804`
  to `ts_sweep_queue`, and `PLAY-dOrderedCharter-7:202-205, :379-380` to `launch.py#resolve_kit_dir`
  and, for the sibling-import rule, a pin at `0689e7fa`. New F3, resolved (b) by the driver's M3 sweep,
  leaves 43's four packs unwired here and files ask TOOL-dWellOiledMachine-983 to wire them. New F4 resolves how a held call keeps
  its ticket. §7 adds `runtime points registry`, which §4's `tools/runtime/admission.py` trips;
  `check-spec-tokens.py --spec` reports no other leg. By the brief
  2026-12-14-prompt-TOOL-dWellOiledMachine-45-rev6-brief.

## 10. Reuse audit

The seams extended: I22's ledger `tools/runtime/slots.py` (TOOL-dWellOiledMachine-9), which gains the
turnstile's FIFO tickets (`tools/run-gates/run-gates.sh@0689e7fa:1474-1515`,
`tools/run-gates/run-gates.sh#ts_sweep_queue`), the second instance of that queue; its
`tools/runtime/slots.py#add_reservation` and `tools/runtime/slots.py#read_slot_limit`, which `admit`
calls as the supervisor and the hold do; the in-flight ledger's hold
(`tools/runtime/inflight.py#run_spawn_hold`, TOOL-dWellOiledMachine-43 S3), which now waits through
`admit`, and its `read_stage_cap`, `check_split_held`, `remove_saved_runs` and
`render_admission_notice`, which `admit` calls rather than copies; the supervisor `supervise.py` (I21)
as the executor; `tools/runtime/act.py#build_act_launch` over `tools/runtime/launch.py#launch_act`
(I2) for the handed act; and settings-merge's `tools/settings-merge.py#render_dispatch_entries` for the
entry's timeout. `python
tools/codebase-map/reuse_lookup.py "hold an agent spawn in a FIFO queue until a slot frees instead of
refusing it"` ranked `queue` in `tools/run-gates/run-gates.turnstile.test.sh` first, the turnstile's
test helper, which confirms the turnstile as the shape; the rest were lexical neighbours. Scout A's
note holds against source, re-read at rev-6: `tools/hooks/agent-cap.js` is gone, and the limit renders
into the two variables `tools/policy/policy.py#SETTINGS_VARS` names, split by
`tools/policy/policy.py#derive_settings_values` under `split`, so gap-rt-05's "45-minute window" is
not today's code. The brief's I22 names tickets that TOOL-dWellOiledMachine-9 did not ship; S2 adds
them there. A kit imports no sibling kit
(`memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-7.md@0689e7fa:202-205`), so
the policy read stays a bounded subprocess found by the inline `tools/runtime/launch.py#resolve_kit_dir`.

Recall terms used: `python tools/memory-recall/query.py "how does an agent spawn over the limit wait
instead of being refused" --terms "admission queue agents in flight reservation fan hold case
PreToolUse executor Workflow share split fallback"`
