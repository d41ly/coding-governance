# TOOL-dWellOiledMachine-36 — the harness conformance fixture: each binary's rows measured into the capability table and the node registry, read by `runtime.binary`, `runtime.owner-harness` and `runtime.act-harness`

**Status:** CLOSED · rev-8 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 10 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0314@12a43ed3 whole
**Carries:** node:policy-key.runtime.binary
**Carries:** node:policy-key.runtime.owner-harness

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-56 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-36-deviation-361.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-36-deviation-361.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-36-deviation-362.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-36-deviation-362.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-36-deviation-363.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-36-deviation-363.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-36-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-36-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-36-red-fix-18.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-36-red-fix-18.md) | red-fix | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-36-red-fix-19.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-36-red-fix-19.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1424.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1424.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1425.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1425.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1426.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1426.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1427.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-36-deviation-1427.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-3-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-3-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-4-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-4-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-build-divergence-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-build-divergence-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-36-built-base-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-36-built-base-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

No fixture measures what a harness can do, so the Codex row went stale within days and nothing
separates a harness's ability from an adapter's claim (gap-rt-31); the CLI on PATH and the
application's bundled CLI drift apart, 2.1.292 against 2.1.299, the PATH one lacking a hook field the
design needs (gap-rt-29); node runs ten of thirteen hook commands and no toolchain fact names it
(gap-tool-14); and which bash a hook runs in is not pinned (gap-rt-32). This unit is the one
conformance fixture (v2 P36): it launches each harness binary by a program through the act launcher,
measures the rows the clause names, writes them into TOOL-dWellOiledMachine-14's capability table and
TOOL-dWellOiledMachine-15's node facts, and reads them for `runtime.binary` and
`runtime.owner-harness`, the rows `runtime.act-harness` also reads.

## 2. Scope (IN)

- **S1** — The fixture, `tools/runtime/conformance.py`: `python conformance.py run --live [--binary
  <path>] [--write]` launches each discovered binary through `launch_act` (I2,
  `tools/runtime/launch.py#launch_act`, TOOL-dWellOiledMachine-1) in a scratch fixture repository whose own
  `.claude/settings.json` holds the probe hooks and the allow rules its calls need; it never passes a
  permission- or hook-skipping flag (`--dangerously-skip-permissions`, `bypassPermissions`, `--bare`,
  `--safe-mode`), which TOOL-dWellOiledMachine-37's preflight refuses. Discovery reads the binaries on
  PATH (`claude`, `codex`), the application-bundled binary from the adapter table's `[binary]
  app-paths` globs, and the pinned path `runtime.binary` names. Observed by AC2 and AC11.
- **S2** — The rows, one `[[capability]]` name each, added to `CAPABILITY_NAMES`
  (`tools/runtime/harness.py#CAPABILITY_NAMES`, TOOL-dWellOiledMachine-14 S1) where absent. At this
  base the tuple holds `preset-session-id`, `headless-fork`, `schema-return`, `live-inbox` and
  `on-failure`; S2 adds `program-launch`, `resume`, `hook-events`, `hook-trust`, `transcript-home`,
  `transcript-retention` and `hook-bash`. The rows: `program-launch`;
  `preset-session-id` (`yes` preset, `returned` from the start event, `no`); `resume`;
  `headless-fork`; `schema-return`; `hook-events`, the events that fired and whether each carried the
  payload fields the packs read (`REQUIRED_HOOK_FIELDS`); `on-failure`, a crashing hook under
  `onFailure` denying the call; `hook-trust`, a hook edited after Codex trusted it seen skipped;
  `live-inbox`; `transcript-home` and `transcript-retention`, the node's `cleanupPeriodDays` and
  Codex's rollout retention; `hook-bash`, which bash a hook runs in and the PATH inside it, with which
  of `sed`, `awk`, `grep`, `mktemp` resolve and whether `timeout` is coreutils'. Observed by AC1, AC3,
  AC4 and AC5.
- **S3** — The offline arm: `python conformance.py run --replay <dir>` derives the same rows from
  recorded launch output, stream-json and the probe hooks' payload logs, under
  `tools/runtime/fixtures/conformance/<adapter>-<version>/`, through the one derivation the live arm
  uses. The claude-code record is composed from the spike's recorded cases under
  `tools/runtime/fixtures/spike/`, at the version they recorded, 2.1.332, and is marked `synthetic` in
  its directory's `source` file until AC2's live run replaces it; the codex record is composed from
  Codex's documented event shapes, marked `synthetic` the same way, until a node with Codex records
  one. Observed by AC1, AC3, AC4 and AC5.
- **S4** — The writes: under `--write`, each row lands in the binary's adapter table as
  `[[capability]]` with `measured-on` and `binary-version` (I7), through the one table writer
  `write_capability_rows(adapter, rows, version, day)` (F3). S4 extracts it from
  `tools/runtime/spike.py#write_rows` into `tools/runtime/harness.py`. It writes the table's header,
  keeps `[install]` and every row it is not handed in their order, and replaces each handed name's row
  at that binary version, and that name's `unmeasured` row, with the handed row. Its path is the one
  `read_adapter_table` reads, through `resolve_table_path(adapter)`, which `read_adapter_table` also
  calls, so `GOV_HARNESS_TABLES` redirects a write as it does a read. `spike.py#write_rows` keeps its
  row order and its printed line and writes through it, so a spike run keeps every row S4 wrote. Each
  binary's `[[binary]]` row, `binary`, `version`, `os`, `shell`, `bash`,
  `path`, `interpreters` (python through `resolve_python`, node through `node --version`),
  `measured-utc` and `conforms`, lands in the node facts through `write_node_fact` (I8). `conforms` is
  true when every row of `ACT_ROWS` (`program-launch`, `preset-session-id` not `no`, `schema-return`,
  `hook-events`, `on-failure`) passes on that binary. Observed by AC2 and AC13.
- **S5** — `runtime.binary` (`policy-key.runtime.binary`, catalogue key `runtime.binary` in
  `tools/policy/catalogue.toml`), read by `resolve_binary(adapter, value=None)`, which takes the key's
  value as an argument. When it is None, the resolver reads it by running
  `<sys.executable> <policy kit>/policy.py get runtime.binary` as a bounded subprocess, the policy kit
  found through the inline `resolve_kit_dir` block (PLAY-dOrderedCharter-7 §4, The policy reads, and
  §10, Reuse audit). That read's exit
  2, or no policy kit found, takes the default with one `binary — NOTE · <why>` line, since every answer
  must still carry a conforming row. The values:
  `newest-conforming`, the default, takes the `conforms = true` binary of that adapter with the
  highest version; `path` the PATH binary; `app-bundled` the discovered application binary; a pinned
  path that path. A pinned path reaches the resolver through policy only once a registry admits it:
  `tools/policy/policy.py#check_value` refuses an `enum` value outside `of` even where the row names a
  `registry`, so until then a caller hands the path as `value` (F4). Each answer must carry a `conforms = true` facts row, or the reader refuses, exit 1,
  `binary — none conforming · <adapter> · <value>`. `python conformance.py binary <adapter>` prints
  the path and version. Observed by AC6.
- **S6** — `runtime.owner-harness` (`policy-key.runtime.owner-harness`, catalogue key
  `runtime.owner-harness`), read by
  `resolve_owner_harness(value=None)`, which takes the key's value as an argument. When it is None,
  the resolver reads it through `policy.py get runtime.owner-harness` as S5 reads `runtime.binary`, and
  that read's exit 2, or no policy kit found, takes the default with one
  `owner-harness — NOTE · <why>` line. `auto`, the default, takes the harness whose adapter table's `[detect]`
  row matches the running session, claude-code's being the `AI_AGENT` prefix `claude-code_` that
  `read_cli_version` already parses (`tools/unattended/unattended.sh#read_cli_version`); a registered name is
  taken as named; either is refused when it is not in `runtime.harnesses` or detection matches no
  adapter. A named harness reaches the resolver through policy only once a registry admits it, which
  `check_value` does once the catalogue row `runtime.owner-harness` names the point tag
  `tools/runtime/harness.py#POINT` holds and TOOL-dWellOiledMachine-55's registry arm reads it; until
  then a caller hands the name as `value` (F4). Observed by AC7.
- **S7** — The retention warning at preflight: `verb_preflight` (`tools/unattended/unattended.sh#verb_preflight`)
  prints `preflight — warn · <adapter> transcripts kept <n> days, shorter than runtime.journal <m>` when
  a measured `transcript-retention` is shorter than `runtime.journal` (catalogue key `runtime.journal`); under
  `all` any finite retention warns; an unmeasured one warns that it is unmeasured. It refuses nothing.
  Observed by AC8.
- **S8** — node declared, measured and floored (AP-16): the floor is declared once, `[toolchain] node`
  in `tools/runtime/kit.toml`; each kit shipping a fragment whose `interpreter` is node (the default,
  `tools/settings-merge.py#_DEFAULT_INTERPRETER`) declares `toolchain = ["node"]` in its descriptor, today
  `tools/hooks/kit.toml`, `tools/memory-recall/kit.toml`, `tools/process-monitor/kit.toml`,
  `tools/roles/kit.toml`, `tools/unattended/kit.toml` and `tools/workflows/kit.toml`; the toolchain fact, the deploy answer `toolchain_notes` in
  `.governance/deploy.toml`,
  names node and its floor, rendered into `AGENTS.md`'s Facts. `python conformance.py
  --check-toolchain` checks the three both ways. `verb_preflight` refuses, naming both versions, when
  the measured node is below the floor. Observed by AC9 and AC10.
- **S9** — `help/runtime.md` gains a section on the fixture: how to run it, what each row means, the
  `--replay` arm, and the three keys it serves. Observed by AC12.

## 3. Non-goals (OUT)

- `runtime.act-harness` and `runtime.act-auth`: TOOL-dWellOiledMachine-56 owns them; its resolver reads
  `ACT_ROWS` and these rows through `read_capability`.
- Refusing a hook- or permission-skipping launch, the trusted-hook hash check and the environment
  allowlist: TOOL-dWellOiledMachine-37.
- The spike's hold case and its `hook-hold-seconds` row: TOOL-dWellOiledMachine-1.
- The measured `browser` row: TOOL-dWellOiledMachine-29.
- The node's clock, `autocrlf` and user guards: TOOL-dWellOiledMachine-15.
- Codex's install targets and its hook-trust step at install: dShippedRelease's. S2 only measures
  whether an edited hook is skipped.
- Running the live arm in the merge bar: it launches real sessions and spends a plan's tokens, so it
  runs on demand and its record is what the bar's replay arm reads.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-1` — `launch_act`, through which S1 launches every probe session; built, `tools/runtime/launch.py#launch_act`
- **consumes-from** `TOOL-dWellOiledMachine-14` — `[[capability]]`, the table S4 writes and `read_capability` reads back; built, `tools/runtime/harness.py#read_capability` and `tools/runtime/harness.py#CAPABILITY_NAMES`
- **consumes-from** `TOOL-dWellOiledMachine-15` — `write_node_fact`, through which S4 writes each binary's row; built, `tools/runtime/facts.py#write_node_fact`
- **hands-off** `TOOL-dWellOiledMachine-55` — `check_value`'s registry arm, which admits a `point.` tag; the catalogue row `runtime.owner-harness` reaches S6 through policy once its `registry` names the tag `tools/runtime/harness.py#POINT` holds (F4)

- **hands-off** `TOOL-dWellOiledMachine-29` — `derive_conformance_rows`, which gains the `browser` case live and offline
- **hands-off** `TOOL-dWellOiledMachine-67` — `derive_conformance_rows`, which that unit extends with the `start-event` row (finding 6)
- **hands-off** `TOOL-dWellOiledMachine-79` — `derive_conformance_rows` (findings 4, 41), which the spec audit's minors batch repairs
- **hands-off** `TOOL-dWellOiledMachine-90` — the claude-code conformance record, which gains a synthetic prompt-submit log (finding 7)
## 4. Design

### Evidence

- The one live launcher at writing was `run_live_session` (`tools/policy/check_policy.py#run_live_session`), which
  passes `--permission-mode bypassPermissions`; I2 extracts `launch_act` from it, and S1 drops the flag
  (scout A, "The live fixture conflicts with unit 37").
- `resolve_bash` finds the bash that can see a script by running each candidate
  (`tools/lib/resolve_bash.py#scan_bash`); it answers what gov runs, not what a harness hook runs in, so
  S2's `hook-bash` row is measured inside the hook.
- On node a at writing, `claude --version` on PATH printed `2.1.292 (Claude Code)` and `node --version`
  printed `v22.22.3` (measured 2026-10-26). At base `2968fc365`, `claude --version` prints
  `2.1.332 (Claude Code)`, the session's `AI_AGENT` names 2.1.335, `node --version` prints `v24.22.3`,
  and no `codex` is on PATH (PINNED, measured 2026-12-05). F1's floor of 22 still holds: the hook
  suites were seen green on 22, and 24 is above it.
- The spike's recorded cases under `tools/runtime/fixtures/spike/` each carry `binary-version =
  "2.1.332"` in their `case.toml`, and its `red-no-structured` case plants a result with
  `structured_output` removed; S3 composes the synthetic claude-code record from them, since AC2's
  permission line keeps a role pass from capturing a live one.
- `tools/policy/policy.py#check_value` refuses an `enum` value outside `of` even where the row names a
  `registry`, so `policy.py get` exits 2 on a pinned `runtime.binary` path and on
  `runtime.owner-harness = "codex"` (F4).
- A fragment's `interpreter` defaults to `node` (`tools/settings-merge.py#_DEFAULT_INTERPRETER`, read in
  `tools/settings-merge.py#load_fragment`), and thirteen of the seventeen tracked fragments declare
  none, shipped by the six kits S8 lists; the four that declare one declare `bash`
  (`git ls-files '*.fragment.json'`, 2026-12-05).

### The run

```
discover binaries ── for each: launch_act(probe item, work order, harness, env) in a scratch repo
                                ├─ program-launch, preset-session-id, resume, headless-fork, schema-return
                                ├─ probe hooks log each event's payload keys, the bash and PATH they ran in
                                ├─ a crashing hook under onFailure, an edited hook after trust (codex)
                                └─ transcript home and retention read from the harness's own settings
derive rows (one function, live and replay) ── --write ─▶ [[capability]] rows + [[binary]] facts row
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `run_conformance` | function, `tools/runtime/conformance.py`, the `run` subcommand | `py.function`, `run`, OK |
| `derive_conformance_rows` | function, `conformance.py`, shared by `--live` and `--replay` | `py.function`, `derive`, OK |
| `scan_harness_binaries` | function, `conformance.py` | `py.function`, `scan`, OK |
| `resolve_binary` | function, `conformance.py`, the `binary` subcommand | `py.function`, `resolve`, OK |
| `resolve_owner_harness` | function, `conformance.py` | `py.function`, `resolve`, OK |
| `check_toolchain` | function, `conformance.py`, the `--check-toolchain` flag | `py.function`, `check`, OK |
| `write_capability_rows` | function, `tools/runtime/harness.py`, the one table writer S4 extracts | `py.function`, `write`, OK |
| `resolve_table_path` | function, `tools/runtime/harness.py`, the table path a read and a write share | `py.function`, `resolve`, OK |
| `ACT_ROWS`, `REQUIRED_HOOK_FIELDS` | constants, `conformance.py` | none |
| `toolchain` | kit descriptor key | none |

### Migration

None for a stored record. A kit descriptor gaining `toolchain` changes no install: govkit reads no
such key today (UNVERIFIED: the builder confirms govkit's descriptor reader admits it, and adds it to
that reader's key set if it refuses unknown keys).

### Files touched (estimate)

- `tools/runtime/conformance.py` — S1 to S8 (new)
- `tools/runtime/fixtures/conformance/` — S3's recorded and synthetic runs (new)
- `tools/runtime/harness.py` — S2's names in `CAPABILITY_NAMES`, S4's `write_capability_rows` and
  `resolve_table_path`
- `tools/runtime/spike.py` — S4: `write_rows` writes through `write_capability_rows`
- `tools/runtime/harnesses/claude-code.toml`, `tools/runtime/harnesses/codex.toml` — S1's `[binary]`,
  S6's `[detect]`, S4's measured rows
- `tools/runtime/kit.toml` — S8's floor
- `tools/hooks/kit.toml`, `tools/memory-recall/kit.toml`, `tools/process-monitor/kit.toml`,
  `tools/roles/kit.toml`, `tools/unattended/kit.toml`, `tools/workflows/kit.toml` — S8's `toolchain`
- `.governance/deploy.toml` — S8's `toolchain_notes`; the `.claude/agents/` Facts copies follow from
  `tools/playbook/`
- `AGENTS.md` — the charter render of S8's `toolchain_notes`, re-rendered through `tools/playbook/`
- `tools/unattended/unattended.sh` — S7, S8 in `verb_preflight`, S8's refusal a new `fail` branch
- `tools/unattended/unattended.test.sh` — arms S8's new preflight `fail` branch
- `tools/runtime/selftest.py` — the arm in §7
- `help/runtime.md` — S9

### Alternatives rejected

- **Extending `check_policy.py`'s live launcher in place.** It belongs to the policy kit's own live
  check and launches with the bypass flag; a second launcher would be the copy I2 exists to prevent.
- **Trusting each harness's documentation for the rows.** That is the claimed table gap-rt-31 records.
- **Deriving the node dependency without declaring it.** The clause names the descriptors and the
  toolchain fact; S8 declares it there and derives the check both ways from the fragments.

## 5. Production-readiness checklist

- security — no permission-skipping flag ever (AC11); the fixture repository is scratch, outside the
  tree; probe hooks log key names, never payload values.
- perf / scale — the live arm launches about ten short sessions per binary; the replay arm reads files.
- error / empty / loading states — a row the run could not observe is `unmeasured`, never `no`; no
  conforming binary is a refusal naming the key's value.
- observability — every row carries the binary version and date it was measured on.
- risks — the synthetic codex record can disagree with a real Codex; its `source` file says so, and
  a live record replaces it.
- testing — the arm in §7 over the replay records; the live arm on demand.
- migration — none, §4.
- user docs — `help/runtime.md`, S9.

## 6. Acceptance criteria

- **AC1** — When `python conformance.py run --replay` reads the synthetic claude-code 2.1.332 record,
  it derives `program-launch`, `preset-session-id`, `resume`, `headless-fork` and `schema-return` as
  the record states; with the result's `structured_output` removed, as the spike's `red-no-structured`
  case plants, it derives `schema-return = no`.
  Red when: the doctored record still reads `yes`.
- **AC2** — When `python conformance.py run --live --write` runs on a node with `claude` on PATH, the
  claude-code table gains rows whose `binary-version` is the version that binary's `--version` reports
  at that run, with that day's date, and the node facts gain one `[[binary]]` row naming the PATH
  binary with `conforms` set.
  cost: about ten headless sessions of a few turns each on the plan the node's login holds.
  permission: a role pass may not spend the plan; the main loop or the owner runs it.
  fixture: a node with `claude` on PATH; its record replaces S3's synthetic claude-code directory.
  Red when: a row lands with no `binary-version`, or for a version other than the binary launched.
- **AC3** — When the replay holds a hook that crashes under `onFailure`, `on-failure` reads `yes` where
  the gated call was denied and `no` where it ran.
  Red when: a call that ran reads `yes`.
- **AC4** — When the synthetic codex replay holds a hook edited after trust that did not fire,
  `hook-trust` reads `skipped-after-edit`; with the edited hook's payload log planted as fired, it
  reads `ran-after-edit`.
  fixture: synthetic until a node with Codex records one; its `source` file says so.
  Red when: the skipped hook reads as ran.
- **AC5** — When the replay's `hook-bash` log names Git for Windows' bundled `bash.exe` with a PATH holding no
  `sed`, the row records that bash and lists `sed` among the tools that did not resolve.
  Red when: the missing tool is not listed.
- **AC6** — When the node facts hold conforming claude binaries at 2.1.292 and 2.1.299, `python
  conformance.py binary claude-code` prints the 2.1.299 path under the default `runtime.binary` and the
  PATH binary under `path`; `resolve_binary` handed, as `value`, a pinned path whose row reads
  `conforms = false` refuses `none conforming`.
  Red when: the non-conforming pinned path is printed.
- **AC7** — When `resolve_owner_harness` runs with `AI_AGENT=claude-code_2-1-308_agent` under `auto`
  it answers `claude-code`; handed `codex` as `value`, with `runtime.harnesses = ["claude-code"]` in a
  fixture policy, it refuses naming `codex`.
  Red when: the unlisted harness is answered.
- **AC8** — When `unattended.sh --preflight` runs against facts reading a claude-code
  `transcript-retention` of 30 days and a fixture policy with `runtime.journal = 60`, it prints the
  `preflight — warn` line; with 90 days it prints none; with `runtime.journal = "all"` it warns again.
  Red when: the 30-day case prints no warning.
- **AC9** — When `python conformance.py --check-toolchain` runs on the tree it exits 0; with a
  fixture kit shipping a node-interpreted fragment and no `toolchain` key, and with
  `.governance/deploy.toml`'s notes naming no node, it refuses each, naming the kit and the file.
  Red when: either plant passes.
- **AC10** — When the node facts' node version reads `20.1.0` against the declared floor,
  `unattended.sh --preflight` refuses naming both versions; at `22.22.3` it passes that check.
  Red when: the below-floor node passes.
- **AC11** — When `grep -cE "bypassPermissions|dangerously-skip-permissions|--bare|--safe-mode"` runs
  over the fixture's source, `conformance.py`, it prints `0`.
  Red when: any skipping flag appears in a launch.
- **AC12** — When `grep -n "runtime.owner-harness"` runs over the runtime kit's help page,
  `runtime.md`, it finds S9's section.
  Red when: the page does not name the key.
- **AC13** — When `GOV_HARNESS_TABLES` names a scratch copy of the claude-code table, a
  `write_capability_rows` call writes `hook-bash` at 2.1.292, and `spike.py#write_rows` then writes
  `subagent-start` at 2.1.292, `python harness.py capability claude-code hook-bash --version 2.1.292`
  prints the conformance row, the copy still holds `[install]`, and `python harness.py --check` over
  the copy exits 0. A second conformance write of `hook-bash` at 2.1.292 leaves one such row.
  Red when: the spike write drops the `hook-bash` row.

## 7. Gates

`spawn-guard self-test` · `scratch-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `hook destinations self-test` · `govkit selftest` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `check-wiring self-test` · `govkit acceptance matrix` · `playbook render selftest` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `memory-hygiene self-test` · `runtime selftest` · `runtime points registry` · `harness arms (fail branches armed or pinned)` · `unattended-build self-test`

New arm: tools/runtime/selftest.py · covers AC1 AC3 AC4 AC5 AC6 AC7 AC9 AC11 AC13 · the recorded and synthetic replay directories with each doctored copy, fixture facts and policy files, staged against a `derive_conformance_rows` stubbed to copy the record's claims, a `resolve_binary` ignoring `conforms` and a `write_capability_rows` keeping only `unmeasured` rows · none

## 8. Open questions

- **FACT-QUESTION · F1 — What is node's declared floor?** AP-16 rules node declared as the hooks'
  dependency and names no version. Probe: `node --version` on every node where the hook suites run
  green, read from each node's facts once S4 has written them; at writing node a alone is measured,
  `v22.22.3`. Observation that decides: the lowest major any such node runs, since a floor below it is
  a version no suite was seen to pass on. Liveness: a node running an older major that keeps its hook
  suites green moves the floor down, so the probe can produce a lower answer. RESOLVED (agent,
  2026-10-26, delegated): `22`, the one measured major, rung 2.
- **F2 — How is the live arm's cost kept out of the merge bar?** Options: (a) the bar runs the live arm;
  (b) the bar's arm replays the recorded run and the live arm runs on demand, its record committed.
  (a) spends a plan on every push and cannot run where no login is held. Recommendation: (b). RESOLVED
  (agent, 2026-10-26, delegated): (b), rung 3; the brief's "a stubbed-transcript arm a pass can run
  offline".
- **F3 — Which writer owns the capability table?** `tools/runtime/spike.py#write_rows` rewrites the
  whole claude-code table, keeping `[install]` and only the `unmeasured` rows it did not measure, so a
  spike run after S4's write drops every row S4 wrote. Options: (a) S4 extracts the row writer into
  `tools/runtime/harness.py` as `write_capability_rows`, replacing each handed row at one binary
  version and keeping every other row, and `spike.py` and S4 both write through it; (b) S4 writes its
  own rows and the spike's writer is taught to keep them; (c) each writer owns a table file of its
  own. Option (b) leaves two writers of one table, and (c) splits one adapter's rows across files
  `read_capability` would have to join. Recommendation: (a), since a kind's second instance extracts
  its factory. RESOLVED (agent, 2026-12-05, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-05-prompt-TOOL-dWellOiledMachine-36-built-base-brief.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F4 — How does a value no registry yet admits reach S5's and S6's resolvers?**
  `tools/policy/policy.py#check_value` refuses an `enum` value outside `of` even where the row names a
  `registry`, so `policy.py get` exits 2 on a pinned `runtime.binary` path and on
  `runtime.owner-harness = "codex"`, and AC6's pinned case and AC7's named case cannot be observed
  through the policy read. Options: (a) each resolver takes the key's value as an argument and reads
  it through `policy.py get` when none is handed, an exit 2 taking the default with one `NOTE` line,
  so a pinned path or a named harness reaches it through policy once a registry admits it; (b) this
  unit teaches `check_value` to admit a registry's members. Option (b) changes the policy kit, whose
  registry arm TOOL-dWellOiledMachine-55 owns, and admits members no registry has checked, against
  deny by default. RESOLVED (agent, 2026-12-05, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-05-prompt-TOOL-dWellOiledMachine-36-build-divergence-brief; the edge to unit 55 names it.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-67, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · S5 moved: `runtime.binary` is read by a `policy.py get` subprocess, a refusal taking the default with a NOTE, not through the policy kit's in-process `resolve` (PLAY-dOrderedCharter-7 §4, The policy reads, and §10, Reuse audit). Source: the parents cross-check record `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 89.
- rev-5 · 2026-12-03 · §7 · `agent-cap self-test`, a leg no longer in `tools/gate-legs.json`, becomes `spawn-guard self-test`, which carries the spawn guard's cases since TOOL-dBoundRoles-25; the line gains the driver populations and `tier2-review self-test` legs (`tools/unattended/unattended.sh`) and `memory-hygiene self-test` (`tools/playbook/`), whose guards the files touched trip, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-26-reground-brief; the record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck lists no row for this spec.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-05 · §2 S1, S2, S4, S5, S6, S7, S8 · §3 Edges · §4 Evidence, Inventory, Files touched · AC13 · §7 · §8 F3 · §9 rev-4 · §10 · aligned with the base its siblings built: §7 names the `runtime points registry` leg; S4 writes through `write_capability_rows`, extracted from the spike's `write_rows`, which F3 records; S2 names the `CAPABILITY_NAMES` entries at this base and the edges on units 1, 14 and 15 read built; every bare line citation is re-cited by symbol, key or heading; by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-36-built-base-brief.
- rev-8 · 2026-12-05 · §2 S3, S5, S6, S8 · §3 Edges · §4 Evidence, Files touched · AC1, AC2, AC6, AC7 · §7 · §8 F4 · past the builder's divergence: S5 and S6 take the key's value as an argument, reading it through `policy.py get` when none is handed, which F4 records with a hands-off to unit 55; the claude-code record is synthetic from the spike's cases at 2.1.332 and AC2 pins no version; S8 lists the roles and workflows kits; Files touched names `AGENTS.md` and `unattended.test.sh`, and §7 names the harness arms leg and the `unattended-build self-test` leg `tools/workflows/kit.toml` trips; by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-36-build-divergence-brief.

## 10. Reuse audit

The seams extended are the act launcher `launch_act` (I2, TOOL-dWellOiledMachine-1's extraction of
`run_live_session`, `tools/policy/check_policy.py#run_live_session`), the capability table and its reader
(TOOL-dWellOiledMachine-14), the node facts writer (TOOL-dWellOiledMachine-15), and `read_cli_version`
(`tools/unattended/unattended.sh#read_cli_version`) for detection. S4 extracts
`tools/runtime/spike.py#write_rows` into `write_capability_rows`, the table's one writer (F3). `python tools/codebase-map/reuse_lookup.py
"measure an installed CLI binary version and which bash a hook runs in"` ranked `resolve_bash`,
`run_git` and `run` by name stem; `resolve_bash` answers a different question (§4), so no existing
seam fits the measurement itself. KICK-dKeptSession-37's `read_claude_version` reads PATH's claude
version for the card fixture; S1 reads each discovered binary's version, a population that function
does not cover. Where scout A's row and source disagree: it places the node registry at
`skills/session-kickoff/manifest-check.sh#derive_node_tag`, a prose table the card reads for a node tag; I8 moves runtime facts to
the node home, and that table is left as it is.

Recall terms used: `python tools/memory-recall/query.py "which claude binary and bash does a hook run
in and what does the conformance fixture measure" --terms "conformance fixture harness binary version
runtime.binary newest-conforming resolve_bash cleanupPeriodDays node floor interpreters"`
