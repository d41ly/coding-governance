# TOOL-dWellOiledMachine-7 — act binding and the epoch check at the Workflow, Agent and shell call, decided in the dispatcher's PermissionRequest entry, with in-script spawns declared and reconciled

**Status:** CLOSED · rev-8 · 2026-12-13 · node a · Tier-2 · base 0689e7fa · streams tooling · order 33 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0285@d2c4cd28 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-56 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-7-deviation-71.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-7-deviation-71.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-7-deviation-72.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-7-deviation-72.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-7-deviation-73.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-7-deviation-73.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-7-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-7-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1530.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1530.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1531.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1531.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1532.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1532.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1533.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-7-deviation-1533.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-3-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-3-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-4-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-4-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-7-rev8-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-7-rev8-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Work is bound to no checklist item: one session improvised 17 inline workflows and another more than
25 ad-hoc scripts (gap-rt-01, gap-orient-08), and today's PreToolUse guard checks a call's role and
task digest but neither the act nor an epoch (`tools/hooks/agent-cap.js:1735`). This unit binds every
gated call of an act session to the one call its act names and to the epoch the node holds, decided in
the dispatcher's `PermissionRequest` entry, the one entry that fails closed on the pinned binary,
repeated at `PreToolUse` to refuse early; and it reconciles the agents an admitted script spawned,
which no hook sees, against what the harness declares (layer-runtime `[act]`, :495-540).

## 2. Scope (IN)

- **S1** — The named call. `write_named_call(act, build, work_order)` in the new
  `tools/runtime/act_binding.py` writes `<git-common-dir>/gov/acts/<act>.named.json` once, before the
  act session starts: `act`, `build`, `tool` (`Workflow` when the launch mapping carries `script`,
  else `none`, the headless form), `target` (the script's path from the repository top), `workflow`
  (the sorted names of the `tools/roles/workflows.toml` entries whose `harness` is `target`'s script,
  as the one JSON line of `handoff.py stage-rows <stem>` (TOOL-dWellOiledMachine-975) covers them,
  `<stem>` the script's file name without extension, as `tools/roles/handoff.py#print_harness_args`
  keys it, run as a bounded subprocess through `tools/runtime/supervise.py#run_kit_tool`; a harness
  two entries name lists both, as `tier2-review.js` serves `spec-review` and `closing-review`
  (`tools/roles/workflows.toml@402150f9:174-177`, `:232-235`); empty when `tool` is `none`; the verb's refusal
  makes `write_named_call` exit 3 naming it, and no act is launched),
  `args-sha` (the first 12 hex of the SHA-256 of the args' JSON, sorted keys and compact separators,
  `returns` left out), `task-sha` and `allow`, a list of permission-rule entries, empty where the
  mapping carries none. `script` and `allow` are fields of TOOL-dWellOiledMachine-1 S2's launch
  mapping, not blocks of dBoundRoles' work order, which renders `item`, `inputs`, `allowance` (path
  prefixes), `return` and `witness` alone (TOOL-dBoundRoles-3 S2, S3); their source is the
  work order, through the ask §8 F5 picks of dBoundRoles (TOOL-dBoundRoles-3), and until that ask
  lands no act carries either. It returns the harness args with
  `act` added, which `supervise.py` passes unchanged at each S4 launch of TOOL-dWellOiledMachine-6, so
  the args the act names and the args it hashes are one object. Observed by AC1.
- **S2** — The epoch the node holds. `supervise.py#write_pid_file` adds a second line `epoch <n>`,
  `<n>` the supervisor's `--epoch`, to its pid file `<git-common-dir>/gov/supervisors/<slug>.pid`,
  and keeps the first line `<pid> <start utc> <image>` as it is: `resume-tick.sh#check_supervisor_live`
  reads that line alone (`IFS=' ' read -r spid sutc simg`, `tools/unattended/resume-tick.sh@a1f3f0d8:814`) and
  hands it to `lib-unattended.sh#check_pid_alive`, so an epoch on it would land in `simg` and read
  every live supervisor `no`. The supervisor's epoch is fixed for its life: a moved fence ends it,
  its pid file with it (`supervise.py#run_fence`; TOOL-dWellOiledMachine-6 S1, S7). The tick's own first
  write carries no epoch line (`tools/unattended/resume-tick.sh@a1f3f0d8:870`). `read_held_epoch(slug)` returns the second
  line's value, or `none` when no pid file or no `epoch` line names one, so a call before the
  supervisor's own write is denied. Observed by AC2.
- **S3** — The facts, read once per call. `python act_binding.py facts <session id> <act>` prints one
  JSON object: the session binding's `act` through `session_binding.py read`
  (TOOL-dWellOiledMachine-12 S2), the act's binding through `read_binding`
  (TOOL-dWellOiledMachine-39 S6) with its source, `read_held_epoch` for the named call's `build`, the
  named call, and whether `<act>.admitted` exists. Observed by AC2, AC3.
- **S4** — The decision, `resolveActCall(payload, facts)` in the new `tools/runtime/act-binding.js`,
  for a session whose launch environment carries `GOV_SESSION_KIND=act` and `GOV_ACT`; in any other
  session it makes no decision. In order, the first rule that applies answers:
  1. a session binding that is absent or names another act: `deny`, since a crashed SessionStart must
     refuse the first gated call;
  2. a binding that reads `not-local` or `malformed`, or whose `epoch` differs from the held epoch:
     `deny` for every gated tool, subagents' calls included;
  3. a call whose payload carries `agent_id`, made by an agent inside the admitted call: `allow`, the
     guard packs having judged it at `PreToolUse`;
  4. a main-loop `Workflow` call: `allow` once, when `tool` is `Workflow`, `scriptPath` resolves to
     `target`, `args.act` is the act and the args hash to `args-sha`, the first `allow` creating
     `<act>.admitted` exclusively; otherwise `deny` naming each field that differs;
  5. a main-loop `Agent` call: `deny`, since no act names one;
  6. a main-loop `Bash` or `PowerShell` call: `allow` only when an `allow` entry matches it, matched
     by the dispatcher's own permission-rule matcher `tools/runtime/dispatch.js#checkAllowance`, which
     it already exports (`tools/runtime/dispatch.js@69a58469:270`; TOOL-dWellOiledMachine-10 S8), else `deny`;
  7. a main-loop `Write`, `Edit`, `MultiEdit` or `NotebookEdit` call: `allow` when `tool` is `none`,
     where the act session is the role agent, else `deny`.
  Each deny's first line is `BLOCKED by act-binding: <rule> · <act> · <what differs>`, and its last
  line is `rule — <rule>`, the rule of S5's `refusal` table for the case that answered. A deny is
  exit 2 with that text on stderr, at both events: `dispatch.js#resolveRefusal` reads the rule line
  from stderr or from a JSON `reason`, and never from a `PermissionRequest` deny's
  `decision.message`, so a JSON deny there would read as naming no rule
  (`tools/runtime/dispatch.js#readVerdict`). Observed by AC2 to AC5, AC10.
- **S5** — The packs. `tools/runtime/act-binding.fragment.json`, name `act-binding`, registers
  `act-binding.js PermissionRequest` (I9: class `refuse`, failure `closed`, `budget-ms` 5000, key `none`) with the
  gated tools of `tools/runtime/baseline.settings.json` as matcher, so its `allow` or `deny` is the
  dispatcher's answer (TOOL-dWellOiledMachine-10 S8); `act-binding-early.fragment.json`, name
  `act-binding-early`, registers `act-binding.js PreToolUse` with the same matcher, class `refuse`,
  failure `open`, which answers only S4's denies, never allows, and never creates `<act>.admitted`,
  so a crashed `PreToolUse` opens no path. Both carry the same `refusal` list
  (TOOL-dWellOiledMachine-31 S1), one row per S4 rule that answers `deny`, since
  `tools/settings-merge.py#check_refusal_fields`, called by `load_fragment`, refuses a `refuse`
  fragment without a non-empty list:

  | rule | S4 case | actor | remedy |
  |---|---|---|---|
  | `no-binding` | 1, binding absent or naming another act | `driver` | the supervisor relaunches the act, whose SessionStart writes its binding |
  | `stale-epoch` | 2, binding `not-local`, `malformed` or on another epoch | `driver` | the supervisor fences or relaunches under the held epoch |
  | `unnamed-call` | 4, a Workflow call that is not the named one, or repeated | `self` | call only the Workflow the work order names, once |
  | `agent-call` | 5, a main-loop `Agent` call | `self` | spawn agents only inside the named Workflow |
  | `shell-allow` | 6, a shell call no `allow` entry matches | `self` | use only the shell commands the work order allows |
  | `write-tool` | 7, a main-loop write tool in a Workflow act | `self` | write only from inside the named Workflow's role agents |

  With the rows declared, `dispatch.js#resolveRefusal` reads each pack's deny under its own rule and
  swaps its closing `rule —` line for `refusal — <pack> · rule <rule> · actor <actor> · remedy
  <remedy>` (`tools/runtime/dispatch.js#renderRefusalLine`). The `PermissionRequest` pack's deny
  reaches the caller as its own, and the early twin's refuses at `PreToolUse`. A rule a deny names
  that the list does not declare is still a failed pack (`tools/runtime/dispatch.js@69a58469:170-177`).
  `act-binding.js` reaches S3 through `pyrun.sh` (TOOL-dWellOiledMachine-8 S3) and exports
  `resolveActCall`. Observed by AC4, AC6, AC9, AC10.
- **S6** — In-script spawns declared. An admitted harness's declaration is the stage rows of its
  named call's `workflow` entries, each stage key with its `role` and `fan`, as
  `handoff.py stage-rows <stem>` (TOOL-dWellOiledMachine-975) prints them, the `fan` being
  `tools/roles/roles_lib.py#derive_stage_rows`' answer, the row's own else its kind row's default; run
  as a bounded subprocess through `supervise.py#run_kit_tool`, since a kit imports no sibling kit
  (PLAY-dOrderedCharter-7, oc7:202-205). A role's declared count is the largest, over those entries,
  of the sum of its stages' `fan` within one entry, since an act runs one entry and its args do not
  say which. A harness with no stage rows declares no spawn; the verb's refusal at the reconcile
  answers `void`, naming it. Observed by AC7.
- **S7** — Reconciled at the act's end. `python act_binding.py reconcile <act>` reads the act
  session's transcript through the runtime kit's inline block `session_glob_py`
  (TOOL-dWellOiledMachine-34 S2, §8 F4), as TOOL-dWellOiledMachine-32 S6 resolves its transcript
  pointer, its Workflow runs as the run directories under the transcript's `subagents/workflows/`, and
  each run's started agents and their `type` through `handoff.py agents --run <run-id> --session
  <file> --json` (TOOL-dWellOiledMachine-975), run as a bounded subprocess through
  `supervise.py#run_kit_tool`; the runtime kit loads neither runlog's `resolve_session_tree` nor the
  roles kit's `load_run_journal`. An agent whose `type` is null counts as no stage's role, and the
  verb's refusal answers `void`, naming it. It answers `void` when an agent's type is no stage's
  role, when a role's agents outnumber its S6 declared count, or when the session holds more than one
  run; else `clean`. It prints `reconcile — <act> · <clean|void> · <n> agent(s) · <reason>`.
  `supervise.py` runs it before each `act-exit` line and writes `witness=void` on a void, so the act's
  commits are never counted as its item's witness and the item re-runs. Observed by AC7.
- **S8** — `help/runtime.md` gains act binding, the named call, the held epoch, the seven rules and
  the reconcile. Observed by AC8.

## 3. Non-goals (OUT)

- Binding a call to the resolved shape's digest and the shape-run row: TOOL-dWellOiledMachine-19
  extends S4 and S7.
- The count of `agent()` calls between the journal's entries, which no hook sees: stated unchecked by
  the layer (`[act]`), and S7 reads what the platform journaled.
- An attended or unbound session's gated call: `runtime.attended-judge`'s, TOOL-dWellOiledMachine-10.
- Journaling each refusal and counting repeats: TOOL-dWellOiledMachine-49's breaker, over I11.
- A `remedy-call` on S5's `refusal` rows: TOOL-dWellOiledMachine-49 S7 adds the field and requires it
  on every `self` row, so the four `self` rows are handed to that unit (§3 Edges).
- The source of the `script` and `allow` fields: no dBoundRoles spec renders either
  (TOOL-dBoundRoles-3 renders five blocks, its S2, S3), so §8 F5 holds the ask; an act with no `allow`
  admits no main-loop shell call.
- The owner's session hosting a role act under its owner binding: TOOL-dWellOiledMachine-25, the only
  driver, launches every act through the supervisor.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-10` — `dispatch.js`, whose `PermissionRequest` run the act-binding pack registers on, and its permission-rule matcher
- **consumes-from** `TOOL-dWellOiledMachine-39` — `refs/gov/bindings`, the act's binding and its `epoch`, read through `read_binding`
- **consumes-from** `TOOL-dWellOiledMachine-12` — `session-bindings`: S4's first rule reads the caller's binding through `session_binding.py read`
- **consumes-from** `TOOL-dWellOiledMachine-6` — `supervise.py`, which writes the named call at launch, the held epoch at each fence read, and runs the reconcile before `act-exit`
- **consumes-from** `TOOL-dWellOiledMachine-8` — `pyrun.sh`, through which `act-binding.js` reads its facts
- **hands-off** `TOOL-dWellOiledMachine-25` — `act_binding.py`'s `write_named_call`, `read_held_epoch` and `resolveActCall`, which the only-driver unit calls and extends for a call the owner's session hosts
- **hands-off** `TOOL-dWellOiledMachine-19` — `act_binding.py`, whose call check and reconcile that unit extends with the shape digest and the shape-run row
- **consumes-from** `TOOL-dWellOiledMachine-975` — `handoff.py stage-rows` and `handoff.py agents --json`, which S1, S6 and S7 run as bounded subprocesses
- **consumes-from** external — TOOL-dBoundRoles-3's work order, which carries no `allow` list or `script` (§8 F5)
- **hands-off** `TOOL-dWellOiledMachine-49` — S5's four `self` rows (`unnamed-call`, `agent-call`, `shell-allow`, `write-tool`), each owed a `remedy-call` once 49 S7 requires one

## 4. Design

### Evidence

- No `PermissionRequest` entry exists (`git grep PermissionRequest -- tools` is empty at this base),
  and the one spawn check is `PreToolUse` on `Workflow|Agent` (`.claude/settings.json:3-9`).
- `checkHarnessCall` resolves a `scriptPath` against the declared harnesses
  (`tools/hooks/agent-cap.js:1735`), the rule TOOL-dBoundRoles-25 S2 moves into
  `tools/roles/spawn-guard.js`; S4's fourth rule resolves `target` the same way.
- A Workflow run's agents are journaled by the platform in `journal.jsonl`, one `started` line per
  agent, and each agent's type is in its `.meta.json` (measured on this node on 2026-10-26, run
  `wf_7c0507f0-43d`; PINNED, re-measured by TOOL-dWellOiledMachine-1's spike).
- Only `PermissionRequest` fails closed below 2.1.295 (layer-runtime `[enforce]`), so the deciding
  entry is that one and the `PreToolUse` twin only refuses early.
- `load_fragment` calls `check_refusal_fields`, which refuses a `refuse` fragment whose `refusal` is
  absent or empty (`tools/settings-merge.py#check_refusal_fields`); the rev-7 builder ran
  `load_fragment` on rev-7's row-less S5 fragment in scratch and saw that refusal (run
  `wf_2a3080b8-cbd`, base `880a5a19f`).
- `resolveRefusal` takes a refusal's text from a JSON `reason` or from stderr, matches its last line
  against `rule — <rule>`, and returns a failed verdict where none matches or the rule is undeclared
  (`tools/runtime/dispatch.js#resolveRefusal`); `readVerdict` reads exit 2 as a refusal with stderr
  as its text (`tools/runtime/dispatch.js#readVerdict`).

### The decision, per caller

| Caller | Workflow | Agent | Bash, PowerShell | Write family |
|---|---|---|---|---|
| act session, `tool = Workflow` | the named call, once | deny | `allow` list | deny |
| act session, `tool = none` | deny | deny | `allow` list | allow |
| agent inside the admitted call | allow | allow | allow | allow |
| any session, stale epoch or no binding | deny | deny | deny | deny |
| attended or unbound session | no decision | no decision | no decision | no decision |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `act_binding.py` with `facts`, `reconcile`, `--fixture` | runtime kit file | none |
| `write_named_call`, `read_held_epoch` | Python functions | `write`, `read`, OK |
| `act-binding.js`, `resolveActCall` | runtime kit file, JS function | `resolve`, OK |
| `act-binding.fragment.json`, `act-binding-early.fragment.json` | hook packs | none |
| `no-binding`, `stale-epoch`, `unnamed-call`, `agent-call`, `shell-allow`, `write-tool` | refusal rules | none |
| `<act>.named.json`, `<act>.admitted` | node-local files | none |

### Files touched (estimate)

- `tools/runtime/act_binding.py`, `tools/runtime/act-binding.js`,
  `tools/runtime/act-binding.fragment.json`, `tools/runtime/act-binding-early.fragment.json` (new)
- `tools/runtime/supervise.py`: the named call at launch, the pid file's `epoch`, the reconcile
- `tools/runtime/kit.toml`
- `help/runtime.md`

### Alternatives rejected

- **The epoch read from the lease ref at each call.** `read_claims` fetches the remote
  (`tools/unattended/unattended.sh:2118`), and a second parser of the lease record is what
  TOOL-dPlacedRequest-1 S2 refuses; the supervisor already re-reads the lease each beat and dies with
  its fence.
- **The packs shipped without `refusal` rows, a later unit adding them.** `load_fragment` refuses a
  row-less `refuse` fragment, so neither pack could register in between, and a pack declared class
  `warn` instead never blocks (TOOL-dWellOiledMachine-10 S2).
- **SubagentStart and SubagentStop journal lines as the reconcile's population.** The platform's
  `journal.jsonl` already names every agent an admitted script started, including one whose stop
  never fires.

## 5. Production-readiness checklist

- security — deny by default in an act session: no binding, a stale epoch, an unnamed call or a shell
  command outside the act's list is refused; the deciding entry fails closed; the early twin can only
  refuse.
- perf / scale — one Python start per gated main-loop call in an act session, about 0.3 s on this
  node, UNVERIFIED; nothing runs outside act sessions.
- error / empty / loading states — a missing named file denies; a missing run directory reconciles
  `clean` with 0 agents, since the act made no call.
- observability — every deny names the rule, the act and the differing field, and the dispatcher's
  `refusal — <pack> · rule <rule> · actor <actor> · remedy` line names who acts; every reconcile
  prints one line the supervisor journals.
- risks — a fence moved on another node while this node's supervisor is dead admits calls at the old
  epoch until the node tick's reconcile kills the act (TOOL-dWellOiledMachine-6 S6); stated, not closed.
  The four `self` rows carry no `remedy-call` until TOOL-dWellOiledMachine-49 adds it; handed off.
- testing — the fixture cases of §6 and the arms of §7.
- migration — none: attended sessions are untouched, and only acts the supervisor launches are bound.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

The fixture is `python act_binding.py --fixture --plant <case>`: a scratch repository under `%TEMP%`
with a short name, a session binding, a binding ref, a supervisor pid file, a named call, and a
payload piped through `node act-binding.js <Event>` with `GOV_SESSION_KIND=act` and `GOV_ACT` set.

- **AC1** — When `--plant named` runs `write_named_call` for a Workflow work order, the named file
  carries `tool` `Workflow`, the script's `target`, its `workflow` and a 12-hex `args-sha`, and one
  naming `tools/workflows/tier2-review.js` carries `workflow` `closing-review`, `spec-review`; for a
  work order with no `script` it carries `tool` `none`.
  Red when: a field is missing or `returns` changes `args-sha`.
- **AC2** — When `--plant stale-epoch` moves the pid file's `epoch` past the binding's, a main-loop
  `Bash` call inside the `allow` list and a subagent's `Edit` are each denied naming `stale epoch`,
  the deny's last line `rule — stale-epoch`; with the pid file removed, each is denied too.
  Red when: any gated call is allowed under a stale or absent epoch.
- **AC3** — When `--plant no-binding` deletes the session binding, the first `Workflow` call is denied
  naming `no binding`, the deny's last line `rule — no-binding`.
  Red when: an unbound act session's call is allowed.
- **AC4** — When `--plant named-call` pipes the named `Workflow` call twice through
  `node act-binding.js PermissionRequest`, the first is allowed and creates the admitted marker; piped
  through `node act-binding.js PreToolUse`, the second exits 2 with a deny whose last line is
  `rule — unnamed-call`; a call to another declared harness, one with `args.act` changed and one with
  an extra argument are each denied naming the field, each ending `rule — unnamed-call`.
  Red when: an unnamed or repeated call is allowed, or a deny ends without its rule line.
- **AC5** — When `--plant shell` sends `Bash` with `git status` against an `allow` of
  `Bash(git status:*)` it is allowed, `Bash` with `rm -rf x` is denied ending `rule — shell-allow`,
  an `Agent` call is denied ending `rule — agent-call`, and a main-loop `Edit` in the Workflow act is
  denied ending `rule — write-tool`.
  Red when: a command outside the list runs.
- **AC6** — When `--plant early-crash` makes the `PreToolUse` twin exit 1 on an unnamed `Workflow`
  call, `node dispatch.js PreToolUse` over the fixture's pack table journals the twin's hook failure
  and lets the call on, and `node dispatch.js PermissionRequest` denies it with the line
  `refusal — act-binding · rule unnamed-call · actor self`, never `BLOCKED by dispatch`; and the twin
  never answers `allow` on any plant.
  Red when: a crashed early entry admits the call, which is today's split where `PreToolUse` alone
  binds, or the deciding pack's deny reads as a failed pack.
- **AC7** — When `--plant reconcile` plants a run whose agents match its stage rows, the reconcile
  prints `clean`; with one extra agent of a declared role past its `fan`, one agent of an undeclared
  type, or two run directories, it prints `void` naming each; a run of a harness two entries name is
  judged against the larger entry's count; and
  `supervise.py --fixture --plant void-exit` writes `act-exit` with `witness=void`.
  Red when: an undeclared agent leaves the witness standing.
- **AC8** — When `grep -n "act binding\|held epoch\|reconcile" runtime.md` runs over the help page,
  each is named.
  Red when: the page omits one.
- **AC9** — When `python tools/settings-merge.py --resolve-pack` runs over S5's
  `act-binding.fragment.json`, and likewise over `act-binding-early.fragment.json`, each exits 0 and prints six
  `refusal.<rule>=<actor> · <remedy>` lines, one per rule of S5's table.
  Red when: a pack is refused at registration for a missing or empty `refusal` list.
- **AC10** — When `--plant named-call` sends the repeated named `Workflow` call through
  `node dispatch.js PermissionRequest` over the fixture's pack table, the deny ends with
  `refusal — act-binding · rule unnamed-call · actor self`, and `--plant stale-epoch` sends a gated
  call that ends with `refusal — act-binding · rule stale-epoch · actor driver`.
  Red when: a deny reaches the dispatcher with no rule line and is counted a failed pack.

## 7. Gates

`check-wiring self-test` · `settings-merge selftest` · `lexicon naming predicates` · `policy fixtures` · `memory hygiene` · `runtime selftest` · `runtime points registry`

The broad guard `{prefix}/` leaves the line by the checker's floor; the bar at the close runs it.
S5's `refusal` rows are read by `load_fragment` at every render and by
`tools/check-wiring.sh#read_fragment_keys`, the checker's one fragment reader, which reads each
fragment's `settings-merge.py --resolve-pack` view and reports a fragment the merger refuses as
declaring nothing; `settings-merge selftest` and `check-wiring self-test` carry those two readers, so
the line names both.

New arm: tools/runtime/act_binding.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC10 · each plant staged against a decision with the epoch compare removed, the admitted marker removed, a reconcile that reads no agent's type, and an `act-binding.js` whose deny carries no rule line · none
New arm: tools/runtime/supervise.py · covers AC7 · the void-exit plant staged against a supervisor that skips the reconcile · none

## 8. Open questions

- **F1 — Which epoch is "the lease's" at a call?** (a) The epoch the node's supervisor last read at
  its fence, from its pid file; (b) the lease ref read at each call through `read_claims`, which
  fetches the remote. (b) puts a network fetch on every gated call and adds a lease reader beside the
  one parser. Rung 3, the option meeting every criterion with the fewest open questions; its limit is
  §5's risks line. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Where is the decision written?** (a) In JavaScript beside the dispatcher, with one Python
  read of the facts per call; (b) wholly in Python. (b) needs a second copy of the dispatcher's
  permission-rule matcher. Rung 3, reuse of the seam. RESOLVED (agent, 2026-10-26, delegated): (a).
  widens: none · relaxes: none
- **F3 — What does a role act name for the shell?** (a) The work order's `allow` list, empty by
  default; (b) every command, judged only by the guard packs. (b) leaves the 25 ad-hoc scripts the
  layer binds unbound. RESOLVED (agent, 2026-10-28, delegated): (a) as an explicit list of
  permission-rule entries, empty by default, rung 1: layer-runtime `[act]` "an act session's allowance
  names the commands it may run", and TOOL-dBoundRoles-3, whose work order carries no such list
  (TOOL-dBoundRoles-3 S2, S3), so the list's carrier is §8 F5's pick, the field asked of dBoundRoles' work order, and not the work
  order as br3 renders it today. The 2026-10-26 pick named
  the work order as the carrier. widens: none · relaxes: none
- **F4 — How does `act_binding.py` read the stage rows, a run's agents and the act session's tree?**
  The stage rows are read only through the roles kit's `load_workflows` (TOOL-dBoundRoles-22 S2), the run journal
  through its `load_run_journal`, the session tree through runlog's `resolve_session_tree`, and a kit
  imports no sibling kit (oc7:202-205). Options: (a) verbs run as bounded subprocesses, each owned by
  one fork of this build; (b) declared `requires_if` rows on `tools/runtime/kit.toml` naming `roles`
  and `runlog`, admitting the in-process loads as `tools/memory-tree/kit.toml:8`'s rows admit theirs.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 1, PLAY-dOrderedCharter-7 (oc7:202-205): the
  stage rows through `handoff.py stage-rows` and a run's started agents and their types through
  `handoff.py agents --json`, both built by TOOL-dWellOiledMachine-975, which this build adopted under
  `doc.build-method#m10-if-the-run-is-unattended` in place of the asks TOOL-dWellOiledMachine-43 §8 F3 and TOOL-dWellOiledMachine-30
  §8 F3 made of dBoundRoles (TOOL-dBoundRoles-112), and the transcript through
  TOOL-dWellOiledMachine-34 §8 F4's inline `session_glob_py` block. This fork asks for nothing of its
  own. widens: none · relaxes: none
- **F5 — Where do a launch's `script` and `allow` come from?** TOOL-dBoundRoles-3's work order renders
  `item`, `inputs`, `allowance`, `return` and `witness`, its allowance path prefixes in the
  `ROUTED_PATHS` grammar (TOOL-dBoundRoles-3 S2, S3), and no dBoundRoles spec names a harness script or a
  permission-rule list. Options: (a) an ask to dBoundRoles for both on the work order, rendered by
  br3's renderer; until it lands every act is the headless form and admits no main-loop shell call;
  (b) the runtime kit owns both in a table of its own keyed by item tag, a second home of what an
  item's work order carries; (c) no `allow` at all, every main-loop shell call denied, and `script`
  set by `launch_act`'s caller. Recommendation: (a), the ask the build run would file to dBoundRoles
  (TOOL-dBoundRoles-3): the work order stays the one carrier of what an act is handed. RESOLVED (owner,
  2026-10-29): (a) the ask to dBoundRoles for `script` and `allow` on the work order.


## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-66.
- rev-3 · 2026-10-28 · §2 S1, S6, S7 · §3 non-goals, Edges · §7 · §8 F3, F4, F5 · §10 · re-grounded on
  the parents at `d1721ef20` by the cross-check record
  `build/2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck.md`, rows 21 and 24: the work
  order carries no `allow` or `script`, so their source is F5's ask and F3 is re-resolved; the stage
  rows, run journal and session tree are read through verbs as F4 picks, never imported. Fork
  dedupe: §2 S1, S6, S7 · §3 Edges · §8 F4 · §10 moved; F4 is re-resolved onto the canonical forks,
  the stage rows TOOL-dWellOiledMachine-43 §8 F3, a run's agents TOOL-dWellOiledMachine-30 §8 F3 and
  the transcript TOOL-dWellOiledMachine-34 §8 F4's `session_glob_py`.
- rev-4 · 2026-10-29 · §2 S1 · §8 F3, F4, F5 · F5 resolved by the owner to (a), the ask to dBoundRoles, by the brief
  `prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md`; S1 and F3 name the work order
  as the asked carrier, and F4 reads its canonical forks as resolved.
- rev-5 · 2026-12-03 · §2 S1, S6 · §3 Non-goals · §8 F3, F4, F5 · `br3:48-61` re-cited as TOOL-dBoundRoles-3
  S2, S3 and `br22:38-44` as TOOL-dBoundRoles-22 S2; S6's declared `fan` is `derive_stage_rows`' answer,
  the kind default applied, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-1-reground-brief and
  the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 9, 10.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-13 · §2 S1, S2, S4, S5, S6, S7 · §3 Edges · §4 Files touched · AC1, AC4, AC7 · §7 · §8 F4 ·
  §10 · re-ordered from 32 to 33, after TOOL-dWellOiledMachine-975 (order 32) and
  TOOL-dWellOiledMachine-34 (moved to order 32 at its rev-7), whose S2 builds the `session_glob_py` block S7 reads; the
  former is a `consumes-from` edge, and the latter is held by the order alone, since spec 34 declares
  no edge back and is not this revision's to write; S1's `workflow`, S6 and S7
  read `handoff.py stage-rows` and `handoff.py agents --json` as TOOL-dWellOiledMachine-975 builds
  them, in place of the asks to dBoundRoles, and `workflow` lists every entry a shared harness serves.
  The builder's three findings folded: `checkAllowance` is already exported (`tools/runtime/dispatch.js@69a58469:270`), so
  Files touched drops `dispatch.js`; S2's epoch is a second line, so line one keeps the
  `<pid> <start utc> <image>` shape `check_supervisor_live` and `check_pid_alive` read; S5 states
  that the early twin's denies read as failed packs under failure `open` until
  TOOL-dWellOiledMachine-66, and AC4 observes the pack directly. §7 gains the runtime points registry
  leg `act_binding.py` trips. The order check: the main loop took the spec writer's second option, which moves fewest units. Unit 34
  moves to order 32, since all it consumes (TOOL-dWellOiledMachine-16, -32, -33) is CLOSED and all that consumes
  it sits at order 54 or later; this unit moves to 33, so TOOL-dWellOiledMachine-19 (order 33, held by its
  `consumes-from` edge) and TOOL-dWellOiledMachine-66 (order 37) keep their orders, and -30 and -49 with them. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief and the builder's run wf_e18ec9c8-e01.
- rev-8 · 2026-12-13 · §2 S4, S5 · §3 Non-goals, Edges · §4 Evidence, Inventory, Alternatives
  rejected · §5 · AC2, AC3, AC4, AC5, AC6, AC9, AC10 · §7 · §10 · absorbs TOOL-dWellOiledMachine-66,
  now WONTDO with this unit as its successor. The rev-7 builder handed back before writing: unit 31's
  `check_refusal_fields`, called by `load_fragment`, refuses rev-7's row-less S5 fragment, so the
  packs cannot ship first and gain their rows later. S5's packs now carry 66 S1's `refusal` rows,
  verbatim in rule, actor and remedy; S4 ends each deny with 66 S2's `rule —` line, sent as exit 2 on
  stderr, the channel `resolveRefusal` reads; S5's sentences reading an unruled deny as a failed pack
  are dropped. AC4 and AC6 are reworded to match, and AC9 and AC10 fold in 66's AC1 and AC2 for the
  two act-binding packs. The `hands-off` edge to 66 becomes one to TOOL-dWellOiledMachine-49 for the
  four `self` rows, the edge 66 declared, and §7 gains `settings-merge selftest`. The CLOSED
  TOOL-dWellOiledMachine-31 keeps its text, its `hands-off` edge to 66 included, which 66's retained
  `consumes-from` edge to 31 still answers. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-7-rev8-brief and the builder's run wf_2a3080b8-cbd.

## 10. Reuse audit

The seams extended: the dispatcher's `PermissionRequest` run and its permission-rule matcher
(TOOL-dWellOiledMachine-10 S8); the published binding through `read_binding`
(TOOL-dWellOiledMachine-39 S6); the session binding's one reader (TOOL-dWellOiledMachine-12 S2); the
supervisor's pid file and fence read (TOOL-dWellOiledMachine-6 S1, S7); and the platform's run
journal, the session tree and the declared stage rows, held by `load_run_journal`
(`tools/roles/handoff.py:686`), `resolve_session_tree` (`tools/runlog/extract.py:266`) and
`load_workflows` (`tools/roles/roles_lib.py:364`, cited by scout C at `:339` on an older base), each
reached as §8 F4 records, through TOOL-dWellOiledMachine-975's `handoff.py stage-rows` and
`handoff.py agents --json` and TOOL-dWellOiledMachine-34's `session_glob_py` block, never imported
(oc7:202-205); the bounded runner of a sibling kit's verb, `tools/runtime/supervise.py#run_kit_tool`;
and the dispatcher's exported matcher `tools/runtime/dispatch.js#checkAllowance`. The probe
`python tools/codebase-map/reuse_lookup.py "bind a Workflow or Agent call to the act and refuse a
stale epoch"` ranked `load_workflows`, `CensusRefused`, `ScopeRefused` and `read_bindings`; the first
is the reader `handoff.py stage-rows` reaches, and `read_bindings` (`tools/memory-tree/tree_lib.py`) parses Serves lines, not acts.
S5's rows extend TOOL-dWellOiledMachine-31's `refusal` contract and its registration check
(`tools/settings-merge.py#check_refusal_fields`), and S4's rule line the dispatcher's
`tools/runtime/dispatch.js#resolveRefusal`. The probe `python tools/codebase-map/reuse_lookup.py
"declare refusal rows for a refuse class hook pack"`, run for TOOL-dWellOiledMachine-66, ranked
`rows`, `row`, `refusal` and `Refusal` by name stem, none a pack's refusal list, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "how is a role act's Workflow call bound to
its act and epoch at PermissionRequest" --terms "act binding epoch PermissionRequest dispatcher
Workflow Agent spawn guard task-sha in-script reconcile"`
