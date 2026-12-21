# TOOL-dWellOiledMachine-43 — the in-flight ledger: a slot per agent at SubagentStart and SubagentStop, Workflow reservations converted by run, a sweep keyed to the session's liveness, and its split fallback

**Status:** CLOSED · rev-9 · 2026-12-14 · node a · Tier-2 · base 0689e7fa · streams tooling · order 36 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0321@f02a952d whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-56 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-43-deviation-431.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-43-deviation-431.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-43-deviation-432.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-43-deviation-432.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-43-deviation-433.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-43-deviation-433.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-43-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-43-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1454.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1454.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1455.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1455.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1456.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1456.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1457.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1457.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1458.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-43-deviation-1458.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.md) | journal | TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-43-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-43-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-43-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-43-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-43-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-43-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-43-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-43-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-43-rev9-brief.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-43-rev9-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Until an in-flight ledger arms, `runtime.agents-in-flight` binds direct spawns and each Workflow run
separately, so one session holds the limit in direct agents plus the limit per Workflow run, and a
direct spawn over it is refused with "Do not retry" rather than queued (gap-rt-35, gap-rt-36). The
harness's two concurrency settings (`tools/policy/policy.py#SETTINGS_VARS`) and TOOL-dWellOiledMachine-9's
ledger, holding the supervisor's act reservations alone, are the only in-flight counters today (agent-cap's claim window retired with TOOL-dGroundRules-10, so gap-rt-05's 45-minute window no longer
exists at this base). This unit adds the hook pack that bounds the session's total: a direct or
Workflow spawn admitted only while agents in flight and reservations stay under the limit, a Workflow
call reserving its harness's declared cap, each agent's SubagentStart claim converting one slot of its
run's reservation, release at SubagentStop and at the run's saved result, and a sweep keyed to the
session's liveness. It arms only on the spike's four SubagentStop facts, and otherwise splits the limit
(night pass two `[p7-agent-cap]`; layer-runtime `[supervise]`, "Agents in flight").

## 2. Scope (IN)

- **S1** — The arming. `derive_inflight_mode(root)` in the new `tools/runtime/inflight.py` reads the
  rows `subagent-stop`, `subagent-stop-owner-stopped`, `subagent-stop-stalled` and
  `subagent-stop-killed` of `tools/runtime/harnesses/claude-code.toml`, written by
  TOOL-dWellOiledMachine-1 S5, through `read_capability` (TOOL-dWellOiledMachine-14 S3): all four
  `yes` is `ledger`, any other value `split`. `python inflight.py mode --write` writes the answer as
  the one line of the tracked `tools/runtime/inflight.mode`, and `mode --check` exits 1 when the file
  and a fresh derivation differ, so the mode is derived and checked both ways. Observed by AC1.
- **S2** — Admission, both modes. The pack `tools/runtime/inflight-admit.fragment.json`, name
  `inflight-admit` (I9:
  `PreToolUse`, matcher `Agent|Workflow`, class `refuse`, failure `open`, `budget-ms` 600000, key
  `runtime.agents-in-flight`) runs `inflight.py admit` through `pyrun.sh` (TOOL-dWellOiledMachine-8
  S3). It carries a `refusal` list of one row (TOOL-dWellOiledMachine-31 S1), since
  `tools/settings-merge.py#check_refusal_fields`, called by `load_fragment`, refuses a `refuse`
  fragment without a non-empty list: rule `held-past-hold`, actor `driver`, remedy "the admission
  queue takes the call over and re-asks once a slot frees", the deny S3 answers past its hold. An `Agent` call asks `add_reservation` (TOOL-dWellOiledMachine-9 S3) for one slot, run
  `call:<tool_use_id>`; a `Workflow` call asks for its harness's declared cap, the largest stage `cap`
  of the workflows whose harness is its `scriptPath`, since a stage's `cap` is the most of its agents
  in flight at once and its `fan` the most it spawns in one call (TOOL-dBoundRoles-22 §4 "The row").
  The stage rows are read only through the roles kit's `load_workflows` (TOOL-dBoundRoles-22 S2), a
  row's `fan` and `cap` are `tools/roles/roles_lib.py#derive_stage_rows`' answer, its kind's default
  applied where the row declares none, and the roles kit's verbs read the composed workflows through
  `tools/roles/handoff.py#load_composition`. `tools/roles/handoff.py#print_harness_args`
  prints `{key: role}` alone, so the read is §8 F3's verb, `handoff.py stage-rows <harness>`, built by
  TOOL-dWellOiledMachine-975 (`tools/roles/handoff.py#print_stage_rows`), run as a bounded subprocess through the inline `resolve_kit_dir`. In an act session whose act
  already holds a supervisor reservation, `set_reservation_run` re-keys that reservation to the call
  instead of reserving twice. Each slot's `owner` is `session:<session id>`. Observed by AC2, AC5, AC9.
- **S3** — The hold. A reservation refused by `SlotsShort`, or in `split` mode a `Workflow` call while
  the session's previous run has no saved result (S7), is held inside the entry: `run_spawn_hold`
  re-asks every 2 s and admits the call when it fits, for at most the `hook-hold-seconds` row
  (TOOL-dWellOiledMachine-1 S5) less 10 s, never a silent denial and never a start over the limit.
  Past that bound it answers `deny` with I24's notice
  `admission — waiting · <i> in flight · <r> reserved · limit <k>` and the hold it outlived; that answer is the place TOOL-dWellOiledMachine-45's
  queue takes over. The deny is exit 2 with that text on stderr, its last line
  `rule — held-past-hold`, the channel `dispatch.js#resolveRefusal` reads; the dispatcher swaps that
  line for `refusal — inflight-admit · rule held-past-hold · actor driver · remedy <remedy>`
  (`tools/runtime/dispatch.js#renderRefusalLine`). Observed by AC3, AC4.
- **S4** — The run joined. `tools/runtime/inflight-launched.fragment.json` (`PostToolUse`, matcher
  `Workflow`, class `record`, failure `open`) runs `inflight.py launched`, which re-keys the call's
  reservation from `call:<tool_use_id>` to `run:<run id>`, the run id the tool's response names.
  Observed by AC5.
- **S5** — The claim at SubagentStart, `ledger` mode. `tools/runtime/inflight-start.fragment.json`
  (`SubagentStart`, class `record`, failure `open`) runs `inflight.py start`: `add_agent_slot`
  converts one unconverted slot of the agent's run's reservation by writing its `agent` id, so the
  agent is counted once. The run is the directory the agent's transcript sits in under
  `subagents/workflows/`, read from the payload where it names the path, else from the session's run
  journals' `started` line naming `agent_id`, read over the runs S7's `handoff.py run-state` lists
  (TOOL-dWellOiledMachine-982) through `handoff.py agents --run <run-id> --session <file> --json`
  (TOOL-dWellOiledMachine-975, the verb TOOL-dWellOiledMachine-30 §8 F3 asked for), each by subprocess,
  since the parser `tools/roles/handoff.py#load_run_journal` is a sibling kit's function; a
  direct agent converts its `Agent` call's slot, matched by `agent_type`; an agent matched to no
  reservation claims a fresh slot at the first free index, past the limit if it must, since a
  SubagentStart cannot refuse a start. Observed by AC3, AC5.
- **S6** — The release at SubagentStop, `ledger` mode. `tools/runtime/inflight-stop.fragment.json`
  (`SubagentStop`, class `record`, failure `open`, printing nothing) runs `inflight.py stop`:
  `remove_agent_slot` clears a direct or fresh slot, and returns a converted slot to its reservation by
  writing `agent` back to `-`, since a run may start more agents. Observed by AC5.
- **S7** — Released at the run's saved result. A run's saved result is the task notification its
  `Workflow` call receives in the session's transcript. `read_saved_result(transcript, run_id)` runs
  §8 F4's verb, `handoff.py run-state --session <transcript> --from <byte>`, built by
  TOOL-dWellOiledMachine-982, by subprocess from a byte cursor kept per session in the ledger: each
  line `{"id", "notified", "run", "status"}` is one `Workflow` call, a run whose line holds
  `"notified":true` has its result saved, and the last line `{"offset": <n>}` is the session's next
  cursor. A call before the cursor whose notification lands past it still prints, and a call printed
  twice is absorbed, since release is by run id (spec 982 §4 "The cursor"). The parsers
  `tools/roles/handoff.py#load_session_calls` and `tools/roles/handoff.py#NOTIFICATION_RE` stay a
  sibling kit's. Every pack run clears, nonce-guarded, the
  reservation of each run of its session whose result is saved. Observed by AC4, AC5.
- **S8** — The sweep keyed to the session's liveness, in place of a claim's expiry. Slots this unit
  writes carry the `ttl` §8 F7 settles, since `tools/runtime/slots.py#check_slot_stale` judges a
  `ttl` 0 slot stale at once.
  `derive_harness_pid` walks the hook's ancestors, read through `scope.py --self-chain`, the process-monitor verb
  this unit adds (§8 F5), by subprocess, since `tools/process-monitor/census.py#scan_processes` and
  `tools/process-monitor/scope.py#build_self_chain` are a sibling kit's functions, to the first harness binary and caches its
  pid and image once per session under the ledger's `sessions/`; `remove_dead_session_slots`, run at
  most once a minute by any pack, clears every slot of a session whose cached pid no longer runs that
  image. Observed by AC6.
- **S9** — The split, when S1 answers `split`. The limit `L` divides as `ceil(L / 2)` for direct
  spawns and `L - ceil(L / 2)` for one live Workflow run per session. `tools/policy/policy.py#render_settings` and
  `tools/policy/policy.py#cmd_settings` (TOOL-dGroundRules-10) render
  `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` as the first and `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`
  as the second when `inflight.mode` reads `split`, found through `resolve_kit_dir` as the policy kit
  already reaches the runtime kit (TOOL-dWellOiledMachine-1 S7), and as `L` each when it reads
  `ledger` or no runtime kit resolves. The settings check of the spawn guard, rule 7,
  `tools/roles/spawn-guard.js#checkSettingsInForce` (TOOL-dBoundRoles-25 S2), compares against
  `policy.py settings --check`'s answer rather than bounding both by `L`. S2's admission counts direct slots against the first half
  and S3 holds the second Workflow call. Observed by AC7.
- **S10** — `python inflight.py status` prints
  `inflight — <mode> · <i> in flight · <r> reserved · limit <k>` and one line per session; `help/runtime.md` gains the ledger, the arming, the hold, the
  sweep and the split. Observed by AC8.

## 3. Non-goals (OUT)

- The admission queue past the hook's hold, FIFO and never refusing: TOOL-dWellOiledMachine-45.
- The supervisor's reservations for act sessions and the ledger's grammar: TOOL-dWellOiledMachine-9.
- Node-wide and pool scopes and the node ledgers: TOOL-dWellOiledMachine-53.
- The count of `agent()` calls inside a run between journal lines, and an adopter with no roles file:
  the harness's own per-run setting bounds both (night pass two, Left open).
- Measuring the four SubagentStop facts: TOOL-dWellOiledMachine-1's spike, re-measured by
  TOOL-dWellOiledMachine-36.
- A `remedy-call` on S2's `refusal` row: its actor is `driver`, and TOOL-dWellOiledMachine-49 S7
  requires the field only on a `self` row.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-1` — `hook-hold-seconds` and the four `subagent-stop` rows the ledger arms on
- **consumes-from** `TOOL-dWellOiledMachine-14` — `[[capability]]`, the four rows read through `read_capability`
- **consumes-from** `TOOL-dWellOiledMachine-10` — `dispatch.js`, on which the four packs register at `PreToolUse`, `PostToolUse`, `SubagentStart` and `SubagentStop`
- **consumes-from** `TOOL-dWellOiledMachine-9` — `slots.py`, the ledger whose slots the packs reserve, convert, return and clear
- **consumes-from** `TOOL-dWellOiledMachine-8` — `pyrun.sh`, through which every pack runs `inflight.py`
- **consumes-from** `TOOL-dWellOiledMachine-982` — `handoff.py run-state`, which S5 and S7 run as bounded subprocesses for a session's `Workflow` runs and their saved results
- **hands-off** `TOOL-dWellOiledMachine-45` — `admit`, which takes a held call past the hook's hold where S3 now answers with the admission notice, and `derive_inflight_mode`, whose mode decides the room `admit` asks for
- **consumes-from** external — TOOL-dBoundRoles-22's stage `cap`, through §8 F3's verb; TOOL-dBoundRoles-25's spawn guard and its settings rule; TOOL-dGroundRules-10's settings render
- **hands-off** `TOOL-dWellOiledMachine-79` — `inflight.py admit` and its hold (finding 70), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- The limit is rendered into `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` and
  `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` (`tools/policy/policy.py#SETTINGS_VARS`),
  `tools/policy/policy.py#render_settings` setting both to `n`, and the spawn guard's rule 7 refuses
  a call while either is absent or above the limit in a settings layer it reads
  (`tools/roles/spawn-guard.js#checkSettingsInForce`); `tools/hooks/agent-cap.js` is gone.
- SubagentStart and SubagentStop each reach the dispatcher's one entry
  (`.claude/settings.json@c82b06d3:73-108`, TOOL-dWellOiledMachine-10), their packs today
  `tools/hooks/scratch-guard-subagent.fragment.json` and `tools/runtime/returns.fragment.json`, so
  gap-rt-07's unwired stop is closed; a SubagentStart payload carries `agent_id` and `agent_type`
  (`tools/hooks/scratch-guard.test.sh@f2a4351c:1193`).
- A Workflow run journals `launched`, `started` and `result` lines and no run-level end
  (`journal.jsonl` of runs `wf_7c0507f0-43d` and `wf_82c1695c-11d` on this node, read 2026-10-26), so
  a run's end is read from its call's task notification, as
  `tools/roles/handoff.py#print_agent_lines` reads it.
- Night pass two measured 466 Workflow and 89 direct SubagentStart events in one session, and left
  open whether SubagentStop fires for a killed, stopped or stalled agent.
- `load_fragment` calls `check_refusal_fields`, which refuses a `refuse` fragment whose `refusal` is
  absent or empty (`tools/settings-merge.py#check_refusal_fields`), and `resolveRefusal` reads a
  refusal's rule from the last line of its stderr or JSON `reason`, a deny naming no declared rule
  being a failed pack (`tools/runtime/dispatch.js#resolveRefusal`).

### The two modes

| | `ledger` | `split` |
|---|---|---|
| direct spawn | admitted while total + 1 ≤ `L` | admitted while direct ≤ `ceil(L/2)` - 1 |
| Workflow call | admitted while total + cap ≤ `L` | one live run per session, held while the last has no saved result |
| harness settings | `L` and `L` | `ceil(L/2)` and `L - ceil(L/2)` |
| agent slot | claimed at start, returned at stop | none: the harness's per-run setting bounds the run |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `inflight.py` with `admit`, `launched`, `start`, `stop`, `mode`, `status`, `--fixture` | runtime kit file | none |
| `derive_inflight_mode`, `derive_harness_pid`, `read_saved_result` | Python functions | `derive`, `read`, OK |
| `run_spawn_hold`, `add_agent_slot`, `remove_agent_slot`, `set_reservation_run`, `remove_dead_session_slots` | Python functions | `run`, `add`, `remove`, `set`, OK |
| `inflight.mode` | tracked one-line file | none |
| `--self-chain` | `scope.py` CLI mode | none |
| four `inflight-*.fragment.json` | hook packs | none |
| `held-past-hold` | refusal rule | none |

### Files touched (estimate)

- `tools/runtime/inflight.py`, `tools/runtime/inflight.mode`, `tools/runtime/inflight-admit.fragment.json`,
  `tools/runtime/inflight-launched.fragment.json`, `tools/runtime/inflight-start.fragment.json`,
  `tools/runtime/inflight-stop.fragment.json` (new)
- `tools/runtime/slots.py`: `add_agent_slot`, `remove_agent_slot`, `set_reservation_run`
- `tools/policy/policy.py`: the split render
- `tools/roles/spawn-guard.js`: rule 7 compares against the render's own check
- `tools/runtime/kit.toml`
- `tools/process-monitor/scope.py`: the `--self-chain` verb over `build_self_chain` (§8 F5)
- `help/runtime.md`

`.claude/settings.json` is not declared: it is the regenerated render of `policy.py settings --write`
and the settings merge, never edited by hand.

### Alternatives rejected

- **A claim's expiry, as agent-cap's 45-minute window had.** It admitted five more agents while the
  first five ran and refused a sixth over five idle claims (night pass two `[p7-agent-cap]`).
- **The split enforced by admission alone, settings left at `L`.** A Workflow run's agents are bounded
  only by the harness's per-run setting, so a five-lens review would run five agents beside
  `ceil(L/2)` direct ones.

## 5. Production-readiness checklist

- security — no new write surface beyond the node-local ledger; a held call never starts over the
  limit, and a call outliving the hold is denied with its reason, never run.
- perf / scale — one bash and one Python start per spawn and per agent start and stop, plus the
  verbs' subprocesses of §8 F3 and F4; the census for the sweep at most once a minute; the hold polls
  every 2 s.
- error / empty / loading states — an unreadable capability row arms `split`; an unknown run claims a
  fresh slot, so the total is never undercounted.
- observability — `inflight.py status`, the held call's notice with the dispatcher's
  `refusal — inflight-admit · rule held-past-hold · actor driver` line, and the mode line.
- risks — an agent mis-matched to another run's reservation returns its slot when that run's result
  arrives, so the total can read low until the agent stops; a direct slot whose stop never fires in
  `split` mode is held until the sweep, which under-admits and never over-admits.
- testing — the fixture cases of §6 and the arms of §7.
- migration — none: the mode file is written once from the landed rows; a node with no runtime kit
  renders the settings as today.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

The fixture is `python inflight.py --fixture --plant <case>`: a scratch repository under `%TEMP%` with
a short name whose policy file sets `runtime.agents-in-flight`, a stub capability table, a session
directory with run journals and a transcript, and hook payloads piped through each pack.

- **AC1** — When `--plant mode` sets all four rows `yes`, `inflight.py mode` prints `ledger`; with
  `subagent-stop-killed` `unmeasured` it prints `split`; and `mode --check` exits 1 over a mode file
  that disagrees with the rows.
  Red when: the ledger arms on an unmeasured row.
- **AC2** — When `--plant six` sets the limit to 6 with a three-agent Workflow running and admits one
  direct spawn, the spawn is admitted at once and `inflight.py status` prints `4 in flight`, in both
  modes.
  Red when: the direct spawn is held or refused.
- **AC3** — When `--plant total` with three Workflow agents in flight sends six direct spawns at a limit
  of 6, three are admitted and the fourth is held, and the session's total never passes 6; with the
  admission pack unwired the same plant reaches 9.
  Red when: the total passes the limit with the pack wired, or the unwired plant does not, which would
  make the case vacuous.
- **AC4** — When `--plant second-run` in `split` mode sends a second `Workflow` call while the first
  run has no saved result, the call is held, and once the plant appends the first run's task
  notification it is admitted within one poll; with `hook-hold-seconds` planted at 20 and no
  notification, it is denied after 10 s with the `admission — waiting` notice, exit 2, the deny's
  last line `rule — held-past-hold`.
  Red when: the second call is refused while the hold lasts, starts beside a live run, or is denied
  past the hold with no rule line.
- **AC5** — When `--plant convert` reserves a Workflow call of cap 3, re-keys it at `PostToolUse` and
  starts three of its agents, `status` reads `3 in flight · 0 reserved`, never 6; stopping one reads
  `2 in flight · 1 reserved`; appending the run's notification reads `0 in flight · 0 reserved`.
  Red when: an agent is counted twice, or the reservation outlives its run's result.
- **AC6** — When `--plant dead-session` caches a session's harness pid that no longer runs, the next
  pack run clears that session's slots and keeps a live session's.
  Red when: a dead session's slots stay, or a live one's are cleared.
- **AC7** — When `--plant split-render` at a limit of 6 then 5 runs
  `python tools/policy/policy.py settings --check` over a scratch settings file, `split` expects `3` and `3`, then `3` and `2`, and
  `ledger` expects `6` and `6`; with the runtime kit absent it expects the limit twice.
  Red when: the split mode renders the limit twice.
- **AC8** — When `grep -n "inflight\|hook-hold-seconds" runtime.md` runs over the help page, both are
  named.
  Red when: the page omits either.
- **AC9** — When `python tools/settings-merge.py --resolve-pack` runs over S2's
  `inflight-admit.fragment.json`, it exits 0 and prints the one line `refusal.held-past-hold=driver · the admission queue takes
  the call over and re-asks once a slot frees`.
  Red when: the pack is refused at registration for a missing or empty `refusal` list.

## 7. Gates

`policy fixtures` · `check-wiring self-test` · `settings-merge selftest` · `lexicon naming predicates` · `memory hygiene` · `spawn-guard self-test` · `process-monitor census selftest` · `measure-legs selftest` · `runtime selftest` · `runtime points registry`

The broad guard `{prefix}/` leaves the line by the checker's floor; the bar at the close runs it.
S2's `refusal` row is read by `load_fragment` at every render and by
`tools/check-wiring.sh#read_fragment_keys`, the checker's one fragment reader, through
`settings-merge.py --resolve-pack`; `settings-merge selftest` and `check-wiring self-test` carry those
two readers, so the line names both.

New arm: tools/runtime/inflight.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · each plant staged against an unwired admission pack, a start that claims fresh slots only, a sweep keyed to a claim's expiry, and an admit whose deny past the hold carries no rule line · none
New arm: tools/policy/check_policy.py · covers AC7 · the split plant staged against today's render, which writes the limit twice · none

## 8. Open questions

- **F1 — How is a Workflow run's budget held in `split` mode?** (a) The harness's per-run setting
  rendered as `L - ceil(L/2)`, the direct setting as `ceil(L/2)`, with the policy kit's render and the
  spawn guard's settings rule reading the mode; (b) admission alone, the settings left at `L`. (b)
  lets one run hold `L` agents beside `ceil(L/2)` direct ones, failing the clause's split. Rung 3, the
  only option meeting AC3 and AC7; the cross-kit read is the optional sibling read the policy kit
  already makes for the spike's launcher. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — What happens to a call that outlives the hook's hold before TOOL-dWellOiledMachine-45 lands?**
  (a) A deny carrying I24's notice and the hold it outlived, the spot 45's queue replaces; (b) hold
  past the measured bound, where the spike records what the harness does to a timed-out hold. (b) is
  undefined behaviour by the spike's own row, `hook-hold-timeout`. Rung 3. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — Through which surface does the runtime kit read a harness's stage rows?** The stage rows are
  read only by `load_workflows` in `tools/roles/roles_lib.py` (TOOL-dBoundRoles-22 S2), and
  `handoff.py harness-args` prints the `{key: role}` map alone (`tools/roles/handoff.py#print_harness_args`).
  Options: (a) an ask to dBoundRoles for `handoff.py stage-rows <harness>`, keyed as `harness-args`
  is, printing one line of sorted JSON `{workflow: {"driver": d, "stage": s, "keys": {key: {"role": r,
  "fan": n, "cap": n}}}}` over the
  stage rows of the workflows whose harness is that script (TOOL-dBoundRoles-22 S1, §4 "The row") and exiting 1 as
  `harness-args` does for none, run by S2 as a bounded subprocess, S2 reserving the largest `cap`; (b) a declared `requires_if` row on `tools/runtime/kit.toml` naming `roles`, S2
  importing `load_workflows` in process, a declaration `govkit selfcheck` grades and that installs
  nothing (`tools/memory-tree/kit.toml@adff4ed2:8`); (c) reserve the limit `L` for every `Workflow` call until
  a verb exists. (c) serialises every Workflow run behind any direct spawn; (b) makes the runtime kit
  the in-process consumer of a reader the parent keeps single (TOOL-dBoundRoles-22 S2). (a) is one
  verb over the function that already returns the rows, the shape TOOL-dBoundRoles-3 F5 recommends for
  the same gap; its cost is a wait, since AC2, AC3 and AC5 cannot pass until it lands.
  Recommendation (a). RESOLVED (owner, 2026-10-29): (a) the `handoff.py stage-rows` verb, asked of
  dBoundRoles, widened to print each workflow entry's `driver` and `stage`. The build run files it in
  the owning build's `BACKLOG.md`: "TOOL-dBoundRoles-22: `handoff.py stage-rows <harness>` prints
  each workflow's `driver`, `stage` and stage keys with their `role`, `fan` and `cap` as one line of
  sorted JSON, keyed by harness as `harness-args` is". This fork owns the stage-row read for the
  build: TOOL-dWellOiledMachine-1 S2, -7 S1 and S6, -9 S5, -19 S3, -45 S3 and -54 S2 read the same
  verb, -54 S2 filtering the entries' roles by their `driver` and `stage`. widens: none · relaxes:
  none
- **F4 — Through which surface does `inflight.py` read a session's Workflow runs and task
  notifications?** The parsers are `tools/roles/handoff.py#load_run_journal`,
  `tools/roles/handoff.py#load_session_calls` and `tools/roles/handoff.py#NOTIFICATION_RE`; the one
  verb over them, `handoff.py agents`, prints the governing doc's `agent` lines and needs its
  micro-format fence (`tools/roles/handoff.py#print_agent_lines`). A run's started agents are TOOL-dWellOiledMachine-30 §8 F3's ask, which this fork
  does not repeat. Options: (a) an ask to dBoundRoles for `handoff.py run-state --session <file>
  [--from <byte>]`, printing as JSON lines each `Workflow` call's run id and notification status and
  the byte offset read to, run by S5 and S7 as a bounded subprocess;
  (b) a declared `requires_if` row on `tools/runtime/kit.toml` naming `roles`, importing the three in
  process, as F3 (b); (c) the runtime kit parses the harness's journal and transcript itself, a second
  parser beside the roles kit's (charter `[reuse]`). (a) keeps one parser and one seam; its cost is a
  Python start per pack run. Recommendation (a). RESOLVED (owner, 2026-10-29): (a) the `handoff.py
  run-state` verb, asked of dBoundRoles; the build run files in the owning build's `BACKLOG.md` the ask "the
  roles kit: `handoff.py run-state` prints a session's Workflow runs and their notification status
  from a byte offset". widens: none · relaxes: none
  Filed as TOOL-dBoundRoles-114 (2026-12-14) and built by TOOL-dWellOiledMachine-982, adopted under
  `doc.build-method#m10-if-the-run-is-unattended`, which closes it; S5 and S7 read the verb it builds.
- **F5 — Through which surface does `derive_harness_pid` read the hook's ancestors?** `census.py
  --print` prints the rows (`tools/process-monitor/census.py#main`) and no verb prints the self
  chain, whose walk translates MSYS parents through `tools/process-monitor/scope.py#build_edges`
  (`tools/process-monitor/scope.py#build_self_chain`).
  Options: (a) this unit adds `python scope.py --self-chain` to process-monitor, printing the calling
  process's chain over `build_self_chain`, one `<winpid>` TAB `<command>` line per ancestor, which
  `derive_harness_pid` runs by subprocess, the verb's own chain passing through `inflight.py` to the
  harness; (b) a declared `requires_if` row naming `process-monitor`, importing both in process;
  (c) `census.py --print` and a walk carried in the runtime kit, a copy of `build_edges`. No parent
  build owns process-monitor, so (a) edits that kit's own CLI and adds no import. Recommendation (a).
  RESOLVED (owner, 2026-10-29): (a) this unit adds `scope.py --self-chain`,
  `tools/process-monitor/scope.py` joining Files touched. widens: none · relaxes: none
- **F6 — F3's resolution asks for each workflow entry's `stage`, which the parent no longer carries:
  what does the asked verb print in its place?** F3's pick, the `handoff.py stage-rows` verb, is not
  re-opened. As built, a workflow entry carries no `stage`: `tools/roles/workflows.toml`'s header says
  R6 "refuses a `stage` or a `step` key here as unknown", the build order living in the loop kit's
  definition and read by `tools/roles/roles_lib.py#read_workflow_order` (`{workflow name: order}`, 0
  for an any-time one). The verb's `fan` and `cap` are `derive_stage_rows`' over the composed workflows
  `load_composition` reads. Options: (a) drop `stage` from the asked verb's output, the entry's
  `driver` and stage keys kept, and TOOL-dWellOiledMachine-54 S2 filter by `driver` alone; (b) print
  `read_workflow_order`'s value under its own name, `order`, beside `driver`; (c) TOOL-dWellOiledMachine-54
  read the order from the loop kit itself. (b) keeps -54's filter one read and names the field for
  what it is. Recommendation: (b), the asked line restated as each workflow's `driver`, `order` and
  stage keys with their `role`, `fan` and `cap`. RESOLVED (agent, 2026-12-04, delegated): (b), rung 3,
  no option fails this spec's criteria, gates or non-goals and none needs a surface F3's owner pick
  does not already ask for; (b) is the most feature-rich, since it keeps TOOL-dWellOiledMachine-54 S2's
  "at or after `build`'s" filter one read of the one verb F3 makes this build's stage-row read, where
  (a) drops that filter's place and (c) adds a second consumer of the loop definition; the ask the build
  run files reads "TOOL-dBoundRoles-22: `handoff.py stage-rows <harness>` prints each workflow's
  `driver`, its `order` from `read_workflow_order` and its stage keys with their `role`, `fan` and `cap`
  as one line of sorted JSON, keyed by harness as `harness-args` is". widens: none · relaxes: none
- **F7 — What `ttl` do this unit's slots carry, since TOOL-dWellOiledMachine-9's reaper judges `ttl` 0
  stale at once?** Rev-8 took `ttl` 0 as never judged; as built, `tools/runtime/slots.py#check_slot_stale`
  judges any slot whose `heartbeat` is older than its digit `ttl`, `tools/runtime/slots.py#write_slot_claim`
  writes `int(ttl)`, and the supervisor reaps before each act launch
  (`tools/runtime/supervise.py@8811f6b1:556`), so a `ttl` 0 slot is cleared at the next launch.
  Options: (a) a `ttl` past any session's length, a named constant beside `remove_dead_session_slots`,
  leaving the slot to S8's sweep; (b) a new unit making `ttl` 0 read as never stale, since
  TOOL-dWellOiledMachine-9 is CLOSED; (c) a heartbeat refreshed at every pack run, under which a quiet
  session's slots are still reaped. (a) changes no CLOSED unit and keeps S8's one sweep.
  Recommendation (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), by M3's rungs. (c) reaps a quiet session's slots before its
  run's saved result is in, so it fails S7's release at the saved result (veto 1); (b) survives the vetoes
  but leaves a new unit open against CLOSED TOOL-dWellOiledMachine-9; (a) adds one named constant in
  `slots.py`, a file this build owns, trips neither veto 2 nor veto 3, and leaves no follow-up, so it is
  the most feature-rich survivor. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-66, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-28 · §1 · S2 · S5 · S7 · S8 · §3 · §4 · §5 · AC5 · §8 F3, F4, F5 · §10 · re-grounded
  on the cross-check record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 103,
  104 and 106: a Workflow call reserves the largest stage `cap`, not `fan`; the stage rows, the run
  journal, the task notifications and the self chain are read through verbs by subprocess, each an
  open fork, since a kit imports no sibling kit. Fork dedupe: §2 S5 · §8 F3, F4 moved; F3 owns the
  stage-row read for the build, its verb widened to `handoff.py stage-rows` printing each stage's
  `role`, `fan` and `cap`, and F4 narrows to the runs and notifications, citing
  TOOL-dWellOiledMachine-30 §8 F3 for the started agents.
- rev-4 · 2026-10-29 · §8 F3, F4 and F5 RESOLVED (owner) to (a) each, as each recommends, F3 widened: `handoff.py stage-rows` also prints each workflow entry's `driver` and `stage`, which TOOL-dWellOiledMachine-54 S2 filters by. S2, S7, S8, §4 Inventory and Files touched moved: S2 and S7 name the asked verbs, S8 the added `scope.py --self-chain`, which joins Inventory and Files touched. Source: the owner-forks brief `2026-10-29-prompt-TOOL-dWellOiledMachine-26-1-spec-writer`.
- rev-5 · 2026-12-03 · S2, §7, §8 F3, F6 · S2 and F3 cite TOOL-dBoundRoles-22 by section and the roles kit by symbol, and S2 states that `fan` and `cap` are `derive_stage_rows`' over the composed workflows; F6 opens what replaces the `stage` F3's verb was to print, since a workflow entry carries none; §7 gains `spawn-guard self-test`, `process-monitor census selftest` and `measure-legs selftest`, whose guards `tools/roles/spawn-guard.js` and `tools/process-monitor/scope.py` trip, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief and the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 51.
- rev-6 · 2026-12-04 · §8 F6 · F6 resolved (agent, delegated) to (b), the asked verb printing each workflow's `order` from `read_workflow_order` in place of `stage`, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief.
- rev-7 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-8 · 2026-12-13 · §2 S2, S3 · §3 Non-goals, Edges · §4 Evidence, Inventory · §5 · AC4, AC9 ·
  §7 · §10 · absorbs TOOL-dWellOiledMachine-66's admission half, that unit now WONTDO with
  TOOL-dWellOiledMachine-7 as its successor. Unit 31's `check_refusal_fields`, called by
  `load_fragment`, refuses a `refuse` fragment without `refusal` rows, so rev-7's S2 pack could not
  register and leave its row to unit 66 at order 37; unit 7's builder met the same refusal on its own
  packs. S2's pack now carries 66 S3's one row, `held-past-hold`, actor `driver`; S3's deny past the
  hold is exit 2 on stderr ending `rule — held-past-hold`; AC4 folds in 66's AC3 and AC9 its AC1
  for this pack. The `hands-off` edge to 66 is dropped and none replaces it, since the row's actor is
  `driver` and no `self` row results. §7 gains `settings-merge selftest`, and
  `runtime points registry`, which `tools/runtime/inflight.py` trips. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-7-rev8-brief and unit 7's builder's run wf_2a3080b8-cbd.
- rev-9 · 2026-12-14 · §1 · §2 S2, S5, S7, S8, S9 · §3 Edges · §4 Evidence, Files touched · §8 F3, F4,
  F5, F7 · §10 · S5 and S7 read a session's runs and saved results through `handoff.py run-state`, built
  by TOOL-dWellOiledMachine-982, a `consumes-from` edge; S2's `stage-rows` and S5's `agents --json`
  name TOOL-dWellOiledMachine-975, CLOSED, which declares no mirror, so no edge; F4 notes the ask filed as TOOL-dBoundRoles-114. Stale
  citations re-pointed to `path#symbol` or a pinned blob: `SETTINGS_VARS`, `render_settings`,
  `cmd_settings`, `build_self_chain`, `build_edges`, `scan_processes`, census's `main`,
  `NOTIFICATION_RE`, `load_session_calls`, `load_run_journal`, `print_agent_lines`, the memory-tree
  `kit.toml` row, the scratch-guard payload, PLAY-dOrderedCharter-7's sibling-import line, and rule 7, now `checkSettingsInForce` in the spawn guard,
  `agent-cap.js` being gone. Stale claims corrected: SubagentStart and SubagentStop both reach the
  dispatcher, `stage-rows` prints `cap`, and `ttl` 0 is reaped at once, which opens F7.
  `.claude/settings.json` leaves Files touched as the regenerated render. By the brief
  2026-12-14-prompt-TOOL-dWellOiledMachine-43-rev9-brief and unit 43's builder's run wf_9d86d316-066.

## 10. Reuse audit

The seams extended: TOOL-dWellOiledMachine-9's slot ledger, its grammar the run-gates turnstile's;
TOOL-dGroundRules-10's settings render (`tools/policy/policy.py#render_settings`,
`tools/policy/policy.py#cmd_settings`), given the split; the spawn
guard's settings rule, compared against that render; the platform's run journal and the session's
task notifications, parsed by `tools/roles/handoff.py#load_run_journal` and
`tools/roles/handoff.py#load_session_calls` and reached through §8 F4's verb, which
TOOL-dWellOiledMachine-982 builds; and process-monitor's census for a session's liveness
(`tools/process-monitor/census.py#scan_processes`, `tools/process-monitor/scope.py#build_self_chain`),
reached through §8 F5's verb. A kit
imports no sibling kit (TOOL-dGroundRules-1 §4;
`memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-7.md@41f4c75b:202-203`), so each is a
subprocess.
Scout A's correction holds: GR:270 and GR:301 describe agent-cap's claim window, which is gone at this
base, and this spec cites the render instead. The probe `python tools/codebase-map/reuse_lookup.py
"claim a slot at SubagentStart and release it at SubagentStop"` ranked `claims`, `derive_run_starts`,
`write_claim` and `check_claim_push_lock_stale`; each is a run-claim or map-claim reader, none an
agent slot. S2's `refusal` row extends TOOL-dWellOiledMachine-31's contract and its registration
check (`tools/settings-merge.py#check_refusal_fields`), and S3's rule line the dispatcher's
`tools/runtime/dispatch.js#resolveRefusal`; the probe `python tools/codebase-map/reuse_lookup.py
"declare refusal rows for a refuse class hook pack"`, run for TOOL-dWellOiledMachine-66, ranked name
stems only, none a pack's refusal list.

Recall terms used: `python tools/memory-recall/query.py "how does the in-flight ledger count agents
across direct and Workflow spawns" --terms "in-flight ledger SubagentStart SubagentStop agent_id
reservation convert sweep split fallback agents-in-flight"`
