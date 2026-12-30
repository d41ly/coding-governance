# DEPL-dShippedRelease-13 — `deploy.core`: the core checks read on the landed tree, the per-SHA verdict and the patch a red files

**Status:** CLOSED · rev-8 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 9 · advances DEPL-dShippedRelease-32 · closes DEPL-dShippedRelease-41

**Carries:** cl-dClosedLoop-0423@a0a019f7 whole
**Carries:** node:item.deploy.core

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-14 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-13-deviation-131.md](../build/2026-10-30-build-DEPL-dShippedRelease-13-deviation-131.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-13-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-862.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-862.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-863.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-863.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-864.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-864.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-865.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-865.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-866.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-866.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-867.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-867.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-868.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-868.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-deviation-869.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-deviation-869.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-widen-15.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-widen-15.md) | widen | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-widen-16.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-widen-16.md) | widen | — |
| [2026-12-27-build-DEPL-dShippedRelease-13-widen-17.md](../build/2026-12-27-build-DEPL-dShippedRelease-13-widen-17.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-3-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-4-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-4-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-fix-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-fix-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-fold-2.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-fold-2.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-13-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-13-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

A landing is released with nothing having read the landed tree. The lander starts a bar and returns,
its header saying it does not check "whether that bar ever finished",
and undeclared it starts nothing. The verdict sits in one last-verdict file a later landing overwrites
(`gap-deploy-02`), and `GATE_POST_MERGE=ci` binds nothing (`gap-deploy-10`). This unit builds
`deploy.core`: it starts or finds the full bar on the landed SHA, reads a verdict keyed by that SHA
with its publication state apart, files a patch build on a red through the entry-point table's
post-close row, and answers whether that build may close. The build stays leased until `deploy.unlease` releases it, so this unit's verdict is read before that release.

## 2. Scope (IN)

- **S1** — The per-SHA verdict record (pin C6, `gap-deploy-02`). Every exit of a bar in `post-merge.sh` that
  has resolved `<sha>`, a refusal among them, writes, beside the last-verdict file, the record
  `write_core_verdict`: a node-local file `<common-dir>/gate-post-merge.d/<sha>` first, then the ref
  `refs/gov/core-verdict/<sha>`, one commit by `build_gov_commit`, written through the kit's inline
  `write_gov_ref` (TOOL-dPlacedRequest-11 S1). Its keys are `sha`, `verdict` (`GREEN`, `RED` or
  `REFUSED`), `published` (`pushed`, `cleared`, `kept`, `none` or `failed`), `why`, `run_id`, `source`
  (`post-merge` or `remote-ci`), `node` and `stamped`. The two facts are separate keys on every path,
  a `failed` publication beside a `RED` included, and a ref write that fails leaves the file and
  prints one line. The writer refuses any ref but `refs/gov/bar-red` with no record door wired, so the script
  sets `GOVREF_DOOR` to the memory-tree kit's `gov_record.py door` (§8 F9), which scans this ref and judges no
  writer of it. A `REFUSED` met before the remote resolves, or before the writer is defined, writes the file
  alone. Observed by AC1, AC2.
- **S2** — `post-merge.sh --publish <sha> [--verdict GREEN|RED --run-id <id> --source <s>]` runs the
  existing publication, the script's step 6, and S1's write with no bar: the verdict
  comes from the flags, else from the file S1 wrote. A missing verdict is a refusal, exit 2. A refusal under
  `--publish` writes neither of S1's two files nor the ref: it judged nothing, and would replace the verdict
  it was asked to publish. `--publish` leaves the last-verdict file to the last bar. It is what a re-try of
  a failed publication and a remote read call, so `refs/gov/bar-red` has one publisher.
  Observed by AC2, AC6.
- **S3** — The reader, `read_core_verdict(sha, root)` in `tools/loop/deploy_items.py` and `python
  deploy_items.py read-core-verdict <sha>`, shared interface I9. It reads both the ref, by one bounded
  fetch, and the file: a verdict answers before a `REFUSED`, which judged nothing, and the later `stamped`
  decides between two of one kind, since a ref write that failed leaves the newer one in the file alone. The
  file alone still answers a failed fetch. It prints `verdict`, `published` and `run_id` as
  `<key><TAB><value>` lines. No record prints
  `verdict<TAB>none`, exit 0. A failed fetch with no file is a dead probe, exit 2, never `none`. A
  record whose `sha` differs from the ref's name is refused, exit 1. Observed by AC1, AC3.
- **S4** — The start, `push-main.sh --post-merge <sha> --slug <slug>`, a sixth lander flag, the slug demanded
  as every flag demands it: `tools/push-main.sh#run_post_merge`, which reads HEAD today,
  takes the SHA and an `undeclared` argument, so one start writes the
  detached run, the per-SHA log and `gate-post-merge.start`. With `undeclared` given it starts under no
  value, under `ci`, which S6 needs, and under `local`; any other value starts nothing and the call exits 1.
  It takes no landing ticket and, as the read-only flags, installs no exit trap and needs no trusted hooks
  path. A start record or a per-SHA log naming `<sha>` starts nothing and prints `post-merge bar already shows for <sha8>`. Observed by AC3.
- **S5** — The verb, `unattended.sh --deploy core <slug> <sha>`, over `run_deploy_core(slug, sha, root)`
  in `deploy_items.py`. It reads `GATE_POST_MERGE` as committed at `<sha>` by the lander's own
  `read_policy_key` rule. Under `local` or undeclared, `read_core_verdict` answers; on `none` it runs
  S4 and answers `running`. The undeclared arm is the clause's: gov's own tree declares no key
  (`.githooks/gate-env.sh` holds none), and flow-steps:452-456 has `deploy.core` start the bar
  there. The bar is the full bar, `GATE_FULL=1` as `tools/run-gates/post-merge.sh#run_bar` runs it, which covers the
  core checks. Observed by AC3, AC4.
- **S6** — `GATE_POST_MERGE=ci` (`gap-deploy-10`, pin C6). `deploy_items.py` runs `python
  verdict_backends.py read --backend remote-ci --sha <sha>` (TOOL-dWitnessedBar-6 S3, S6, its reader in
  `remote_verdict.py`), whose one line is `verdict: remote-ci · <state> · <sha8> · <why>`, the witness the
  words `witness <word>:` that open its why, exit 0 on `GREEN`, 1 on any other state and 2 on a refusal.
  `GREEN` with witness `witnessed` and `RED` each run S2 with `--source
  remote-ci`, so a remote red reaches `refs/gov/bar-red` and the hook. `GREEN` with witness `claimed`,
  under `verdict.remote.trust: app-only`, is a claim: the verb runs S4 and advances on the local run.
  `NONE` answers `running`, `HELD` and `DEAD PROBE` answer no verdict and never green. With no
  `remote-ci` row in `read_backends`, `read_policy_value("policy-file.on-missing-expansion", root)`
  decides: `refuse` exits 2 naming the key and the backend, `fallback-reported` runs S4 and prints one
  report line. Observed by AC5.
- **S7** — The routes, each read from `read_core_verdict`, the verb's one exit per answer (§4 "The
  routes"). `green` and `red` set the landing record's `core` and, on a red, `patch-key`, through
  `set_landing_field` (DEPL-dShippedRelease-1 S6), and both exit 0: a walk stops at the first exit that is
  not 0, and a red must reach `item.deploy.record` too. `REFUSED` re-runs once after a fetch; the second
  raises an owner item and exits 4. `published: failed` routes and exits as its verdict does and runs S2
  once, then raises an owner item. `running` prints `core — <sha8> · running` and exits 3 for the next
  beat, and past `runtime.act-ceiling` hours raises an owner item and exits 4, the row's outcome
  `no-verdict`. The hours count from the start record or, where that one file names a later landing's
  commit, from the log's last write. A `ci` run with no verdict prints `running` with no clock, since a remote run has no
  start record. Owner items are
  `raise_owner_item("core-verdict", build, …)`, a kind this unit adds to `OWNER_ITEM_KINDS`. Observed
  by AC4, AC6.
- **S8** — The patch filing (pin C9). On a red, `run_deploy_core` derives `derive_red_key(sha)`, shared
  interface I9, the key `request.py key` gives the canonical text `default-branch-red <sha>`, and files
  `python intake.py file --origin landing --build <slug> --sha <sha>` with that text. So the key is
  (`default-branch-red`, landed SHA), the one Maintain's reading uses, and a second filing of one red
  is the same key and no second patch. The post-close row is stated here, §4 "The post-close row",
  since it exists only in the entry-point table of `2026-10-14-build-PLAY-dClosedLoop-1-flow.md`. Observed by
  AC7.
- **S9** — The settlement, `read_core_settlement(sha, root)` and `python deploy_items.py core-settled
  <sha>`: `settled · green`, `settled · patch-green <sha>`, `settled · excepted <record>`, `open ·
  unfiled`, `open · filed <key>` or `open · no verdict`, exit 0 for settled and 1 for open. A red with
  no filing is `open · unfiled` whatever else exists. A filed red is settled only by a `GREEN` record
  at a SHA that contains the landed one whose landing record's build carries the patch's key (§8 F6),
  or by an exception under `core.exceptions` naming the landing (§8 F4), which `read_core_exception` reads
  by the playbook kit's `read_value` and `read_register`. `check_core_settled`
  (DEPL-dShippedRelease-4) calls this and adds no rule. Observed by AC8, AC9.
- **S10** — The item armed, narrowed to its deadline: the landed `item.deploy.core` row of
  `tools/loop/loop.toml` already carries the witness "the bar's verdict for the
  landed SHA" and the outcomes `green`, `red`, `refused`, `running` and `no-verdict`, and no `[[stand-in]]` row
  names it. Its `deadline` moves from `policy.flow.wait-ceiling` to `policy.runtime.act-ceiling`, the bound S7
  enforces (§8 F10), its `on-deadline` staying `no-verdict`. Observed by AC10.
- **S11** — The docs: `tools/run-gates/README.md` states the per-SHA record and `--publish`; the
  header of `tools/push-main.sh` states `--post-merge`; `tools/unattended/VERBS.template.md`, rendered
  to `memory/guides/UNATTENDED-VERBS.md`, and `help/deploy.md` state the verb, the routes and what
  settles a red; `help/runtime.md`'s section on the origins that reach no owner session gains `landing` and
  what ratifies it. No kit version is typed: the lander mints what a landing owes. NOT OBSERVED by a
  criterion: prose, read by the memory hygiene leg at the close.
- **S12** — The `landing` origin (§8 F3), extending TOOL-dWellOiledMachine-27's landed
  `tools/runtime/intake.py`, its S1, S3 and S4: a row `landing` of `#ORIGIN_CELLS` there with the cells `build`
  and `sha`, an arm of `#run_file` and one of `#check_intake_ratifies`, which today answers that every origin
  but `hook` and `mailbox` never ratifies. `python intake.py file --origin landing --build <slug> --sha
  <sha>` writes the receipt `origin=landing build=<slug> sha=<sha>` through `write_intake`, refusing a
  second receipt for one (`build`, `sha`). `check_intake_ratifies` ratifies a `landing` receipt when
  `<slug>`'s mandate is on the default branch, read as `tools/unattended/unattended.sh#check_authorization`
  reads it at a pinned base, and `read_landing(<sha>)` (DEPL-dShippedRelease-1 S4) answers a record whose `builds` names
  `<slug>`; a `landing` receipt naming a SHA no landing record names, or one whose read is a dead probe,
  does not ratify. `placement.py check`'s fact (that unit's S4) then admits a placement for a ratified
  `landing` intake as for any ratified one. S8 files through it. The build run closes ask row
  DEPL-dShippedRelease-41 when this unit lands. Observed by AC11.

**Build-run preconditions**, each landed at `04fefcde5c` but the last: `write_gov_ref` (TOOL-dPlacedRequest-11), `read_backends` and the
`remote-ci` reader (TOOL-dWitnessedBar-6), `intake.py` (TOOL-dWellOiledMachine-4, -27), to which S12
adds the `landing` origin, `raise_owner_item` (TOOL-dWellOiledMachine-48), `read_value` and
`read_register` of the playbook kit's `core.py` (PLAY-dOrderedCharter-7), `read_claim_body`
(TOOL-dPlacedRequest-21), `read_landing` and
`set_landing_field` (DEPL-dShippedRelease-1, ordered before this unit).

## 3. Non-goals (OUT)

- The `deploy.close` term and the wait a red landing's close holds in: DEPL-dShippedRelease-4. This
  unit answers the question; that unit asks it. The clause's two seen-red cases are observed here on
  `core-settled` and again there on `--deploy close`.
- The budget a patch draws, a chain of patches and the double-filing case of cl-dClosedLoop-0440:
  DEPL-dShippedRelease-30.
- A hook change. Under an undeclared `GATE_POST_MERGE` a published red binds no later push
  (the hook asks only where `PM_DECL` is non-empty). This unit leaves that as it is, §8 F7.
- Declaring `GATE_POST_MERGE` in this repository's `.githooks/gate-env.sh`: an owner's bar-cost choice.
- The `remote-verdict` record kind and the re-home of `remote-ci` into `tools/integrations/`: not in
  any clause of this build's 31.
- A second reader of `gate-post-merge`, the last-verdict file, which stays as it is for `--status`.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing` and `set_landing_field`, the record `core` and `patch-key` land on, which `core-settled` reads for the patch's build
- **hands-off** `DEPL-dShippedRelease-4` — `read_core_verdict` and `read_core_settlement`, which `check_core_settled` runs
- **hands-off** `DEPL-dShippedRelease-30` — `read_core_verdict` and `derive_red_key`, the key one red files one patch under, and S12's `landing` origin
- **hands-off** `DEPL-dShippedRelease-69` — S12's `landing` origin, which that unit's S9 placement admits
- **hands-off** `DEPL-dShippedRelease-15` — `read_core_verdict`, the green `release.pick` requires
- **consumes-from** external — TOOL-dWitnessedBar-6's `verdict_backends.py` and `remote_verdict.py`, TOOL-dWellOiledMachine-27's `intake.py`, to which S12 adds the `landing` origin, TOOL-dWellOiledMachine-48's `raise_owner_item`, PLAY-dOrderedCharter-7's `read_value` and `read_register` in `core.py`, TOOL-dPlacedRequest-11's `write_gov_ref` and -21's `read_claim_body`
- **hands-off** external — dTendedCadence's `maintain.patch` reads the same key by the same text; it has no spec to cite
- **hands-off** `DEPL-dShippedRelease-53` — `read_core_verdict` and `derive_red_key`, which `deploy.record` copies at its write (review id 1)
- **hands-off** `DEPL-dShippedRelease-56` — `--deploy core`'s exit 3 on `running`, which that unit passes to the record (review id 74)
- **hands-off** `DEPL-dShippedRelease-78` — the ceiling's clock, the key's read and shell spawns, which the minors batch repairs (review ids 41, 42, 49)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 105, 112)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/push-main.sh#run_post_merge` reads the key at the landed tip, starts nothing on an
  empty value or on `ci`, and writes the log and start record. The
  start record holds one SHA; the log is per SHA. The lander's flags are `--prepare`, `--land`, `--carry`,
  `--prepared` and `--release`, and each needs `--slug`.
- `post-merge.sh` writes one last-verdict file (`tools/run-gates/post-merge.sh#write_post_merge_record`),
  keyed by nothing, from two sites: `#write_refusal` there and the script's end. The refusals above the line
  where `SHA` resolves have no key, so S1 says "has resolved".
- Its publication has four outcomes and a `failed`; `publish FAILED` prints instead of a
  verdict, which is the disagreement flow-steps:468 names.
- A run record is copied only past a non-REFUSED bar, and the log names it only on RED,
  so flow-steps:469 ("reads the verdict from the bar's run record") has no SHA-to-run
  join. S1 makes that step unnecessary: `run_id` is on the per-SHA record. The runner's own per-tree record,
  `gate-verdict/<tree hash>`, is node-local too, and holds no publication.
- `post-merge.sh` carries `write_gov_ref` inline and wires no door, `refs/gov/bar-red` being the one ref the
  writer exempts, and it carries neither `resolve_python` nor `resolve_kit_dir`.
- `.githooks/pre-push` binds a published red only where `PM_DECL`, the key read at the remote's tip, is
  non-empty.

### The routes

| `read_core_verdict` answer | Record | Then | Exit |
|---|---|---|---|
| `GREEN` | `core: green` | `deploy.record` | 0 |
| `RED` | `core: red`, `patch-key`, patch filed | `deploy.record`; the close waits on S9 | 0 |
| `REFUSED` | none on the first | fetch, one re-run; the second `REFUSED` sets `core: refused` and raises the owner item | 3 on the re-run, 4 on the second |
| `published: failed` beside either | as that verdict | `post-merge.sh --publish <sha>` once, then the owner item | as that verdict |
| `none`, a local run showing | none | `core — <sha8> · running`; past the ceiling, the owner item | 3, then 4 past the ceiling |
| `none`, a `ci` run with no verdict | none | `running`, with no clock | 3 |
| dead probe | none | the next beat re-reads | 2 |

`deploy.record` follows `deploy.core` in flow-steps:438-439. A `running` first answer does not hold it:
DEPL-dShippedRelease-1 §8 F2 writes `core: pending`, and this verb sets the field when it reads.

### The post-close row

From the entry-point table of `2026-10-14-build-PLAY-dClosedLoop-1-flow.md`: after its build closed
at landing, a post-landing core red, a landing-review finding or a decision-log row missing at the
landed SHA enters Design as a patch build, as a patch intake that `deploy.core`, the landing review or
`deploy.distill` files, placed by `entry.place`, then `entry.claim`, then `plan.dedupe`, then a
micro-spec at Design. flow-steps cites it at `deploy.core`, at `deploy.distill` and twice more, and neither `[entry]`
section holds it. This unit is its first filer; DEPL-dShippedRelease-14 and -30 cite this section.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `read_core_verdict`, `derive_red_key`, `run_deploy_core`, `read_core_settlement` | functions, `deploy_items.py` | `py.function`, each answered OK by `--suggest` at `04fefcde5c` |
| `write_core_verdict` | shell function, `post-merge.sh` | `sh.function`, OK |
| `--post-merge`, `--publish`, `--deploy core` | flags and a verb | none |
| `refs/gov/core-verdict/<sha>`, `<common-dir>/gate-post-merge.d/` | ref namespace and directory | none |
| `core-verdict` | `OWNER_ITEM_KINDS` member | none |
| `landing` | an `intake.py file --origin` value (S12) | none |

### Migration

None. A landing before this unit has no record, and `read_core_verdict` answers `none`.

### Rollout

The per-SHA record is live for every post-merge run from this landing. `deploy.core` runs when
DEPL-dShippedRelease-4 calls it. On a tree with `GATE_POST_MERGE` undeclared, this repository's, the
first `--landed` after that landing starts a full bar on the landed SHA, a cost the landing did not
pay before: about the bar's own time, on the turnstile.

### Files touched (estimate)

- `tools/run-gates/post-merge.sh`: S1, S2, the `write_core_verdict` calls, the inline resolvers of F9
- `tools/push-main.sh`: S4 and its header
- `tools/push-main.test.sh`: the arms of §7
- `tools/loop/deploy_items.py`: S3, S5, S6, S7, S8, S9
- `tools/loop/deploy_fixture.py`: the cases of §6
- `tools/loop/loop.toml`: S10
- `tools/runtime/owner_items.py`: the `core-verdict` member
- `tools/runtime/intake.py`: S12
- `help/runtime.md`: S11's origin
- `tools/unattended/unattended.sh`: the verb
- `tools/run-gates/README.md`: S11
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: S11
- `help/deploy.md`: S11
- `tools/loop/README.md`: the item, its reader and its settlement
- `tools/loop/kit.toml`: `runtime.act-ceiling` among the policy keys that kit reads
- `tools/govkit/usage.toml`: the verbs `read-core-verdict` and `core-settled`, which `help/deploy.md` anchors
- `.lexicon.conf`: the naming pin counts the two names of `post-merge.sh`'s inline wrong-shell block
- `tools/run-gates/selftest-budgets.txt`: the lander suite's row prices its rows pm10 to pm12

### Alternatives rejected

- **`refs/gov/verdict/<sha>` as the record.** Rejected by pin C6: TOOL-dWitnessedBar-6 S5 gives that
  ref to the peer's annotated tag, a candidate before landing, with no `published` key. Test: S5's
  field list.
- **A node-local per-SHA file alone.** Rejected: a second node after a take-over reads nothing. Test:
  cl-dClosedLoop-0508's killed-supervisor case. The file stays as the copy a failed ref write leaves.
- **Reading the run record as flow-steps:469 writes.** Rejected: no SHA-to-run join exists, and a
  REFUSED run has no copy (scout A disagreement 4). Test: `tools/run-gates/post-merge.sh#write_run_record`, called after the refusal.
- **Copying the start into `deploy_items.py`.** Rejected: fifteen lines of detach, log and start record
  twice, and the copy is the one that drifts. Test: `tools/push-main.sh#run_post_merge`.
- **`check_expansion_value` for the missing backend.** Rejected: it reads a catalogue default on
  `fallback-reported`, and `GATE_POST_MERGE` has no catalogue row. Test: TOOL-dDeclaredLoop-2 S8.

## 5. Production-readiness checklist

- security — the record door scans a `refs/gov/core-verdict/` write and judges no writer of it,
  so a pusher can forge a green: the same trust the default branch already extends to that grant, and
  S3 refuses a mismatched SHA. `--publish --verdict` is reached only from a read of the backend. The
  record holds no secret: `why` is a git or bar line, stripped of tabs and newlines.
- perf / scale — a full bar per landing where none ran before, on the host turnstile.
- error / empty / loading states — S7's table: every answer has a route, and `none`, dead probe and
  `HELD` are never green.
- observability — one `core —` line per run, naming the answer; the record names its `run_id`.
- risks — a run killed by a reboot leaves no record: past the ceiling the owner item says so. Two nodes
  can run one bar after a take-over: the second write parents on the first and the tip is the newest.
- testing — `deploy_fixture.py` for the verb and `tools/push-main.test.sh` for the two shell flags.
- migration — none.
- user docs — `help/deploy.md`, `memory/guides/UNATTENDED-VERBS.md`, `tools/run-gates/README.md`.

## 6. Acceptance criteria

Criteria that one world answers share its case, since a full bar pays for the building of each world:
`core-record` holds AC1 and AC2, and `core-routes` holds AC4, AC7, AC8 and AC11. A criterion's check in a
shared case opens on its label.

- **AC1** — When `python deploy_fixture.py --case core-record` runs a stub bar through `post-merge.sh` on
  one clone and `python deploy_items.py read-core-verdict <sha>` on the other, the second prints
  `verdict`, `published` and `run_id`; a later landing's run leaves the first SHA's record unchanged.
  Red when: the verdict is overwritten by a later landing, the defect of `gap-deploy-02`.
- **AC2** — When `python deploy_fixture.py --case core-record` breaks the push of `refs/gov/bar-red`
  beside a RED, the record reads `verdict RED` and `published failed`; a `REFUSED` run writes a record
  too; and `post-merge.sh --publish <sha>` with the push restored reads `published pushed` with no bar run.
  Red when: any exit of a bar with a resolved SHA leaves no record, or the two facts share one key.
- **AC3** — When `python deploy_fixture.py --case core-undeclared` runs `--deploy core` on a tree that
  declares no `GATE_POST_MERGE`, a run starts and `gate-post-merge.start` names the SHA; a second run
  prints `already shows` and starts none; with the fetch broken and no file `read-core-verdict` exits 2.
  Red when: an undeclared key starts nothing, or a dead read reads `none`.
- **AC4** — When `python deploy_fixture.py --case core-routes` plants each of a green, a red and a
  running bar, the verb sets `core green`, sets `core red` with a `patch-key`, and exits 3 printing
  `running`; with the planted start older than `runtime.act-ceiling` it raises one `core-verdict` item.
  Red when: a running bar reads as green, or the ceiling raises nothing.
- **AC5** — When `python deploy_fixture.py --case core-ci` plants `GATE_POST_MERGE=ci` and a stub
  backend answering each of `GREEN`, `RED`, `HELD` and `DEAD PROBE`, then `claimed`, a remote `RED`
  appears at `refs/gov/bar-red` and on the record with `source remote-ci`, `HELD` and `DEAD PROBE` set
  no `core`, and `claimed` starts the local run; with the `remote-ci` row absent, `.governance/policy.toml`
  planted `policy-file.on-missing-expansion = "refuse"` exits 2 and `"fallback-reported"` starts the local run.
  Red when: a remote red misses `refs/gov/bar-red`, the defect of `gap-deploy-10`.
- **AC6** — When `python deploy_fixture.py --case core-republish` plants a `failed` publication, the verb
  routes on the verdict, runs `--publish` once, and on a second failure raises one owner item; a
  planted `REFUSED` re-runs once after a fetch and then raises one.
  Red when: a failed publication blocks the verdict's route, or the retry repeats.
- **AC7** — When `python deploy_fixture.py --case core-routes` runs the verb twice on a planted red,
  `python intake.py ratifies <key>` prints `ratifies · landing`, and the fixture's one request is
  named by the key `python deploy_items.py derive-red-key <sha>` prints.
  Red when: a landing red files nothing, or two filings make two keys.
- **AC8** — When `python deploy_fixture.py --case core-routes` plants a red landed tree with no
  filing, `python deploy_items.py core-settled <sha>` exits 1 printing `open · unfiled`; a green prints
  `settled · green`.
  Red when: a build could close on a red with no filing, the clause's first seen-red case.
- **AC9** — When `python deploy_fixture.py --case core-settled-filed` plants a filed red, `core-settled`
  exits 1 printing `open · filed`; a `GREEN` record at a descendant SHA of an unrelated build leaves it
  open; the patch build's green prints `settled · patch-green`; and an exception whose `Excuses` reads
  `landing:<sha>` prints `settled · excepted`, while `.governance/policy.toml` planted
  `core.exceptions = "none"` leaves it open.
  Red when: a filed patch not yet green reads settled, the clause's second seen-red case.
- **AC10** — When `python loop_table.py check` and `python termination.py check` run at the pass, each exits 0,
  the first printing no `loop: stand-in item.deploy.core` line, and `grep -A16 'tag = "item.deploy.core"'
  loop.toml` prints `deadline = "policy.runtime.act-ceiling"`.
  Red when: a stand-in row names the armed item, or the row declares a bound the verb does not keep.
- **AC11** — When `python deploy_fixture.py --case core-routes` files `python intake.py file
  --origin landing --build <slug> --sha <sha>` on a fixture landing's red, `python intake.py ratifies
  <key>` prints `ratifies · landing`; a `landing` receipt naming a SHA no landing record names prints
  `does not ratify`, and a second filing for one (build, SHA) is refused.
  Red when: a landing intake cannot place a patch build, or a receipt for an unrecorded SHA ratifies.

## 7. Gates

`memory hygiene` · `unattended kit gate` · `push-main self-test` · `run-gates canary` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit version markers` · `python resolver (behaviour + inline parity + idiom ban)` · `recall floor` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `govkit selftest` · `record door fixtures` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `loop termination` · `docs` · `govkit refusal join` · `govkit acceptance matrix` · `straggler-guard arms`

New arm: tools/push-main.test.sh · covers AC2 AC3 · `--post-merge` on an undeclared key and a shown run, and `--publish` with a broken push, staged against the base lander, which refuses the flag · none

New arm: tools/loop/deploy_fixture.py · covers AC1 AC4 AC5 AC6 AC7 AC8 AC9 AC11 · the `core-` cases, the failing case `core-settled-filed` staged against `read_core_settlement` with its green join unkeyed · none

## 8. Open questions

- **F1 — What form does the post-landing verdict take?** Options: (a) a ref distinct from
  `refs/gov/verdict/<sha>`, with a node-local copy; (b) the file alone; (c) a tracked record. (b) fails
  a take-over and (c) is the post-push commit `tools/unattended/unattended.sh#verb_landed`'s comment refuses. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3, pin C6, scout A's fork 8. widens: none · relaxes: none · grants:
  PLAY-dClosedLoop-3 the ref namespace `refs/gov/core-verdict/` and the flags `--post-merge` and `--publish`
- **F2 — Does the verb start the bar itself, or only read?** The clause says the lander runs the
  checks and it only starts them (scout A disagreement 3). Options: (a) `deploy.core` starts or finds
  the run and reads by SHA; (b) make the lander wait for the bar, holding the push's process for its
  whole length. (b) fails on a killed lander, the clause's own take-over case in
  cl-dClosedLoop-0508. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1, flow-steps:438 and :452;
  the difference from the clause's word is deviation 131. widens: none · relaxes: none
- **F3 — How is the patch filed?** TOOL-dWellOiledMachine-27 S1 offers `mailbox` and `cadence`, S3 says a
  cadence receipt never ratifies, and S4 refuses a placement for one, so `deploy.core` cannot place a
  build as specced (scout A disagreement 10). Options: (a) a new origin `landing`, ratified through
  the originating build's mandate; (b) a `cadence` receipt and an owner breakpoint for every red. (b)
  fails "before that build closes" on an owner's silence. RESOLVED (agent, 2026-10-30, delegated): (a),
  rung 3, pin C9. The ask for dWellOiledMachine, ask row DEPL-dShippedRelease-41, is withdrawn: this
  unit builds the `landing` origin on TOOL-dWellOiledMachine-27 S1, S3 and S4 itself, S12, its receipt
  ratifying when `<build>`'s mandate is on the default branch and `<sha>` is that build's landing, its
  criterion the ask's accept line, AC11. The build run closes ask row DEPL-dShippedRelease-41 when
  this unit lands. widens: none · relaxes: none
- **F4 — How does an exception join its landing?** `core.exceptions`' record carries `Principle`,
  `Excuses`, `Reason`, `Expires` and `Caused-by`, none a SHA (scout A disagreement 11). Options: (a)
  `--excuses landing:<sha>`, the `<part>` the door already takes, read through the register's functions
  `read_value` and `read_register`, which take the root and honour the key's value; (b) a new
  `Landed` field, a change to PLAY-dOrderedCharter-7 S8. (a)
  needs no parent change. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, reuse of a seam, the
  tie-break. widens: none · relaxes: none
- **F5 — Is an exception the owner's alone?** flow-steps:446 says "the owner's alone"; the clause says
  "an exception under `core.exceptions`", whose default `any-session-recorded` admits any session's
  record. Options: (a) the clause and the key's value; (b) require the owner whatever the value. (b)
  overrides a policy key. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1, v2's clause governs a
  design record; the flow-steps sentence stands for the owner item it describes. A session can
  therefore excuse its own red under the default, which `owner-only-expiring` closes. widens: none · relaxes: none
- **F6 — What is "the patch build's" green?** Options: (a) a `GREEN` record at a SHA containing the
  landed one, whose landing record's `builds` hold a build whose claim's `content-key` equals the
  `patch-key` (`read_claim_body`, TOOL-dPlacedRequest-21); (b) any green descendant. (b) closes a
  red build on an unrelated landing, looser than the clause. RESOLVED (agent, 2026-10-30, delegated):
  (a), rung 1, the clause's "that build's patch". widens: none · relaxes: none
- **F7 — Must an undeclared key's red bind the next push?** Options: (a) leave the hook, the record
  and the patch being what the clause asks; (b) have the hook read `refs/gov/bar-red` undeclared, a
  bounded remote read on every push of every adopter. RESOLVED (agent, 2026-10-30, delegated): (a),
  rung 3, (b) widens a boundary no clause names. widens: none · relaxes: none
- **F8 — Which ceiling bounds a running bar?** Options: (a) `runtime.act-ceiling`, flow-steps:438's
  "the act's ceiling"; (b) `flow.wait-ceiling`, which `deploy.close` uses. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 1, flow-steps:438. widens: none · relaxes: none
- **F9 — How does the post-merge script's ref write pass the record door?** Landed since F1,
  `write_gov_ref` refuses `door — not wired` for every ref under `refs/gov/` but `refs/gov/bar-red`, and
  `post-merge.sh` wires none. Options: (a) wire `gov_record.py door`, found through inline copies of
  `resolve_python` and `resolve_kit_dir`, the file alone standing where the memory-tree kit does not resolve;
  (b) a second exempt namespace in the canonical writer. (b) widens a boundary and moves every copy of that
  block. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, two landed blocks reused. widens: none ·
  relaxes: none
- **F10 — The landed row's deadline against F8.** `item.deploy.core` landed with `deadline =
  "policy.flow.wait-ceiling"`, 72 hours by default, and S7 raises at `runtime.act-ceiling`, 1.5. Options: (a)
  the row's deadline becomes `policy.runtime.act-ceiling`; (b) the row stays, a bound the verb always
  undercuts; (c) S7 waits for `flow.wait-ceiling`. (c) re-opens F8, and (b) states one bound twice with two
  values. RESOLVED (agent, 2026-12-26, delegated): (a), rung 1, flow-steps:438; the key is an `hours` row, a
  type `termination.py` admits. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 13, `gap-deploy-02`, `gap-deploy-10`,
  flow-steps:438 and :451-472, pins C6 and C9, shared interface I9, and scout A's row and disagreements
  3, 4, 6, 10 and 11.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 53, 56, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 106); no scope, design or criterion moved.
- rev-4 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-04 · §2 S12, the preconditions · §3 Edges · §4 Inventory, Files touched · §6 AC11 · §7 · §8 F3 · the ask for the `landing` intake origin is withdrawn and S12 builds it on TOOL-dWellOiledMachine-27's `intake.py`, observed by AC11, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 10, and a hands-off to DEPL-dShippedRelease-69.
- rev-6 · 2026-12-26 · §1, §2 S1, S2, S4 to S8, S10 to S12, §3, §4, §5, §6 AC10, §7, §8 F1, F9 and F10, §10 · re-grounded on HEAD `04fefcde5c`: the lander has five flags, each needing `--slug`, so S4 is the sixth, the post-merge script's new ref write must wire the record door (F9), the landed `item.deploy.core` row has its witness, its outcomes and no stand-in row, so S10 narrows to its deadline (F10), S6 states the backend's printed line, S12 extends the landed `intake.py`, whose help page joins Files touched, the parents read as landed, and line citations become symbols, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-7 · 2026-12-27 · §2 S1 to S4, S7, S9, the preconditions · §3 Edges · §4 The routes, Files touched · §6 the lead, AC2, AC7, AC8 and AC11 · §7 · §8 F4 · the built unit's deviations folded: a refused `--publish` writes no record (2026-12-27-build-DEPL-dShippedRelease-13-deviation-862), the later stamp decides between the ref and the file (2026-12-27-build-DEPL-dShippedRelease-13-deviation-863), the start asked for by name runs under `ci` too (2026-12-27-build-DEPL-dShippedRelease-13-deviation-864), criteria share cases (2026-12-27-build-DEPL-dShippedRelease-13-deviation-865), the verb's exits and clocks (2026-12-27-build-DEPL-dShippedRelease-13-deviation-866), an exception read by the register's functions (2026-12-27-build-DEPL-dShippedRelease-13-deviation-867) and three more files (2026-12-27-build-DEPL-dShippedRelease-13-deviation-868), whose `tools/govkit/usage.toml` trips the two legs §7 gains; 2026-10-30-build-DEPL-dShippedRelease-13-deviation-131 was already carried by §2 S5 and §8 F2.
- rev-8 · 2026-12-27 · §4 Files touched · §7 · the naming pin and the suite budget join the list (2026-12-27-build-DEPL-dShippedRelease-13-deviation-869); `.lexicon.conf` trips the leg §7 gains.

## 10. Reuse audit

The seams extended are `tools/push-main.sh#run_post_merge` for the start, and
`tools/run-gates/post-merge.sh#write_post_merge_record`, `#run_bar` there and its publication step
for the verdict, with `tools/runtime/intake.py#write_intake` for the filing. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names them, and no existing seam holds a verdict by
landed SHA with its publication apart. Scout A's row holds at
`04fefcde5c`, with one correction from the brief: `read_remote_verdict` is TOOL-dWitnessedBar-6 S6 and
S7 is the held reader, though both live in `remote_verdict.py`. The recall probe's hits were this
build's scout records; neither disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "how does a post-merge red reach a landing and who files the patch" --terms "post-merge bar-red GATE_POST_MERGE verdict publication per-sha record patch intake default-branch-red"`
