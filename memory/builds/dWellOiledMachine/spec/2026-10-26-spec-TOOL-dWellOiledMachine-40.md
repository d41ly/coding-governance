# TOOL-dWellOiledMachine-40 — the commit queue pushes the build's branch as `build.push` says, taking no lander lock and running no bar but a declared branch bar

**Status:** CLOSED · rev-4 · 2026-12-08 · node a · Tier-2 · base 0689e7fa · streams tooling · order 23 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0318@800a78ec whole
**Carries:** node:policy-key.build.push

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-40-deviation-401.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-40-deviation-401.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-40-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-40-acceptance-ledger.md) | journal | — |
| [2026-12-08-build-TOOL-dWellOiledMachine-40-red-fix-46.md](../build/2026-12-08-build-TOOL-dWellOiledMachine-40-red-fix-46.md) | red-fix | — |
| [2026-12-08-build-TOOL-dWellOiledMachine-40-widen-29.md](../build/2026-12-08-build-TOOL-dWellOiledMachine-40-widen-29.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1445.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1445.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1446.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1446.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1447.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-40-deviation-1447.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

No rule pushes a build's branch before its landing, so a take-over on another node cannot read the
witnesses the design says it reads (gap-rt-33): nothing in the driver pushes a build branch at this
base. This unit has the commit queue push the build's branch as `build.push` says, every pass commit
by default, each push taking no lock the lander holds and running no bar but a branch bar the
repository declares, so another node reads the holder's witnesses and derives the card's pointers
from the pushed branch (the night pass two, point 4; the owner's NT-19).

## 2. Scope (IN)

- **S1** — `build.push` (`every-item`, `every-pass`, `every-transition`, `at-landing`; default
  `every-pass`, every preset's cell), read once per queue run through the policy kit's
  `policy.py get build.push` as a subprocess, a refusal reading the catalogue default with one NOTE
  naming the key. `derive_push_due(value, event)` in `tools/runtime/commit_queue.py` answers whether
  a queue event, one of `item-witness`, `pass-commit`, `transition` and `landing`, pushes: each
  value pushes on its own event and on `landing`, and `every-item` on `pass-commit` too, since a
  pass commit is an item's witness. Observed by AC1.
- **S2** — The commit at the witness:
  `write_return_commit(repo, build, workspace, act, paths, event)` in `commit_queue.py`, called when
  a role return's item witness is recorded, commits the return's paths into the build's trail
  through I19's `enqueue_commit` (TOOL-dWellOiledMachine-11 S6), one commit per return, asks
  `derive_push_due` for `event`, runs S3 when it is due, and ends with the `next —` line
  `python <prefix>/runtime/next.py --tail <slug>` prints (I13, TOOL-dWellOiledMachine-2 S2). Its
  caller at each witness is the supervisor's act loop. Observed by AC2.
- **S3** — The push, `run_build_push(repo, branch)` in `commit_queue.py`: one
  `git push <remote> HEAD:refs/heads/<branch>` from the workspace the queue commits in, the remote
  resolved by the remote ladder `tools/lib/resolve_remote.py#resolve_remote`, which `commit_queue.py`
  imports from `tools/runtime/facts.py`, its carrier in this kit under the `remote_ladder_py` parity
  row, printing `build push — <branch> <sha8> · <event>` or `build push — not pushed: <why>`. It
  reads and writes no file of the lander's: neither the marker `push-main-active` that
  `tools/push-main.sh#cmd_land` touches in its git dir nor any lock, and it waits on none. Its bar is
  the pre-push hook's non-default path: the branch bar `GOV_BRANCH_GATE_CMD` where
  `.githooks/gate-env.sh` declares one, run under the hook's THE BRANCH BAR section with the run-log
  decision `branch-gated`, else the hook's `decision=skip-nondefault` exit
  (`.githooks/pre-push@641ef2ea:1454`); never `decision=full`. A failed push leaves the commit in
  place and is retried at the next due event. Observed by AC1, AC3.
- **S4** — The lander's verdict files on a non-default push: TOOL-dPlacedRequest-11 S4 moved the
  hook's clear of `pre-push-refusal`, `pre-push-bar` and `pre-push-allow` below the ref loop and
  behind the default-branch test (`.githooks/pre-push@641ef2ea:663`), cited here and not re-specced;
  this unit observes that a build-branch push made from the lander's own git dir during a landing
  leaves them intact. Observed by AC4.
- **S5** — The take-over reads the pushed branch: a successor on another node fetches
  `refs/heads/<branch>`, and the runtime kit's `next` (`next.py`, TOOL-dWellOiledMachine-2) and the
  card's `## pointers` (KICK-dKeptSession-13's `skills/session-kickoff/manifest-check.sh#render_pointers`) are derived from that branch's
  commits, so the successor's `next —` line names the first unit with no witness on it and the
  closing review over `<base>..<branch>` receives every pushed return's rows. Observed by AC2.
- **S6** — The page `help/runtime.md` gains a section on the build push: the four values, when each
  pushes, that no lander lock is taken, which bar runs, and what a successor reads. Observed by AC5.

## 3. Non-goals (OUT)

- The commit queue, its serial order, the workspace and the sweep: TOOL-dWellOiledMachine-11.
- The verdict-file move in `.githooks/pre-push` and the claim-push lock's retirement:
  TOOL-dPlacedRequest-11 S4 and S6, both built.
- The fence on the branch push: TOOL-dWellOiledMachine-60 routes this push through
  TOOL-dPlacedRequest-15's fenced push.
- A unit held off the build's node and its own branch: TOOL-dWellOiledMachine-41.
- A branch bar for this repository: none is declared, and this unit declares none.
- The return record's kind and store: TOOL-dWellOiledMachine-8.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-11` — `commit_queue`, the serial queue and its `enqueue_commit`, whose commits S2 makes and S3 pushes
- **consumes-from** `TOOL-dWellOiledMachine-2` — `next —`, the line each `write_return_commit` ends with and a successor's `next` prints from the pushed branch
- **hands-off** `TOOL-dWellOiledMachine-60` — `build.push`, the branch push that unit carries through the fence
- **hands-off** `TOOL-dWellOiledMachine-41` — `build.push`, the rule a unit holder's own branch is pushed by
- **consumes-from** external — built: TOOL-dPlacedRequest-11 S4's verdict-file clear behind the default-branch test in `.githooks/pre-push`, beside `PUSH_REFUSAL`, `PUSH_BAR` and `PUSH_ALLOW`; the hook's run-log end line, `.githooks/pre-push#write_push_end`; `tools/lib/resolve_remote.py#resolve_remote`, carried by `tools/runtime/facts.py`; and KICK-dKeptSession-13's `skills/session-kickoff/manifest-check.sh#render_pointers`
- **hands-off** `TOOL-dWellOiledMachine-79` — the commit queue's push fixture (finding 22), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- Probed at `d576303df`. The driver pushes no build branch: TOOL-dPlacedRequest-15 §3 records that
  `git grep -n "GIT push" tools/unattended/unattended.sh` finds nothing, and its claim writes push
  through `observe_remote`.
- The pre-push hook gates the default branch's line with the full bar and every other push only by a
  declared branch bar (`.githooks/pre-push@641ef2ea:1`, its header, and its THE BRANCH BAR section,
  where a declared bar's run reads `RUNLOG_DECISION=branch-gated` and an undeclared one exits
  `skip-nondefault`). Its run-log end line, written by `.githooks/pre-push#write_push_end`, carries
  `decision=<x>` in `pushes.log` under `<git-common-dir>/runlog/`
  (`tools/runlog/runlog_lib.py#PRODUCER_FILES`).
- TOOL-dPlacedRequest-11 S4 is built: the hook clears the three verdict files below the ref loop and
  only on a push carrying the default branch (`.githooks/pre-push@641ef2ea:663`).
- The lander's marker `push-main-active` lives in its own git dir, touched and removed by
  `tools/push-main.sh#cmd_land`; TOOL-dPlacedRequest-11 S6 retired `claim-push.lock`, which
  `git grep -n claim-push.lock -- tools/push-main.sh` no longer finds.
- The night pass two measured 110 build-branch pushes at a median of 0.44 s with no bar
  (`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-night-pass-two.md@e3bafb8b:324`).

### When each value pushes

| `build.push` | `item-witness` | `pass-commit` | `transition` | `landing` |
|---|---|---|---|---|
| `every-item` | push | push | no | push |
| `every-pass` | no | push | no | push |
| `every-transition` | no | no | push | push |
| `at-landing` | no | no | no | push |

The `landing` push is the branch's last push before the lander's, so every value leaves the branch on
the remote before the landing reads it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `write_return_commit` | Python function in `commit_queue.py` | `write`, OK |
| `derive_push_due` | Python function in `commit_queue.py` | `derive`, OK |
| `run_build_push` | Python function in `commit_queue.py` | `run`, OK |
| `item-witness`, `pass-commit`, `transition`, `landing` | queue events | none |
| `build push —` | output line | none |
| `test_build_push` | the arm in `tools/runtime/selftest.py`, which the `runtime selftest` leg runs | none |

Each function name was checked with `python tools/lexicon/lexicon.py --suggest <name> --as
py.function`; each printed OK.

### Migration

None: the branch push is new, and the catalogue row exists
(`tools/policy/catalogue.toml@ce118b2d:1156`, `build.push`, default `every-pass`).

### Files touched (estimate)

- `tools/runtime/commit_queue.py`
- `tools/runtime/selftest.py`: the arm `test_build_push`
- `tools/runtime/README.md`: the build push and its line
- `help/runtime.md`
- `memory/LIVE.md`, `memory/backlog/TOOL.md`, `memory/builds/dWellOiledMachine/README.md`: the close
- `memory/map/generated/symbols.json`, `memory/map/generated/inventories.json` and `memory/map/generated/MAP.md`:
  re-rendered by `gen_map.py --write` when a symbol moves

### Alternatives rejected

- **Pushing through the lander.** The lander takes its marker and runs the full bar; a pass push
  would wait on a landing and pay the bar, both of which the clause forbids.
- **A push at every commit regardless of `build.push`.** The owner made it a key, "settable by
  policy, every pass commit by default".

## 5. Production-readiness checklist

- security — the push writes only the build's own branch, through the hook; no new credential path.
- perf / scale — one push per due event; the measured median is 0.44 s.
- error / empty / loading states — a failed push prints `build push — not pushed: <why>` and is
  retried at the next due event; the commit stays.
- observability — one `build push —` line per push and the hook's `pushes.log` line with its
  decision.
- risks — a push while the remote is unreachable delays a take-over's view until the next push.
- testing — the fixture cases AC1 to AC4 and the arm in §7.
- migration — none.
- user docs — `help/runtime.md`'s section (S6).

## 6. Acceptance criteria

The fixture is a bare remote and two clones, `na` and `nb`, under `%TEMP%` with short names, the
repository's `.githooks` as each clone's hooks path, the runtime, loop and policy kits installed, and
a planted build `fx` of five units on branch `build/fx`.

- **AC1** — When the queue in `na` replays one planted event sequence under each of the four values
  of `build.push`, the `build push —` lines match S1's table row for that value, and `git ls-remote`
  shows the branch at the last pushed commit.
  Red when: a value pushes on an event its row says no, or skips one it says push.
- **AC2** — When `na`'s queue commits the returns of units 1 to 3 under `every-pass` and `na`'s
  process is killed, `nb` fetches `build/fx` and `python next.py fx` prints a `next —` line naming
  unit 4's item, and
  `git diff --name-only <base>..origin/build/fx` lists the three returns' files.
  Red when: `nb` names unit 1, or a return is missing from the range.
- **AC3** — When `na` holds `push-main-active` and a landing whose hook runs a 60-second stub bar, a
  pass push from `nb` completes in under 10 seconds, and the last `ev=end` line of `pushes.log` in
  `nb`'s runlog carries `decision=skip-nondefault`; with `GOV_BRANCH_GATE_CMD` declared it carries
  `decision=branch-gated`.
  Red when: the push waits on the landing, or the line carries `decision=full`.
- **AC4** — When a build-branch push runs from the lander's git dir while the planted
  `pre-push-refusal`, `pre-push-bar` and `pre-push-allow` files are present, `cmp` finds each
  byte-equal to its copy taken before the push.
  Red when: a verdict file is cleared or rewritten.
- **AC5** — When `grep -n "build.push"` runs over the runtime kit's page `runtime.md`, the section
  names the four values, the lock that is never taken and the bar that runs.
  Red when: a value or either statement is missing.

## 7. Gates

`pre-push self-test` · `lexicon naming predicates` · `memory hygiene` · `runtime selftest` · `runtime points registry` · `recall floor` · `recall floor arms` · `runtime workspace fixtures` · `commit-keys selftest`

New arm: tools/runtime/selftest.py · covers AC1 AC2 AC3 AC4 · `test_build_push`'s two clones and planted lander files, staged against a queue that never pushes · none

## 8. Open questions

- **F1 — Does `every-item` push at a pass commit?** (a) Yes, a pass commit is an item's witness; (b)
  only at a witness the queue records apart from a pass. (b) leaves the default's push uncovered by
  the finer value, so `every-item` would push less than `every-pass` on a build whose items are
  passes. Rung 1, the order of the values from finest to coarsest in
  `memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-architecture-v2.md@9bf3b4c9:1300`. RESOLVED (agent,
  2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Does every value push at the landing?** (a) Yes; (b) only `at-landing`. (b) lets a landing
  read a branch the remote lacks its last commits of, which no successor can read. Rung 1, the
  clause: "so a take-over on any node reads the witnesses the lease's holder wrote". RESOLVED
  (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-06 · §2 S3 to S5 · §3 Non-goals, Edges · §4 Evidence, Inventory, Migration, Files
  touched · §6 AC3 · §7 · §8 F1 · §10 · aligned with the built base: TOOL-dPlacedRequest-11 S4 and S6
  are built, so the verdict clear sits behind the default-branch test and `claim-push.lock` is gone;
  the run-log line reads `decision=<x>`, and a declared branch bar's decision is `branch-gated`;
  `resolve_remote` is imported from `tools/runtime/facts.py`; the arm moves to
  `tools/runtime/selftest.py`, the file the `runtime selftest` leg runs; Files touched gains the arm,
  the kit's README and the close, and §7 is re-derived; every bare line citation re-cited by symbol,
  section or blob-pinned line; by the brief 2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.

## 10. Reuse audit

The seams extended are the commit queue `commit_queue.py` (I19, TOOL-dWellOiledMachine-11), the
remote ladder `tools/lib/resolve_remote.py#resolve_remote` as `tools/runtime/facts.py` carries it,
and the pre-push hook's non-default path with its branch bar, the THE BRANCH BAR section of
`.githooks/pre-push`, which already decides what a build-branch push runs. The probe `python tools/codebase-map/reuse_lookup.py "commit each role return
and push the build branch without the lander lock or the bar"` ranked `build_commit`
(`tools/unattended/lib-unattended.sh`) and `build_fixture` by name stem; `build_commit` builds a
records commit over a range and pushes nothing. Scout C's lines cite the hook's verdict clear, the lander's
marker and `claim-push.lock` by line, which no longer hold by number: the clear has moved and the lock
is retired, as §4 Evidence cites by symbol and pinned line; its product path `unattended-build.template.js` is the commit
queue's seam, TOOL-dWellOiledMachine-11's, and is not touched here.

Recall terms used: `python tools/memory-recall/query.py "when does the commit queue push a build
branch and which verdict files does the hook clear" --terms "build.push commit queue branch push
skip-nondefault verdict files pre-push lander lock take-over witness"`
