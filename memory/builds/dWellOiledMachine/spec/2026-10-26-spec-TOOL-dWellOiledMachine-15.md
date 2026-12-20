# TOOL-dWellOiledMachine-15 — the node registry's runtime facts, the clock offset measured at each beat and correcting a holder's stamp where a lease's expiry is judged

**Status:** CLOSED · rev-5 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 9 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0293@8132ebad whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-61 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-28-build-TOOL-dWellOiledMachine-15-deviation-151.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-15-deviation-151.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-15-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-15-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-15-red-fix-17.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-15-red-fix-17.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1327.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1327.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1328.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1328.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1329.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-15-deviation-1329.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-15-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-15-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-15-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-15-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-15-built-base-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-15-built-base-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

A node's runtime facts go unrecorded: node d's clock runs 8 to 13 seconds slow and its `autocrlf`
differs from CI's, and nothing writes either down (gap-rt-08, gap-register:273); the registry that
exists holds free text (gap-tool-18, :249). A lease's expiry was judged by the reader's raw clock
against the writer's stamp; TOOL-dPlacedRequest-17 replaced that with an observer rule, the first
sighting of the renewing beat (`tools/unattended/unattended.sh#read_claims`), and leaves the second
rule of v2:1160 to this build: the holder's
stamp on its last renewing beat corrected by the clock offset its supervisor measures against the
remote host's time. This unit records the node's runtime facts at its home, measures the offset at
each beat through the host adapter, publishes it in the beat, and adds the corrected-stamp rule
beside the observer's, either expiring the lease as `leases.expiry-hours` says.

## 2. Scope (IN)

- **S1** — The facts file (I8): `<home>/facts.toml` at `resolve_node_home()` (I5,
  TOOL-dWellOiledMachine-61, `tools/lib/node_home.py#resolve_node_home`, carried inline as the
  `node_home_py` block as `tools/runtime/profile.py#resolve_node_home` carries it), `schema = "1.0"`, holding `[clock]` `offset-seconds`, `read-utc`,
  `source`; `[git]` `autocrlf`; `[process]` `start-ms`; `[[user-guard]]` rows `event`, `command`,
  `on-failure`; and the `[[binary]]` rows TOOL-dWellOiledMachine-36 writes, `binary`, `version`, `os`,
  `shell`, `bash`, `path`, `interpreters`, `measured-utc`. The file lives outside every repository and
  is never committed. Observed by AC1.
- **S2** — The one writer, `write_node_fact(section, value)` in `tools/runtime/facts.py`: it parses
  the whole file, replaces that section or that `[[binary]]` row keyed by `binary` and `path`, and
  writes through a temp file and an atomic replace. `read_node_facts()` returns the parsed file, an
  empty one when absent, and refuses a file that does not parse or whose `schema` major is newer than
  `1`, naming the file. A credential shape `scan_secrets` (`tools/runtime/redaction.py#scan_secrets`)
  finds in any value is refused at write.
  Observed by AC1 and AC2.
- **S3** — The clock offset, `measure_clock_offset()`: the host adapter is the `point.host-adapters`
  row `run.host` names (TOOL-dWellOiledMachine-13 S2), read by running `<sys.executable> <policy
  kit>/policy.py get run.host` as a bounded subprocess, the policy kit found through the inline
  `resolve_kit_dir` block (TOOL-dOrderedCharter-7, `tools/lib/resolve_kit_dir.py#resolve_kit_dir`);
  an exit 2, or no policy kit found, writes `offset-seconds = "-"` with `source` naming the refusal.
  The row's `remote-time` reader, one of `tools/runtime/hosts.py#REMOTE_TIME_READERS`, decides how
  the remote host's time is read. `http-date`, this unit's reader `read_remote_time`, takes the
  remote the remote ladder resolves (`tools/lib/resolve_remote.py#resolve_remote`, carried inline as
  `remote_ladder_py`), maps an `https://` or ssh URL
  to its host, and sends one HTTPS `HEAD /` with redirects refused and a 5-second bound, reading the
  `Date` header. The offset is the remote time minus the midpoint of the local send and receive,
  whole seconds, written to `[clock]` with `source = "http-date"`. A local-path remote, `none`, a
  timeout or a missing header writes `offset-seconds = "-"` with the reason as `source`, never `0`.
  Observed by AC2.
- **S4** — At each beat: `write_claim_beat` (`tools/unattended/unattended.sh#write_claim_beat`), the
  beat TOOL-dPlacedRequest-1 carries onto the lease record, runs `python facts.py measure-clock` before
  it writes, and the one record writer `write_claim` (`tools/unattended/unattended.sh#write_claim`)
  adds the key `clock-offset: <seconds>|-` to every record it writes, read from `[clock]` with no
  network call. The key is additive: a reader that does not know it skips it (the reader's key
  filter, `want` and `rk` in `tools/unattended/unattended.sh#read_claims`). Observed by AC3.
- **S5** — The corrected stamp where expiry is judged, in `read_claims`' age pass
  (`tools/unattended/unattended.sh#read_claims`, the pass TOOL-dPlacedRequest-17 S3 rewrote to the
  observer clock): the reader also carries the renewing beat's `clock-offset` as field 20 of
  `CLAIM_ROWS`, after field 18, `last-fetch` (TOOL-dPlacedRequest-1 §4 "The rows"), and field 19,
  the renewing beat's commit the walk prints, and `--claims` still prints fields 1 to 5, the verdict
  field 5. When that offset and this node's own `[clock] offset-seconds` are both numeric, the corrected age
  is `(now + own offset) - (beat-utc + holder offset)`. The verdict reads `stale` when the observer age OR the corrected age exceeds
  `leases.expiry-hours` (v2:1160, "either rule expiring the lease"); with either offset `-`, the
  observer rule alone judges. Observed by AC4 and AC5.
- **S6** — The node's other runtime facts (layer-runtime `[harness]`), `python facts.py measure-node`:
  `[git] autocrlf` from `git config --get core.autocrlf`, `-` when unset; `[process] start-ms`, the
  median wall time of five `python -c pass` launches; `[[user-guard]]` one row per hook in the user's
  harness settings, with whether it sets `onFailure`. The node tick runs it when the file's
  `measured-utc` is over a day old, from `tools/unattended/resume-tick.sh#run_tick`.
  Observed by AC6.
- **S7** — `help/runtime.md` gains a section on the node's facts file, the clock offset, the
  `clock-offset` beat key and the two expiry rules. Observed by AC7.

## 3. Non-goals (OUT)

- The `[[binary]]` rows' measurement: TOOL-dWellOiledMachine-36's conformance fixture writes them
  through S2's writer.
- The observer rule, the first sighting and `check_deadline_passed`: TOOL-dPlacedRequest-17's. S5 adds
  the second rule beside them and changes neither.
- Thresholds that turn `start-ms` into a cost class: no reader in this build decides by it, so the
  measured number is recorded and its classes wait for that reader.
- The node beat's payload to every project the node serves: TOOL-dWellOiledMachine-52, which reads
  these facts.
- The node profile at the same home: TOOL-dWellOiledMachine-61.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-61` — built: `resolve_node_home` (`tools/lib/node_home.py#resolve_node_home`, the `node_home_py` block), the directory `facts.toml` lives in
- **consumes-from** `TOOL-dWellOiledMachine-13` — built: `point.host-adapters` and `REMOTE_TIME_READERS` (`tools/runtime/hosts.py#REMOTE_TIME_READERS`), whose row's `remote-time` reader S3 implements as `http-date`
- **hands-off** `TOOL-dWellOiledMachine-36` — `write_node_fact`, through which the conformance fixture writes each binary's row
- **hands-off** `TOOL-dWellOiledMachine-52` — `write_node_fact`, whose facts file the node beat reads

## 4. Design

### Evidence

- No skew code exists: `git grep -i -n "skew\|clock offset\|remote time" -- tools .githooks` finds
  nothing (scout D row 2, rerun 2026-10-26).
- The age pass ages each row by this node's first sighting of its renewing beat, against
  `leases.expiry-hours` (`tools/unattended/unattended.sh#read_claims`), and the record's keys are
  read through `want` and `rk` in the same function, so an unknown key is ignored.
- `resolve_remote(root)` returns `(remote, branch, observed, refusal)` and fetches nothing
  (`tools/lib/resolve_remote.py#resolve_remote`).
- `resolve_state_dir` (`tools/runlog/extract.py#resolve_state_dir`) and `resolve_node_home`
  (`tools/lib/node_home.py#resolve_node_home`) share one per-user home rule outside the tree, the
  `node_home_py` block I5 built.

### The rule

```
observer age   = now(this node) - first sighting of the renewing beat     (TOOL-dPlacedRequest-17)
corrected age  = (now + own offset) - (beat-utc + holder offset)          (this unit)
stale          = observer age > expiry  OR  corrected age > expiry         (v2:1160)
```

A holder whose clock runs an hour ahead stamps its beats an hour late in true time; its measured
offset is -3600 and the correction restores the true stamp. A holder that misreports its offset can
make its corrected age read fresh, but it cannot renew: the observer saw no renewing beat, so the
observer rule expires it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `write_node_fact` | function, `tools/runtime/facts.py` | `py.function`, `write`, OK |
| `read_node_facts` | function, `facts.py` | `py.function`, `read`, OK |
| `measure_clock_offset` | function, `facts.py`, the `measure-clock` subcommand | `py.function`, `measure`, OK |
| `read_remote_time` | function, `facts.py`, the `http-date` reader | `py.function`, `read`, OK |
| `measure_node_facts` | function, `facts.py`, the `measure-node` subcommand | `py.function`, `measure`, OK |
| `clock-offset` | lease and claim record key | none |

### Migration

Additive: a record without `clock-offset` reads `-`, so every landed claim is judged by the observer
rule alone, exactly as before this unit.

### Files touched (estimate)

- `tools/runtime/facts.py` — S1 to S3, S6 (new), carrying `remote_ladder_py` and `node_home_py` inline
- `tools/unattended/unattended.sh` — S4 (`write_claim_beat`, `write_claim`), S5 (`read_claims`)
- `tools/unattended/resume-tick.sh` — S6, one call in `run_tick`
- `tools/runtime/selftest.py` — the arm in §7
- `help/runtime.md` — S7

### Alternatives rejected

- **Correcting the stamp at write time.** The holder would write true time into `beat-utc`, changing
  the meaning of a parent's field, and a reader could not tell a corrected stamp from a raw one.
- **An NTP query.** It measures against a time server, and the design measures against the remote
  host the leases live on.
- **Reading the offset from the holder's facts file.** It never leaves the holder's node; the beat is
  the record every observer already reads.

## 5. Production-readiness checklist

- security — the HTTPS request goes to the repository's own remote host only, `https` only, no
  redirect, bounded; it carries no credential and reads one header. The facts file holds no credential
  (S2 refuses one).
- perf / scale — one HEAD request per beat, a beat a quarter of `RESUME_STALE_BOUND` apart; the node
  facts once a day.
- error / empty / loading states — an unmeasured offset is `-`, never `0`, and leaves the observer rule
  judging alone.
- observability — `[clock] source` names how the offset was read or why it was not.
- risks — the `Date` header's one-second resolution bounds the offset to about a second, against an
  hours-scale expiry; a remote behind a CDN reports the edge's clock.
- testing — the arm in §7, with the remote time and the stamps planted.
- migration — additive, §4.
- user docs — `help/runtime.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `python facts.py` writes `[clock]` and then a `[[binary]]` row under `GOV_NODE_HOME`
  set to a scratch directory, `read_node_facts` returns both, the file parsing whole after each
  write; a planted file with `schema = "2.0"` is refused naming it.
  Red when: the second write drops the first section, or the newer major reads.
- **AC2** — When `python facts.py measure-clock` runs with `read_remote_time` stubbed to answer the
  local time plus 11 seconds, `[clock] offset-seconds` reads `11`; against a fixture whose remote is a
  local path it reads `-` with `source` naming the local remote.
  Red when: the unmeasured case writes `0`.
- **AC3** — When `write_claim` writes a claim in a fixture clone whose facts read `offset-seconds =
  -3600`, the remote's record carries `clock-offset: -3600`; with no facts file it carries
  `clock-offset: -`.
  Red when: the key is absent.
- **AC4** — When `unattended.sh --claims` reads a planted holder stamp skewed by an hour, its clock
  an hour ahead and its record's `clock-offset: -3600`, whose last renewing beat was 90 true minutes
  ago, under `leases.expiry-hours = 1` and with this node's first sighting 5 minutes old, the row
  reads `stale` by the corrected rule.
  Red when: the correction is stubbed out and the row reads `live`.
- **AC5** — When a planted holder that misreports its own offset as `clock-offset: 360000` has
  written no renewing beat this node has seen for 25 hours under `leases.expiry-hours = 24`, the row
  reads `stale` and the holder still loses its lease.
  Red when: the corrected rule's fresh reading keeps the row `live`.
- **AC6** — When `python facts.py measure-node` runs in a fixture with `core.autocrlf=true` and a user
  settings file holding one hook without `onFailure`, the file reads `autocrlf = "true"`, a numeric
  `start-ms`, and one `[[user-guard]]` row with `on-failure = "absent"`.
  Red when: an unset autocrlf is written as `false`.
- **AC7** — When `grep -n "clock-offset"` runs over the runtime kit's help page, `runtime.md`, it
  finds S7's section.
  Red when: the page does not name the key.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `runtime points registry`

New arm: tools/runtime/selftest.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · a scratch `GOV_NODE_HOME`, a stubbed remote time, a fixture bare remote holding the skewed and the misreporting holders' records, staged against an age pass with the corrected rule removed and one with OR read as AND · none

## 8. Open questions

- **F1 — How does an observer learn the holder's offset?** The facts file is node-local, and the
  correction needs the holder's offset, not the observer's. Options: (a) the holder writes its offset
  into each beat record as an additive key; (b) the holder writes a corrected `beat-utc`; (c) each node
  publishes its facts to a shared registry. (b) changes a parent field's meaning; (c) needs a shared
  write surface no clause names. Recommendation: (a). RESOLVED (agent, 2026-10-26, delegated): (a),
  rung 3, the most capable option surviving the vetoes; it widens no surface and keeps every landed
  record readable.
- **F2 — How is the remote host's time read?** The design names the remote host and the host adapter,
  not a protocol. A `git` transport exposes no server clock; the `Date` header of an HTTPS request to
  the remote's host is the one standard-library read. Recommendation: `http-date`. RESOLVED (agent,
  2026-10-26, delegated): `http-date`, rung 3; a local-path remote reads `-`, never a guess.

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-28 · §2 S3, S5 · `run.host` read by a `policy.py get` subprocess, and
  `clock-offset` placed as `CLAIM_ROWS` field 19, after TOOL-dPlacedRequest-1's eighteen, per the
  parents' cross-check `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, rows 43 and 44.
- rev-3 · 2026-12-03 · §7 · the legs `driver populations (verbs rowed, free-text verbs driven, conf keys
  defaulted)`, `scratch-guard self-test` and `tier2-review self-test` added for
  `tools/unattended/unattended.sh`, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-1-reground-brief.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-05 · §1 · §2 S1, S2, S3, S4, S5, S6 · §3 Edges · §4 · §7 · §10 · aligned with the base
  units 13, 16, 20 and 61 built: §7 names the `runtime points registry` leg; S2 cites
  `redaction.py#scan_secrets` and S3 `hosts.py#REMOTE_TIME_READERS`; the edges on units 61 and 13 read
  built; every bare line citation into code re-cited by symbol; `clock-offset` moves to `CLAIM_ROWS`
  field 20, since the observer walk TOOL-dPlacedRequest-17 built prints the beat's commit as field 19;
  by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-15-built-base-brief.

## 10. Reuse audit

The seams extended are the claim record's writer and age pass, `write_claim` and `read_claims`
(`tools/unattended/unattended.sh#write_claim`, `tools/unattended/unattended.sh#read_claims`), and the
remote ladder (`tools/lib/resolve_remote.py#resolve_remote`), carried inline. `python tools/codebase-map/reuse_lookup.py "measure
the clock offset of this node against a remote host"` ranked `resolve_remote`, `read_host_name` and
`measure_*` names by stem; none measures a clock, so no existing seam fits the offset itself, the
evidence being that list and the empty `git grep` in §4. Where scout D's row and source disagree:
it places the age pass by line numbers that have since drifted; source holds the pass, its key
filter and its age in `tools/unattended/unattended.sh#read_claims`.

Recall terms used: `python tools/memory-recall/query.py "how is the clock skew between nodes
corrected when a lease expires" --terms "clock offset skew remote host time beat-utc
leases.expiry-hours observer rule declared clock node registry facts"`
