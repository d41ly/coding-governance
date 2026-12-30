# DEPL-dShippedRelease-14 — the landing review, blocking the build's close and never the push

**Status:** CLOSED · rev-9 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 11 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0424@2fe22720 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-13 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-14-deviation-141.md](../build/2026-10-30-build-DEPL-dShippedRelease-14-deviation-141.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-14-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-14-deviation-913.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-deviation-913.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-14-deviation-914.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-deviation-914.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-14-deviation-915.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-deviation-915.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-14-deviation-916.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-deviation-916.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-14-widen-30.md](../build/2026-12-27-build-DEPL-dShippedRelease-14-widen-30.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-27-prompt-DEPL-dShippedRelease-14-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-14-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-14-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-14-fix-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-fix-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-14-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-14-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Nothing reviews a landing (`gap-deploy-06`'s review half). This unit runs the `landing review`
breakpoint TOOL-dDeclaredLoop-19 places, over the landed range, and makes it block `deploy.close` and
never the push. Until dCalibratedLens's Deploy lenses land it runs with the lenses `review.pin`'s landing
pin selects from dFairHearing's catalogue, the diff kind's default lenses, and passes no `preset`. A
landing with no review placed says so in words of its own, so "blocks the close" cannot read as a green
nobody earned.

This unit owns no node. It reads `item.deploy.close`, `item.deploy.notify`, `item.review.pin`,
`item.review.dispose`, `policy-key.review.<stage>` and `record-kind.landing`.

## 2. Scope (IN)

- **S1** — The placement read, `unattended.sh --deploy review <slug> <sha>` over `run_deploy_review(slug,
  sha, root)` in `tools/loop/deploy_items.py` (pin C1). It asks `derive_breakpoints`,
  through `tools/loop/breakpoints.py#read_breakpoints` (TOOL-dDeclaredLoop-19 S1), for a row whose disposer
  is `reviewer` and whose position is before `item.deploy.notify`: the `landing review` row `review.deploy` or
  an owner's placed request writes, or the `breakpoint` row a `review.breakpoints` member writes. No row sets the
  landing record's `review` field to `not-placed · review.deploy=<value>` through `set_landing_field`,
  prints that line and exits 0. A row fires it through `--trigger <slug> --subject landing:<sha> --cause
  <cause>` (TOOL-dDeclaredLoop-20 S2), admitted on the landed run by S8, `<cause>` the row's, sets `review` to `pending`, prints the pin
  of S3 and exits 3, so the walk of DEPL-dShippedRelease-4 holds at the breakpoint, before
  `deploy.notify`. Observed by AC1, AC2, AC3.
- **S2** — The close term, `check_landing_review(slug, sha, root)` in `deploy_items.py`, a fourth term of
  `deploy.close` beside `check_unleased`, `check_released` and `check_core_settled`
  (DEPL-dShippedRelease-4 S11), reading the record's `review` field through `read_landing`. `pending`
  fails, the close printing `held · check_landing_review · pending`. `not-placed · …` passes and
  prints `landing review — <sha8> · not placed · <value>`, a line that is never `clean`, `green` or
  `passed`. `disposed · …` passes. Any other value fails, so a forged or absent field is held and not
  read as reviewed. Observed by AC1, AC2.
- **S3** — The pin, `read_landing_pin(sha, root)` in `tools/workflows/review_pin.py`, reached as `python
  review_pin.py --landing <sha>` beside its `--subject` form (TOOL-dFairHearing-3 S8), which that parser
  requires today, so the two become one required choice. It prints one
  JSON line of harness arguments: `kind` `diff-review`, `base` the landed merge's first parent (§8
  F1), `head` `<sha>`, and `reviewDir`. It passes no `preset`, because `preset` is refused on
  `diff-review` (TOOL-dFairHearing-2 AC1), and it prints `lenses` beside them: `diff defaults · no
  Deploy lens` while no row of `tools/workflows/lenses.toml` names the literal `landing` in `presets`,
  `Deploy` once one does. Observed by AC4.
- **S4** — The disposal: the `landing record` route `review.dispose` declares and leaves unarmed
  (TOOL-dDeclaredLoop-20 §3), the outcome `intake` of the landed `item.review.dispose` row. `python deploy_items.py dispose-landing <sha> <report>` reads the review
  record's confirmed findings and files each through `write_review_patches(slug, sha, findings)`,
  `python intake.py file --origin landing --build <slug> --sha <sha>` with the canonical text
  `landing-review <sha> <finding id>`, the post-close row DEPL-dShippedRelease-13 §4 states.
  `tools/runtime/intake.py#write_intake` keys its refusal of a landing on the build, the sha and the text,
  where DEPL-dShippedRelease-13 S12 built it on the build and the sha, so one landing files one patch request
  per text. The disposal then sets `review` to `disposed · <n> finding(s) · <report path>`. A second run files
  nothing. A report whose `## Verdict` line is absent is refused, exit 2, and `review` stays `pending`. Observed by AC5, AC6.
- **S5** — The record reaches the tree: the review record under `memory/builds/<slug>/reviews/` joins
  the paths `run_records_landing` stages (DEPL-dShippedRelease-4 S7), so it rides the records landing
  `run_unlease` drives. Observed by AC6.
- **S6** — The walk's order. A breakpoint is no `[[item]]` row, so `run_deploy_items`
  (DEPL-dShippedRelease-4 S1) gains one step: it runs `--deploy review` ahead of `item.deploy.notify` on
  every walk that reaches that item, whatever `review.deploy` reads, and reads no `derive_breakpoints` row
  itself, since S1's verb alone writes `not-placed`. The breakpoint's name and its place are read from
  `STAGE_REVIEWS` in `tools/loop/breakpoints.py`, and its verb is the constant `REVIEW_VERB` of
  `tools/loop/deploy_items.py`. The step stands in the one place flow-steps:494 puts the review, between
  `item.deploy.recommend` and `item.deploy.notify`. Observed by AC3.
- **S7** — The docs: `help/deploy.md` states when a landing review runs and what `not-placed` means;
  `tools/workflows/README.md` states `--landing`; `tools/unattended/VERBS.template.md`, rendered to
  `memory/guides/UNATTENDED-VERBS.md`, states `--deploy review` and `dispose-landing`. NOT OBSERVED by
  a criterion: prose, read by the memory hygiene leg at the close.
- **S8** — The finished run (§8 F6). `tools/unattended/unattended.sh#run_trigger` refuses a finished run through
  `#refuse_if_terminal` there, its check 26, and a run whose landing the default branch holds reads finished, so
  S1's call would never fire. `run_trigger` passes that guard for one subject form alone, `landing:<sha>` where
  `read_landing` answers a record whose `builds` names the slug; every other subject on a finished run is refused as
  today. Observed by AC7.
  **Readers:** by name: `run_trigger` alone · by value: `run_deploy_review`, whose stop on a non-zero exit is unit
  79 S2's.

**Build-run preconditions**, each parent landed at `04fefcde5c`: `derive_breakpoints` (TOOL-dDeclaredLoop-19), `--trigger` and
`review.dispose` (TOOL-dDeclaredLoop-20), `review_pin.py` (TOOL-dFairHearing-3), `lenses.toml`
(TOOL-dFairHearing-13), `intake.py` (TOOL-dWellOiledMachine-27) with the `landing` origin
DEPL-dShippedRelease-13 S12 adds, `read_landing` and `set_landing_field` (DEPL-dShippedRelease-1), the
close and `run_unlease` (DEPL-dShippedRelease-4).

## 3. Non-goals (OUT)

- The Deploy lenses themselves, a `landing` literal in `PRESETS` or a landing record as a harness
  subject kind: dCalibratedLens's and dFairHearing's.
- A per-build opt-in for `review.deploy`. TOOL-dDeclaredLoop-19 S2 gives Design alone one;
  `review.deploy = "owed"`, a `review.breakpoints` member naming `item.deploy.notify`, or an owner's request
  placed as a `landing review` breakpoint (TOOL-dPlacedRequest-5) places it.
- Blocking the push. `closing-review-recorded`, the `DOD_CORE` handle `tools/unattended/unattended.sh#verb_close`
  grades, is the pre-push review and is unchanged; it maps to `item.build.ratify`, not to this breakpoint.
- Holding the `landed` notice: it rode the push (TOOL-dWellOiledMachine-60 S2), so dependents hear of a
  landing before its review ends, and a finding enters as a patch build.
- A `[[stand-in]]` row for the lenses, §8 F4.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing` and `set_landing_field`, the subject of the review and its `review` field
- **consumes-from** `DEPL-dShippedRelease-4` — `run_unlease`, whose records landing carries the review record, and the close terms beside which `check_landing_review` runs
- **consumes-from** external — TOOL-dDeclaredLoop-19's breakpoint, -20's trigger and disposal, TOOL-dFairHearing-3's `review_pin.py` and -13's `lenses.toml`, TOOL-dWellOiledMachine-27's `intake.py`, each landed at `04fefcde5c`, and the `landing` origin DEPL-dShippedRelease-13 S12 adds to it
- **hands-off** external — dCalibratedLens's Deploy lenses, which end this unit's stand-in when a `lenses.toml` row names `landing`
- **hands-off** `DEPL-dShippedRelease-51` — `read_landing_pin`, whose `base` that unit reads from `landing_prior_tip` (review id 29)
- **hands-off** `DEPL-dShippedRelease-52` — `read_landing_pin`, whose second-node reading that unit derives (review id 71)
- **hands-off** `DEPL-dShippedRelease-60` — `run_deploy_review`, which that unit gives its first step (review id 4)
- **hands-off** `DEPL-dShippedRelease-73` — `check_landing_review`, whose pass that unit re-derives (review id 82)
- **hands-off** `DEPL-dShippedRelease-78` — the re-walk, which the minors batch repairs (review ids 83)
- **hands-off** `DEPL-dShippedRelease-79` — the `review` value table and its Migration sentence, which that unit extends (review id 1)
- **hands-off** `DEPL-dShippedRelease-80` — S1's row read, which that unit makes the `unfired` arm (review id 28)
- **hands-off** `DEPL-dShippedRelease-83` — `dispose-landing`'s value, whose path that unit confines (review id 29)
- **hands-off** `DEPL-dShippedRelease-85` — `dispose-landing`'s `<n>`, which that unit derives (review id 88)
- **hands-off** `DEPL-dShippedRelease-90` — `dispose-landing` and `read_landing_pin`, which that unit's stamp and term read (review id 4)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 20, 75, 97)
- **hands-off** `DEPL-dShippedRelease-108` — S6's step, built with no row condition as that unit's S1 asks, whose default that unit proves through the real walk (round-3 id 1)
- **hands-off** `DEPL-dShippedRelease-109` — `read_landing_pin`, reached by the door S3 names (round-3 id 2)
- **hands-off** `DEPL-dShippedRelease-110` — `dispose-landing` and S4's order (round-3 id 29)
- **hands-off** `DEPL-dShippedRelease-113` — `dispose-landing` and S5's records landing (round-3 id 3)
- **hands-off** `DEPL-dShippedRelease-114` — AC6, whose plant this unit restates (round-3 id 22)
- **hands-off** `DEPL-dShippedRelease-116` — `write_review_patches`, which takes the rows (round-3 id 30)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 12)
- **hands-off** `DEPL-dShippedRelease-133` — S4's `dispose-landing` and its field (round-4 id 23)
- **hands-off** `DEPL-dShippedRelease-144` — S5's records landing and S4's value, which the batch reads (round-5 ids 9, 45)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `KINDS` is `['diff-review', 'spec-audit']` and a value outside it is refused
  (`KINDS` in `tools/workflows/tier2-review.template.js`). A landing is neither a spec nor a design document,
  and a non-spec `spec-audit` subject reads as a design document (`designRecordAudit` there). `preset` on a
  `diff-review` throws.
- `review.<stage>` allows `off`, `opt-in`, `owed` and `owed-above-tier`, with `opt-in` for every stage
  but Build (the `review.<stage>` row of `tools/policy/catalogue.toml`).
- From TOOL-dDeclaredLoop-19 S2: at the four stages but Design, "`opt-in` places nothing until
  `review.breakpoints` names the boundary". `STAGE_REVIEWS` in `tools/loop/breakpoints.py` puts the landing
  review before `item.deploy.notify`.
- The role row of a `diff-review` run is `closing-review` (`tools/roles/workflows.toml`).
- `run_trigger` prints one JSON line and writes no row; its causes are `owed`, `opt-in`, `recommendation` and
  `placement`, and the two a landing row carries are `owed` and `placement`.
- No row of `tools/workflows/lenses.toml` names `landing`, and dCalibratedLens is specced and unbuilt.

### The field

```
review: pending
review: not-placed · review.deploy=opt-in
review: disposed · 2 finding(s) · memory/builds/<slug>/reviews/<record>.md
```

| Field value | `check_landing_review` | `deploy.close` prints |
|---|---|---|
| `not-placed · <value>` | passes | `landing review — <sha8> · not placed · <value>` |
| `pending` | fails | `close — <slug> · held · check_landing_review · pending` |
| `disposed · …` | passes | nothing beyond the disposal line |
| anything else | fails | `… · check_landing_review · unreadable field` |

### The range

`<sha>^1` is the advertised tip the merge was prepared on, so `<sha>^1..<sha>` is the landing's
own diff (`tools/push-main.sh#check_prepared_merge`, and the parents `#write_prepared_merge` there gives it). A
second node reads it from the graph, the same first parent `read_landing_outcome` derives there
(DEPL-dShippedRelease-12 S8).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `run_deploy_review`, `check_landing_review`, `write_review_patches` | functions, `deploy_items.py` | `py.function`, each OK by `--suggest` at `04fefcde5c` |
| `read_landing_pin` | function, `review_pin.py` | `py.function`, OK |
| `--deploy review`, `dispose-landing`, `--landing` | verb and flags | none |

### Migration

None. A record written before this unit reads `pending`, and DEPL-dShippedRelease-1's records carry it
from their first write, so `--deploy review` is the first thing to move it.

### Rollout

At the default `review.deploy`, `opt-in`, this is one printed line per landing and no review.

### Files touched (estimate)

- `tools/loop/deploy_items.py`: S1, S2, S4, S6
- `tools/loop/deploy_fixture.py`: the cases of §6
- `tools/workflows/review_pin.py`: S3
- `tools/workflows/README.md`: S7
- `tools/unattended/unattended.sh`: the verb, S5's path, S8
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: S7
- `help/deploy.md`: S7
- `tools/runtime/intake.py` and `help/runtime.md`: S4's refusal per text
- `tools/loop/kit.toml`: the kit S3's pin is read from, in `resolves`
- `tools/govkit/usage.toml`: the `dispose-landing` command `help/deploy.md` gives
- `tools/unattended/unattended.test.sh`: the rows of the `review` verb and of a finished run's refusals
- `tools/loop/README.md`: the walk's step, the disposal and the close term
- `memory/map/generated/symbols.json`, which the hook renders

### Alternatives rejected

- **A new harness kind, `landing`.** Rejected: it changes `KINDS`, the record-kind vocabulary and the
  review key for a subject a diff already expresses, and it is dFairHearing's surface. Test:
  the `KINDS` refusal of `tier2-review.template.js`, which any third kind must pass.
- **`spec-audit` with the landing record as a design subject.** Rejected: its `SPEC_LENSES` read a
  document for design coherence and nothing here is one. Test: `designRecordAudit` there.
- **Blocking `deploy.notify` as the breakpoint's position reads.** Rejected as a guarantee: the notice
  has already gone, and the position stays only because the items after it wait. Test:
  TOOL-dWellOiledMachine-60 S2, S3.
- **Reading `not-placed` as a pass with no line.** Rejected by `[gate]`: an empty population read as
  coverage. Test: AC1.

## 5. Production-readiness checklist

- security — `read_landing` treats the field as a claim, and a value outside the table fails. Findings
  reach `intake.py` as text with its own redaction (TOOL-dWellOiledMachine-4).
- perf / scale — one policy read per landing unless a review is placed; a placed review is the harness's
  cost, on the same fan-out ceilings.
- error / empty / loading states — not placed, pending and disposed are three distinct lines; a report
  with no verdict is refused.
- observability — `review` on the landing record, printed by `read-landing`.
- risks — a build under `owed` whose review never runs holds its lease and its close: the walk's exit 3
  says so at each beat, and the lease ages to `stale` as any live one does.
- testing — `deploy_fixture.py` cases, the pin's among them, over the shipped catalogue, which holds no Deploy
  lens, and a copy whose catalogue holds one.
- migration — none.
- user docs — `help/deploy.md`, `tools/workflows/README.md`.

## 6. Acceptance criteria

The `review-` cases below run in the worlds of `engine-landed`, `engine-two-runs-queue`, `engine-walk` and
`core-routes`, which hold every check, each named by its criterion. `--case` takes each `review-` name through
`tools/loop/deploy_fixture.py#CASE_NAMES`, which runs the world it maps to.

- **AC1** — When `python deploy_fixture.py --case review-not-placed` runs `--deploy review` at the default
  `review.deploy`, `read-landing` prints `review<TAB>not-placed · review.deploy=opt-in`, the close prints
  `not placed` and passes the term, and neither output holds the word `clean`.
  Red when: "blocks the close" reads as a green with no review placed.
- **AC2** — When `python deploy_fixture.py --case review-owed` plants `.governance/policy.toml` with
  `review.deploy = "owed"`, the landing stands on the remote and `--deploy review` exits 3. The close, asked in
  the case's own process with its lease term `check_unleased` planted true, exits 3 printing
  `held · check_landing_review · pending`; a disposed field lets it pass; a planted `review: lgtm` holds it.
  Red when: the review blocks the push, or a close passes with the review pending.
- **AC3** — When `python deploy_fixture.py --case review-values` plants each of `off`, `opt-in`, `owed` and
  `owed-above-tier` with a Tier-2 spec and with none, `owed` in both and `owed-above-tier` with the Tier-2
  spec fire `--trigger`, cause `owed`, and no other does, and a `review.breakpoints` member naming
  `item.deploy.notify` fires it under `off`, cause `placement`; the walk reaches the verb after `deploy.recommend` and before `deploy.notify`.
  Red when: a value places a review `derive_breakpoints` did not.
- **AC4** — When `python review_pin.py --landing <sha>` runs in the world of `core-routes`, by the shipped
  `review_pin.py`, whose `lenses.toml` holds no row naming `landing`, it prints `diff-review`, a `base`
  equal to `git rev-parse <sha>^1`, no `preset` key and `diff defaults · no Deploy lens`, and exits 0; a copy
  beside it whose catalogue holds a `landing` row prints `Deploy`.
  Red when: a tree with no Deploy lens fails to pin, the clause's seen-on case, or `preset` is passed.
- **AC5** — When `python deploy_fixture.py --case review-disposed` plants a report with two confirmed
  findings, `python deploy_items.py dispose-landing <sha> <report>` files two intakes with two keys, one per
  text, on a landing whose red filed its own already, and a second run files none; a report
  with no `## Verdict` line exits 2 and `review` stays `pending`.
  Red when: a finding files nothing, or a re-run files twice.
- **AC6** — When `python deploy_fixture.py --case review-clean` runs `--deploy review`, `--deploy unlease` and
  `--deploy close` by name, on a build whose planted report reads `## Verdict: CLEAN`, `review` reads
  `disposed · 0 finding(s)`, the report is on the default branch in the one records
  landing that carries the build's transition into `landed`, which `deploy.unlease` drives before `deploy.close`
  is asked, and `deploy.close` then exits 0, printing the build `closed`.
  Red when: a clean review holds the close, or its record stays off the tree.
- **AC7** — When `python deploy_fixture.py --case review-trigger-landed` runs the real `unattended.sh --trigger fixture
  --subject landing:<sha> --cause owed` on a build whose landing the default branch holds, it exits 0 and its
  one line reads `"trigger": "owed"`; the subject `closing`, and a `landing:` SHA whose record names another
  build, each exit 1 with check 26.
  Red when: a landed build's review never fires, or a finished run is opened to any other review.

## 7. Gates

`memory hygiene` · `unattended kit gate` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit version markers` · `recall floor` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `spawn-guard self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC5 AC6 AC7 · the `review-` names in the worlds of `engine-landed`, `engine-two-runs-queue`, `engine-walk` and `core-routes`, the failing case `review-not-placed` staged against `check_landing_review` passing `pending` · none

New arm: tools/loop/deploy_fixture.py · covers AC4 · the pin in the world of `core-routes`, by the shipped kit with no `landing` row and by a copy that holds one, the failing case a planted `preset` key in the landing pin · none

New arm: tools/unattended/unattended.test.sh · covers AC7 · the rows of the `review` verb with leases off and of a finished run's refusals, the failing case a finished run that fires the subject `closing` · none

## 8. Open questions

- **F1 — What is the review's subject?** `review.pin` "pins the artifact: ... or the landing record"
  (flow-steps:570). Options: (a) `diff-review` over `<sha>^1..<sha>`, the landing's diff, its record
  read beside it; (b) a new subject kind `landing`; (c) `spec-audit` with the record as a design
  subject. (b) changes dFairHearing's closed `KINDS` and (c) reads a landing for design. RESOLVED
  (agent, 2026-10-30, delegated): (a), rung 3, reuse of the harness as it stands. widens: none · relaxes: none
- **F2 — Which lenses, given `review.pin` passes no landing preset?** The clause says "the preset
  `review.pin` passes", and TOOL-dFairHearing-3 S8 maps spec and design subjects only, with `preset`
  refused on `diff-review` (scout A disagreement 12). Options: (a) pass no `preset`: the diff kind's
  default lenses are the catalogue's, drawn from `lenses.toml`; (b) add a `landing` literal to
  `PRESETS`, a parent's surface, with no lens to put in it. The clause's intent is "the catalogue's
  lenses until the Deploy ones land", which (a) holds. RESOLVED (agent, 2026-10-30, delegated): (a),
  rung 3, deviation 141. widens: none · relaxes: none
- **F3 — What does the default `review.deploy` block?** `opt-in` places nothing (scout A disagreement
  13). Options: (a) a distinct `not-placed` state that passes the term and prints; (b) raise the
  default to `owed`, a catalogue default this unit does not own; (c) pass silently. (b) is the
  owner's key and (c) is the vacuous green. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3,
  `[gate]`. widens: none · relaxes: none
- **F4 — Is the Deploy-lens stand-in a `[[stand-in]]` row?** The brief asks one where a clause names a
  stand-in, and TOOL-dDeclaredLoop-13 S8 reds a row naming no row item or another owner. No item of
  the five programs is dCalibratedLens's Deploy lens: `review.lens` is dFairHearing's and `deploy.recommend`
  dDeclaredLoop's. Options: (a) the catalogue's absence of a `landing` row is the stand-in, printed by
  S3; (b) an invented item. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1,
  TOOL-dDeclaredLoop-13 S8's red rule leaving no other. widens: none · relaxes: none
- **F5 — When does the review run, given the notice has gone?** Scout A disagreement 14. Options: (a)
  at the breakpoint's position, holding the items after it, with the notice already sent; (b) after
  `deploy.unlease`, holding only the close. (b) closes the mailbox and tombstones before the review, so
  its record would need a second records landing. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1,
  flow-steps:494. widens: none · relaxes: none
- **F6 — How does a landing fire `--trigger`, which refuses a finished run?** The landed verb refuses one through
  `refuse_if_terminal`, and a run reads finished once the default branch holds its landing. Options: (a) the
  guard passes for the subject `landing:<sha>` of the run's own landing record; (b) `run_deploy_review` reads the
  bounds and prints the line itself; (c) the trigger fires before the push. (b) gives the review policy a second
  reader, which TOOL-dDeclaredLoop-20 S2 made one, and (c) reviews a landing nobody has made. `--trigger` writes
  no row, so (a) re-opens nothing in a finished record. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3.
  widens: none · relaxes: check 26 for that one subject form

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 14, flow-steps:441-442, :494-495 and :574,
  `gap-deploy-06`'s review half, and scout A's row and disagreements 12, 13 and 14.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 51, 52, 60, 73, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 79, 80, 83, 85, 90, 106); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 108, 109, 110, 113, 114, 116, 125); no scope, design or criterion moved.
- rev-5 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 133); no scope, design or criterion moved.
- rev-6 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 144); no scope, design or criterion moved.
- rev-7 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `spawn-guard self-test`, whose guards Files touched's `tools/unattended/unattended.sh` and `tools/workflows/review_pin.py` trip, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-8 · 2026-12-26 · §2 S1, S3, S4 and new S8, §3, §4, §6 AC3 and new AC7, §7, §8 F6, §10 · re-grounded on HEAD `04fefcde5c`: the parents read as landed, S1 asks the landed `read_breakpoints` by position and names the owner's placed request, the landed `--trigger` refuses a finished run, so S8 admits a landing's own subject (F6), AC3 states which values fire, the `landing` origin is unit 13 S12's, versions are the lander's to mint, line citations become symbols, and the leg line gains the leg `tools/workflows/review_pin.py` trips, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §6 AC7: the fixture build is `fixture`, since the slug grammar refuses the two-letter `fx`.
- rev-9 · 2026-12-27 · §1, §2 S4 and S6, §3 Edges, §4 Files touched, §5 testing, §6 the lead, AC2, AC4, AC5 and AC6, §7 · the built unit's deviation records folded, each checked against the pass commit `7f9333b005`: 2026-10-30-build-DEPL-dShippedRelease-14-deviation-141 (the landing pin selects the diff kind's default lenses and passes no `preset`, which §2 S3 and §8 F2 already carried), 2026-12-27-build-DEPL-dShippedRelease-14-deviation-913 (the walk runs the review's verb whether or not a row places one, so the edge to DEPL-dShippedRelease-108 hands off no row condition), 2026-12-27-build-DEPL-dShippedRelease-14-deviation-914 (the intake refuses a landing's patch per text), 2026-12-27-build-DEPL-dShippedRelease-14-deviation-915 (the files more the change needs, whose `tools/govkit/usage.toml` trips the two legs §7 gains), 2026-12-27-build-DEPL-dShippedRelease-14-deviation-916 (the criteria's names answer in worlds that stood, and the pin is checked in `core-routes`; `review-clean` runs `unlease` by name, so AC6 states the transition where that case finds it). No status, and no criterion's label, moved.

## 10. Reuse audit

The seams, each landed, are `tools/loop/breakpoints.py#read_breakpoints` and
`tools/unattended/unattended.sh#run_trigger` (TOOL-dDeclaredLoop-19, -20) for placing and
firing, `tools/workflows/review_pin.py#derive_pin` (TOOL-dFairHearing-3) for the pin, the `review.dispose` landing route
TOOL-dDeclaredLoop-20 declares unarmed, and `tools/workflows/tier2-review.template.js` for the run. The scout's
record, `2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names them, and no existing seam holds a
build's close on a review of what it landed. Scout A's row holds at `04fefcde5c`. The recall probe's hits were this build's records, and neither
disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "what review runs after landing and what does it block" --terms "landing review breakpoint review.deploy opt-in review.pin preset diff-review lenses deploy close"`
