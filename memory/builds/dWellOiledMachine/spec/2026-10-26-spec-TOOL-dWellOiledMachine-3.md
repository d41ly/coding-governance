# TOOL-dWellOiledMachine-3 — the owner's lifecycle requests: pause, resume, withdraw, supersede, attend and unattend through one guarded command

**Status:** CLOSED · rev-6 · 2026-12-15 · node a · Tier-2 · base 0689e7fa · streams tooling · order 45 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0281@b4f7b233 whole
**Carries:** node:item.life.request
**Carries:** node:item.life.close
**Carries:** node:item.life.snapshot
**Carries:** node:policy-key.attendance.scope
**Carries:** node:record-kind.attendance-override
**Carries:** node:record-kind.lifecycle-request

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-3-deviation-31.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-3-deviation-31.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-3-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-3-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1390.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1390.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1391.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1391.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1392.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1392.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1393.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-3-deviation-1393.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-3-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-3-1-spec-reviewer.md) | journal | — |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-3-1-prompt-writer.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-3-1-prompt-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-3-2-spec-writer.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-3-2-spec-writer.md) | log | — |
| [2026-12-15-prompt-TOOL-dWellOiledMachine-3-standin-brief.md](../prompts/2026-12-15-prompt-TOOL-dWellOiledMachine-3-standin-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

A build can end today only by landing: the owner's pause, resume and abort exist for unattended runs
alone (`--hold`, `--resume`, `--abort`), supersede does not exist, a pause has no ceiling, and nothing
closes a withdrawn build's leases and mailbox (gap-flow-10). This unit gives the owner one guarded
command for pause, resume, withdraw and supersede, mapped onto those verbs and the loop's rows; a
pause is a declared wait within `flow.wait-ceiling` that `leases.renewal: progress` renews, past
which an owner item asks to resume, withdraw or stay paused, and that item unanswered at
`run.owner-deadline` parks the build with its lease released (the owner's FK-4-10); a withdrawal or
supersession closes the build's leases with terminal tombstones and its mailbox, every message
copied into the build folder first; and attend and unattend each write an `attendance override`
record scoped by `attendance.scope` (the night pass, point 1).

## 2. Scope (IN)

- **S1** — The guarded command, `python tools/runtime/lifecycle.py <verb> <slug> [--by <slug>]
  [--value <attendance value>]`, verbs `pause`, `resume`, `withdraw`, `supersede`, `attend` and
  `unattend`. Every verb first runs `check_terminal_proof` (TOOL-dDeclaredLoop-2 S5); without it the
  command prints the request it would write and exits 2, writing nothing. `supersede` requires `--by`
  naming a build folder that exists. Observed by AC1, AC7.
- **S2** — The lifecycle request, `record-kind.lifecycle-request`: one commit per request on the
  append-only ref `refs/gov/life/<slug>`, built by `build_gov_commit` parented on the tip read and
  written by `write_gov_ref` (TOOL-dPlacedRequest-11 S1, S2), its message the header `gov-life
  <slug>/<id>` and the keys `id` (the first 12 hex of SHA-256 over verb, slug, session and the request's
  UTC second), `verb`, `build`, `by`, `session`, `fleet-tag` and `requested-utc`. A `[[record-kind]]`
  row `lifecycle-request` in `tools/memory-tree/record-kinds.toml` (TOOL-dTotalRecall-1 S1, -18 S1)
  names that home with every cell `tools/memory-tree/record_kinds.py#check_row` requires: `tag =
  "record.lifecycle-request"`, `layer = "layer.runtime"`, `home = "refs/gov/life/*"`, `schema = { form
  = "header", fields = [...] }` naming the seven keys above, as the `claim` row holds its ref's commit
  keys, `writer = "lifecycle.py"`, `readers = []` with a `readers-none` naming `read_life_requests` as
  its one reader, `lifecycle = "append-only"`, `check` the `runtime selftest` leg, and `purpose` last,
  `{ text, source }`, one line of at most `PURPOSE_BYTES` cited `<path>:<line>`. `record_kinds.py new`
  writes only `fields`, `fence` and `generated` rows, so the row is appended by hand and the registry's
  rendered view re-written by `record_kinds.py --write`. `read_life_requests(slug)` is the one reader.
  Observed by AC1.
- **S3** — The mapping, `apply_request(request)`, one idempotent step list per verb (§4 "The
  mapping"): `pause` holds the run through `unattended.sh --hold <slug> --code host-owner-action
  --until owner --reason <request id> --keepalive-unreachable <this node's fleet tag>`
  (`tools/unattended/unattended.sh#run_hold`) where a run-state file exists, the tag the one
  `tools/runtime/profile.py#resolve_repo_fleet_tag` answers, since `run_hold` refuses exit 56 without
  `--reaped <live keepalive id>` or `--keepalive-unreachable <node>` and an owner's terminal holds no
  keepalive it can reap; the pause's refusal is `run_hold`'s dirty-tree refusal,
  `tools/unattended/unattended.sh#check_clean`'s exit 2, printed `life — refused · <slug> · <its
  stderr line>` with no B19 and no wait written. It then records B19 (TOOL-dDeclaredLoop-13) by running
  the loop kit's verb `python loop_transition.py record --build <slug> --from <state> --item
  item.life.request --outcome <o> --witness <sha>` (TOOL-dDeclaredLoop-3 S5, dl3:60-61) as a bounded
  subprocess, found through the inlined `resolve_kit_dir` block, since a kit imports no sibling kit
  (oc7:202-205), and declares S4's wait; `resume` releases the run through `verb_resume`
  (`tools/unattended/unattended.sh#verb_resume`), records B20 and the pause wait reads woken;
  `withdraw` and `supersede` end the run through `verb_abort`
  (`tools/unattended/unattended.sh#verb_abort`) and run S5. Each step prints `life — <item tag> ·
  <slug> · <outcome>`. Observed by AC2, AC3, AC4.
- **S4** — The pause wait: `declare_wait("pause", <request id>, <slug>, on="refs/gov/life/<slug>",
  seconds=flow.wait-ceiling × 3600, outcome="pause-ceiling")` (TOOL-dWellOiledMachine-18 S2), the
  ceiling read by running `<sys.executable> <policy kit>/policy.py get flow.wait-ceiling` as a
  bounded subprocess, the policy kit found through the inlined `resolve_kit_dir` block, since a kit
  imports no sibling kit (PLAY-dOrderedCharter-7, oc7:202-205, :379-380); on `get`'s exit 2 the pause
  is refused with `life — refused · flow.wait-ceiling · <reason>`, its stderr line, and no wait is
  declared. The kind `pause` joins `WAIT_KINDS` with no wake, and the outcome
  `pause-ceiling` joins `WAIT_OUTCOMES`: it raises `raise_owner_item("owner-write", <slug>, ["resume",
  "withdraw", "stay-paused"], "stay-paused", key=<wait id>)` (TOOL-dWellOiledMachine-48 S1), whose
  owner-only kind parks the build with its lease released when it is still unanswered at
  `run.owner-deadline` (TOOL-dWellOiledMachine-48 S5). The owner answers by running the verb:
  `resume` or `withdraw` answers the open item with its own name, and `pause` on a paused build
  answers `stay-paused` and declares a fresh pause wait. Observed by AC2.
- **S5** — The close program for `withdraw` and `supersede`, in flow-steps' `[lifecycle]` order:
  `life.quiesce`, `unattended.sh --quiesce <slug> --request <id>` (TOOL-dWellOiledMachine-58 S7), which
  exits 3 while a unit holder has neither acked nor passed `runtime.act-ceiling`, the command then
  printing `life — waiting · <n> unit lease(s)` and exiting 3 for the owner to run again;
  `life.notify`, `notify_dependents(<slug>, <verb>, <by>)` (TOOL-dWellOiledMachine-48 S12);
  `item.life.snapshot` (S6); `life.unlease`, `unattended.sh --unlease <slug>`
  (TOOL-dWellOiledMachine-58 S9), which writes every unit lease and the build lease `withdrawn`, gives
  every message a `mailbox-message` record in the build folder, the undisposed ones titled `<id> —
  undisposed at close`, and only then prunes the mail refs; and `item.life.close`, T4 (`withdrawn`)
  or T5 (`superseded`, carrying `by`), as `tools/loop/loop.toml` labels TOOL-dDeclaredLoop-15's two
  rows, through the same `loop_transition.py record` subprocess
  (TOOL-dDeclaredLoop-15 S3). Every step
  is skipped when its witness already stands, so a re-run finishes a close a crash left half done.
  Observed by AC3, AC4.
- **S6** — `item.life.snapshot`, the card's terminal snapshot committed while the build still holds
  its lease: `manifest-check.sh --card --follow --build <slug> --to <withdrawn|superseded> --terminal`
  (TOOL-dPlacedRequest-2 S4, S5), its witness the newest `card` record naming that state, printed
  `snapshot — <slug> · <state> · <record>`. A follow that writes no record stops the close before
  `--unlease`, exit 2. Observed by AC3.
- **S7** — A request on a build no lease holds. Where `unattended.sh --claims` reads the build lease
  absent, `released` or terminal, the command declares an `owner-request` wait keyed by the request id
  and the slug (TOOL-dWellOiledMachine-18 S7) on `refs/gov/life/<slug>` before it writes the request,
  and applies nothing itself: the node tick's sweep wakes the wait and runs this unit's wake,
  `wake_request(wait)`, which `WAIT_KINDS["owner-request"]` now names, applying the request under the
  wait's cadence lease. Where the close still waits on a unit holder, the wake declares the wait again
  on `refs/gov/mail/<slug>/`, so the holder's ack wakes it. Observed by AC5.
- **S8** — The `attendance override`, `record-kind.attendance-override`: `attend` and `unattend` write
  one commit on `refs/gov/attendance` through `write_gov_ref`, its keys `value` (an `attendance` value,
  `--value` or `announce` for `attend`, and `unattended` for `unattend`), `scope`, read from
  `attendance.scope` (the `tools/policy/catalogue.toml` row of that name) at the write by a `policy.py get
  attendance.scope` subprocess found the same way, `get`'s exit 2 refusing the write, `build`,
  `session`, `fleet-tag` and `written-utc`, with its `[[record-kind]]` row beside S2's. The reader
  `resolve_attendance(build, session, repo)` and `python lifecycle.py attendance --build <slug>`
  answer the newest override in force: a `session` override while its session is the asking one, a
  `build` override while its build is open, a `repository` override always, and otherwise the policy
  value of `attendance`. The breakpoints read that value through
  `tools/loop/breakpoints.py#read_policy_values`, one in-process policy read whose `attendance` defaults
  to `unattended`, which `tools/loop/breakpoints.py#read_breakpoints` hands to the pure
  `derive_breakpoints` (KICK-dKeptSession-17 S4). The re-point sits in `read_breakpoints`: after that
  read it replaces `values["attendance"]` with that verb's answer for its build, run as a subprocess, as
  it already replaces `review.breakpoints` with `read_tag_policy`'s answer, so `read_policy_values` and
  `derive_breakpoints` stay as built. Observed by AC6.
- **S9** — The two stand-ins' witness reader: `check_life_witness(slug, item)` in `lifecycle.py`
  lands as the witness reader for `item.life.request` and `item.life.close`, and both `[[stand-in]]`
  rows stay in `tools/loop/loop.toml`, since an `item.life.*` tag resolves only through its stand-in
  row while TOOL-dDeclaredLoop-13 S6 admits no `[[item]]` row for the life program. The rows leave
  the list only when TOOL-dDeclaredLoop-13 S6 admits one, asked of dDeclaredLoop as
  TOOL-dDeclaredLoop-123 (§8 F5). Observed by AC8.
- **S10** — `help/runtime.md` gains a lifecycle section: the six verbs, the terminal proof, the pause
  ceiling and its owner item, the close's order, the snapshot and the three attendance scopes.
  Observed by AC9.
- **S11** — The fixture, `tools/runtime/lifecycle_fixture.py --case <name>`: a bare remote and two
  clones under `%TEMP%` with short names, two fleet tags, a planted build with a run-state file, a
  build lease, a unit lease held on the second tag and mail on both, the terminal proof planted by a
  pseudo-terminal or withheld, and `flow.wait-ceiling` and `run.owner-deadline` planted small. It
  prints the verbs' last lines and the refs' states. Observed by AC1 to AC8.

## 3. Non-goals (OUT)

- No record door: TOOL-dWellOiledMachine-58's `check_writer_binding` judges every lease, mail and
  tombstone write this unit's close makes.
- No lease renewal during a pause: TOOL-dWellOiledMachine-46 renews a lease on every declared wait
  inside its deadline, the pause among them.
- No owner-item mechanics: raising, deciding and pushing are TOOL-dWellOiledMachine-48's.
- No `deploy.unlease` and no landing close: dShippedRelease's, and `life.unlease` alone closes a build
  until it lands (TOOL-dWellOiledMachine-58 S6).
- No dependent routing when a parent is withdrawn: TOOL-dDeclaredLoop-15's route, which
  TOOL-dWellOiledMachine-50 calls.
- No `step —` announcement under an attended value: TOOL-dWellOiledMachine-26's.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-58` — `check_writer_binding` and the `--quiesce` and `--unlease` verbs, which S5 calls and whose door admits the owner's guarded command
- **consumes-from** `TOOL-dWellOiledMachine-48` — `raise_owner_item`, the `owner-write` item S4's `pause-ceiling` outcome raises, and `notify_dependents`, S5's `life.notify` step
- **consumes-from** `TOOL-dWellOiledMachine-18` — `wait —`, the pause wait S4 declares and the `owner-request` wait S7 declares and wakes
- **hands-off** `TOOL-dWellOiledMachine-46` — `pause`, the declared wait whose lease that unit renews inside its deadline under `leases.renewal: progress`
- **consumes-from** external — TOOL-dDeclaredLoop-2 S5's `check_terminal_proof`, -3's `loop_transition.py record` verb, -13's B19 and B20 and stand-in list, -15's two close rows, T4 and T5 in `tools/loop/loop.toml`, and KICK-dKeptSession-17's `read_breakpoints` and `derive_breakpoints`
- **consumes-from** external — TOOL-dPlacedRequest-11's `write_gov_ref` and `build_gov_commit`, -1's `--claims`, -2's `--card --follow`, KICK-dKeptSession-5's `mailbox-message` kind, and TOOL-dTotalRecall-1's `record-kinds.toml`

## 4. Design

### Evidence

- The three verbs exist for unattended runs only: `--hold` → `run_hold`, `--resume` → `verb_resume`
  and `--abort` → `verb_abort` (`tools/unattended/unattended.sh#run_hold`, `#verb_resume`,
  `#verb_abort`), and no verb supersedes. `run_hold` refuses exit 56 unless it is given `--reaped
  <live keepalive id>` or `--keepalive-unreachable <node>`, and runs `check_clean`, which refuses a
  dirty tree exit 2 (`tools/unattended/unattended.sh#run_hold`, `#check_clean`); an owner's terminal
  pause passes `--keepalive-unreachable <this node's fleet tag>`.
- The loop already names the moves: B19 `@open` → `paused` and B20 `paused` → `@prior` on
  `item.life.request` (TOOL-dDeclaredLoop-13 §4), and TOOL-dDeclaredLoop-15 §4's rows into `withdrawn`
  and `superseded` on `item.life.close`, labelled T4 and T5 in `tools/loop/loop.toml`. Neither tag
  has an `[[item]]` row: each resolves through its `[[stand-in]]` row (TOOL-dDeclaredLoop-13 S6), and
  `tools/loop/loop_lib.py#PROGRAM_SEGMENTS` holds no `life`.
- The catalogue holds `attendance.scope` (its `tools/policy/catalogue.toml` row, `session`, `build`,
  `repository`, default `build`, owner dWellOiledMachine) beside the standing `attendance` row
  KICK-dKeptSession-17 S1 reads (owner dKeptSession).
- The program is flow-steps' `[lifecycle]` table
  (`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md:677-692`):
  `life.request`, `life.quiesce`, `life.notify`, `life.snapshot` ("commits the card's terminal
  snapshot"), `life.unlease` and `life.close`, attend and unattend stopping at the record.
- The queued claim's replay is refused by the parents once the tombstone stands: a queued write is a
  compare-and-swap on its recorded tip, so it yields on the moved tip, and an acquisition over a
  `withdrawn` build lease is refused `tombstone` (TOOL-dPlacedRequest-16 S3, S6).

### The mapping

| Verb | Today's verb | Loop row | Leases and mail | Wait |
|---|---|---|---|---|
| `pause` | `run_hold`, `host-owner-action` | B19 | kept | `pause`, `flow.wait-ceiling` |
| `resume` | `verb_resume` | B20 | kept | the pause wait woken |
| `withdraw` | `verb_abort` | T4 | `--quiesce`, notify, snapshot, `--unlease` | `owner-request` while a holder waits |
| `supersede` | `verb_abort` | T5, `by` | the same | the same |
| `attend`, `unattend` | none | none | none | none |

A build with no run-state file skips the today's-verb column; a build no lease holds runs every step
through S7's wake.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `apply_request`, `wake_request` | functions | `apply`, none · `wake`, none |
| `read_life_requests`, `resolve_attendance`, `check_life_witness` | functions | `read`, OK · `resolve`, OK · `check`, OK |
| `refs/gov/life/`, `refs/gov/attendance` | ref namespaces | none |
| `lifecycle-request`, `attendance-override` | record kind rows | none |
| `pause` | wait kind | none |
| `pause-ceiling` | wait outcome | none |
| `lifecycle_fixture.py` | fixture script | none |

### Files touched (estimate)

- `tools/runtime/lifecycle.py`: the command, the record, the mapping, the wake and the attendance reader
- `tools/runtime/waits.py`: the `pause` kind, the `pause-ceiling` outcome and the `owner-request` wake
- `tools/runtime/lifecycle_fixture.py`: the fixture
- `tools/memory-tree/record-kinds.toml`: the two record kind rows
- `tools/loop/breakpoints.py`: the attendance read re-pointed
- `help/runtime.md`: the lifecycle section

### Alternatives rejected

- **Lifecycle requests as mailbox messages.** KICK-dKeptSession-5 S3's twelve kinds have no pause or
  resume, and adding one is a parent change.
- **The close inside the owner's terminal for a build no lease holds.** The layer runs it as an event
  under its instance's cadence lease, so two nodes never close one build at once.

## 5. Production-readiness checklist

- security — every verb needs the terminal proof; every lease, mail and tombstone write passes the
  record door, whose prune rule refuses a mail ref whose messages were not copied first.
- perf / scale — one request commit per verb; a close is the three parent verbs and one transition.
- error / empty / loading states — a waiting quiesce exits 3 and re-runs; every step is skipped once
  its witness stands; a refused proof writes nothing.
- observability — one `life —` line per step, the request on its ref, the `snapshot —` line.
- risks — an owner who never re-runs a waiting withdraw leaves the wait to raise its item at
  `flow.wait-ceiling`.
- testing — the fixture cases under AC1 to AC8 and the arm in §7.
- migration — none: no request or override exists; `--hold`, `--resume` and `--abort` keep working.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

Each case runs `python lifecycle_fixture.py --case <name>` in its scratch clones.

- **AC1** — When `--case request-record` runs `lifecycle.py pause fx` with the terminal proof, the
  remote's `refs/gov/life/fx` tip carries `verb: pause` and `read_life_requests` prints it; without
  the proof it exits 2 and the ref is absent.
  Red when: a request is written without the proof.
- **AC2** — When `--case pause-ceiling` pauses `fx` with `flow.wait-ceiling` planted at `0.0003` and
  runs `waits.py sweep` past it, one `owner item owner-write fx` is posted with the options `resume`,
  `withdraw` and `stay-paused`, and past `run.owner-deadline` `owner_items.py decide` parks `fx` with
  its build lease `released`; `lifecycle.py resume fx` before the ceiling wakes the wait and posts none.
  Red when: the planted pause past the ceiling raises no owner item, or the item is decided `resume`.
- **AC3** — When `--case withdraw` runs `lifecycle.py withdraw fx` over three messages, one of them
  `open`, with one dependent build `fz`, it prints `snapshot — fx · withdrawn` before any mail ref is
  pruned, `fz`'s mailbox holds one `withdrawn` message, `memory/builds/fx/` holds three
  `mailbox-message` records with one titled `undisposed at close`, every lease of `fx` reads
  `withdrawn`, and the transition record names `withdrawn` on `item.life.close`.
  Red when: a mail ref is pruned before its messages are copied, the snapshot is missing, or a lease
  is left live.
- **AC4** — When `--case queued-replay` queues an offline claim on `fx`'s build lease in the second
  clone, withdraws `fx` from the first, then flushes the queue, the flush prints `yield` and the lease
  still reads `withdrawn`, and `--lease acquire build fx` there is refused `tombstone`; `--case
  supersede` writes T5 with `by: fy`.
  Red when: the queued claim replayed against the withdrawn build lands.
- **AC5** — When `--case unleased-withdraw` runs `lifecycle.py withdraw fx` on a build whose lease is
  `released`, the command prints `life — requested` and writes no tombstone, and the next
  `waits.py sweep` closes `fx` under `refs/gov/leases/run/wake/<wait id>`; a second sweep runs nothing.
  Red when: the request is never applied, or applied twice.
- **AC6** — When `--case attend-<scope>` runs `lifecycle.py attend fx --value confirm-steps` under each
  value of `attendance.scope`, `lifecycle.py attendance --build fx` answers `confirm-steps` for the
  writing session, for another session only under `build` and `repository`, and for another build only
  under `repository`; `unattend` answers `unattended`.
  Red when: an override is read outside its scope, or `attend` writes no override record.
- **AC7** — When `--case supersede-no-by` runs `lifecycle.py supersede fx` with no `--by`, it exits 2
  naming the flag and writes nothing.
  Red when: a supersession is recorded with no successor.
- **AC8** — When `--case witnesses` runs `check_life_witness fx item.life.close` after AC3's
  withdrawal, it answers witnessed, and before it answers not witnessed.
  Red when: the reader answers witnessed with a lease still live.
- **AC9** — When `grep -n "attendance.scope" runtime.md` runs over the help page, it names the
  section, and the page names the six verbs and `flow.wait-ceiling`.
  Red when: any verb, the scope key or the ceiling is absent.

## 7. Gates

`unattended kit gate` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `runtime points registry`

The broad guards `{prefix}/` and `{prefix}/memory-tree/` leave the line by the checker's floor. The
unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/lifecycle_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · each planted case staged against a `lifecycle.py` with its snapshot step and its pause wait removed · none

## 8. Open questions

- **F1 — Where does a lifecycle request live?** (a) An append-only gov ref per build,
  `refs/gov/life/<slug>`; (b) a mailbox message; (c) a record file committed to the build folder.
  (b) needs a kind outside KICK-dKeptSession-5 S3's closed twelve, a parent change, and (c) is
  invisible to the change feed, so a build no lease holds could not be woken by it. Rung 1: the
  layer makes the guarded command's record an event (layer-runtime.md:819-820). RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — How does the owner answer the pause ceiling's item?** (a) By running the verb, which answers
  the open item with its name; (b) by `owner_items.py answer` and a second step that applies it. (b)
  makes the owner act twice for one decision. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a).
  widens: none · relaxes: none
- **F3 — Where does an attendance override live, and which wins?** (a) One append-only ref
  `refs/gov/attendance`, the newest override in force winning; (b) a key written into the policy file.
  (b) is the owner's guarded policy write, a governance carrier, and scopes nothing to a session. Rung
  3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — Does the close's transition write a second terminal snapshot?** S6's follow writes the `card`
  record before `--unlease`, and the transition writer's own follow (TOOL-dPlacedRequest-2 S4) passes
  `--terminal` again at T4 or T5. (a) An ask for dPlacedRequest, target build dPlacedRequest, accept
  line: "`--card --follow --terminal` writes no second `card` record when the newest one already names
  the same terminal state"; (b) S6 skipped and the transition's follow taken as the snapshot, which
  puts it after the leases are closed, against flow-steps' order. Rung 3, the parent left unedited and
  the ask filed once by the main loop. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F5 — Do the `item.life.request` and `item.life.close` stand-in rows leave with this unit?** An
  `item.life.*` tag resolves only through its `[[stand-in]]` row (TOOL-dDeclaredLoop-13 S6), so with
  both rows removed `tools/loop/loop_table.py#check_transition_tables` refuses B19, B20, T4 and T5,
  and an `[[item]]` row for either is refused because `tools/loop/loop_lib.py#PROGRAM_SEGMENTS` holds
  no `life`. (a) Both rows stay, `check_life_witness` lands as their witness reader, and the rows
  leave only when TOOL-dDeclaredLoop-13 S6 admits an `[[item]]` row for the life program, asked of
  dDeclaredLoop as TOOL-dDeclaredLoop-123, filed once by the main loop; (b) this unit widens
  `loop_lib.py` and `loop_table.py` to admit the life program. (b) changes another build's landed
  contract, TOOL-dDeclaredLoop-13 S6 and S8, which (a) leaves alone at no criterion's cost. Rung 3.
  RESOLVED (agent, 2026-12-15, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · §2 S4, S8 · re-grounded on the parents at `d1721ef20` by the cross-check
  record `build/2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck.md`, row 9:
  `flow.wait-ceiling` and `attendance.scope` are read by a `policy.py get` subprocess, never the
  policy kit's in-process `resolve`, and a refused read is stated. Also §2 S3, S5 · §3 Edges · §8 F4
  wording, writer-found, not a record row: B19, T11 and T12 are recorded through `loop_transition.py
  record` by subprocess, never by calling `write_transition`.
- rev-3 · 2026-12-03 · §2 S2, S8 · §3 Edges · §4 Evidence · §10 · S2 states every cell the registry
  requires of the `lifecycle-request` row and how a `header` row joins; S8 names `read_policy_values`
  as the read and puts the override in `read_breakpoints`; catalogue rows cited by name, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-1-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 3, 4.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/lifecycle.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-6 · 2026-12-15 · §2 S3, S5, S9 · §3 Edges · §4 Evidence, The mapping, Files touched · §6 AC4 · §8 F4 labels, F5 · §10 · S9 keeps both `[[stand-in]]` rows with `check_life_witness` as their witness reader, the rows' leaving asked of dDeclaredLoop as TOOL-dDeclaredLoop-123 (F5); S3 names the pause's keepalive witness and its dirty-tree refusal; `run_hold`, `verb_abort` and `verb_resume` cited by symbol; T11 and T12 relabelled T4 and T5, by the brief 2026-12-15-prompt-TOOL-dWellOiledMachine-3-standin-brief.

## 10. Reuse audit

The seams extended are today's three verbs, `run_hold`, `verb_resume` and `verb_abort`
(`tools/unattended/unattended.sh#run_hold`, `#verb_resume`, `#verb_abort`), which the mapping calls; the loop's rows and
writer (TOOL-dDeclaredLoop-3, -13, -15); TOOL-dWellOiledMachine-58's `--quiesce` and `--unlease`, which
already copy and prune the mailbox in the clause's order; TOOL-dWellOiledMachine-18's waits and -48's
owner items; the one ref writer (TOOL-dPlacedRequest-11); and KICK-dKeptSession-17's
`read_breakpoints`, its `attendance` value re-pointed. The probe `python tools/codebase-map/reuse_lookup.py "pause resume
or withdraw a build and close its leases"` ranked `build`, `build_commit` and `build_fixture` by the
stem `build` only; none pauses or closes a build, so no existing seam fits the command itself. Scout
B's row cited the three by line; rev-6 cites each by symbol, since those lines moved.

Recall terms used: `python tools/memory-recall/query.py "how does the owner pause, withdraw or
supersede a build and close its leases" --terms "pause resume withdraw supersede lifecycle request
guarded command tombstone mailbox snapshot attendance override scope"`
