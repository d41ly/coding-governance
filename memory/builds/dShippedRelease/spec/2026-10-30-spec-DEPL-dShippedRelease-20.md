# DEPL-dShippedRelease-20 — an offered update runs neither `adopt` nor `test.seed`, its order names the adopter's own run of each, and outbox orders are graded

**Status:** CLOSED · rev-5 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 21 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0430@25fe9858 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md](../build/2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md) | research | DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-25 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-20-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1156.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1156.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1157.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1157.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1158.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1158.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1159.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1159.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1160.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1160.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1161.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1161.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1162.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1162.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-20-deviation-1163.md](../build/2026-12-29-build-DEPL-dShippedRelease-20-deviation-1163.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-29-prompt-DEPL-dShippedRelease-20-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-20-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-20-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-20-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-20-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-20-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-20-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-20-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

`kits.offer` runs nothing from the adopter's tree, so the two hooks an update owes, `test.seed` for each
new check and the `adopt` program, stay undone unless something tells the adopter to run them. This unit
gives every attended order one writer, makes the offer's order name the adopter's own run of each hook,
and closes `gap-deploy-05`, outbox orders graded by nothing, with a grader over the receipt's `orders`.
It owns no node; it reads `item.kits.offer`, `item.kits.update`, `item.test.seed` and the `adopt`
program's items.

## 2. Scope (IN)

Landed seams this unit calls and does not build: `tools/govkit/upgrade_steps.py#write_attended_order`
(TOOL-dSafePassage-2 S5, -4 S4), `tools/memory-tree/legacy_ledger.py`'s `seed --all` (TOOL-dWitnessedBar-15
S1, -13 S8) and `tools/playbook/core.py#run_adopt` (TOOL-dLinkedLibrary-8 S3).

- **S1** — One order writer, I18. `render_attended_order(kind, argv, why)` in
  `tools/govkit/govkit.py`, beside `#write_row_order` there, returns one order's text in one shape,
  §4 "The order". `write_attended_order`, TOOL-dSafePassage-2's writer, renders through it in place of the
  text it spells today, its reason, with what the next run does, passed as `why`, so a step's order and a
  hook's order cannot differ in shape. A step's order files through `write_row_order`, the one writer of a
  keyed order; a hook's is a section of the offer's order, S3. Observed by AC3.
- **S2** — The hooks, declared once. `KIT_HOOKS` in `tools/govkit/govkit.py` holds one row per hook, §4
  "The hooks", its reason among the values, and `read_kit_hooks(verb, receipt, deploy)` returns two lists. The
  rows are the hook, argv and reason of each that applies to `install` or `update`, each argv resolved by
  `#resolve_tokens` against the hook kit's `#target_context`, so a per-kit prefix or home reads right. A hook
  whose kit the receipt does not claim has no row, and the notes hold one for that kit, naming it.
  DEPL-dShippedRelease-17 walks these rows. Observed by AC2.
- **S3** — The offer's order. `write_offer_order` (DEPL-dShippedRelease-16 S7) gains one
  `render_attended_order("hook", argv, why)` section per row of `read_kit_hooks("update", …)`, then its notes. The offer
  runs neither: nothing in `update` spawns a hook, so the eighth kind has no site, and §4 "The hooks"
  says why that needs no `OFFER_MODE` row. `adopt` and `test.seed`
  are named in the order by their exact command, `<slug>` and `<id>` left for the owner, since
  `core.py adopt` needs the adoption's build and unit. Observed by AC1 and AC2.
- **S4** — The grader, `check_orders(tree, receipt)` in `tools/run-gates/check-receipt.py`. `check_tree(tree)`
  there grades one tree and answers its exit status, and `main` keeps the fixture arms and the argument, then calls
  it. `check_tree` runs the grader on every tree holding a receipt, before its return for a source-mode receipt and
  before its `DEAD PROBE` return, so an adopter's own bar reads it with no gov checkout and neither return hides it. Each row of the receipt's `orders` takes one state, and each `.md` under
  `.governance/outbox/` no row claims is `unrecorded`, §4 "The states". It prints one `orders:` line
  and one line per `open` or `unrecorded` order. It never moves the exit status, §8 F1; only a row with
  no `path` to read, §4 "The states", is a `MALFORMED` finding, which reds as an engine row's does. Observed by AC4, AC5 and AC6.
- **S5** — The count reaches gov. `read_adopter_reading` (DEPL-dShippedRelease-7 S7) gains
  `orders_open`, the `open` rows of the committed receipt, so gov's `adopters` record shows what an
  adopter owes without a checkout. It is a dash, never a zero, where the receipt's `orders` is no list. The
  reading's `load_committed_receipt` gives the grant's credential helper to its fetch alone, the one git call that asks the
  remote, and its calls over the scratch repository run under `build_step_env`, which holds none, the rule
  DEPL-dShippedRelease-76 set for the offer. Observed by AC7.
- **S6** — `help/offers.md` gains a section "What the offer leaves to you", naming both hooks, and
  `WIRE-INTO-PROJECT.md`'s "The orders `update` leaves under `.governance/outbox/`" names the grader's line.
  Observed by AC8.

## 3. Non-goals (OUT)

- Running either hook: DEPL-dShippedRelease-17's `kits.update-attended`. This unit only names them.
- The `adopt declarations` verb: DEPL-dShippedRelease-28 adds it; S2's row names it.
- Recording `update`'s own order files on the receipt: §8 F2.
- A red on an open order: §8 F1.

### Edges

- **consumes-from** `DEPL-dShippedRelease-16` — `OFFER_MODE`, the census the eighth kind is read against, and `write_offer_order`, whose order S3 extends
- **hands-off** `DEPL-dShippedRelease-17` — `render_attended_order`, the one order writer its walk calls, and `KIT_HOOKS`, the rows it walks
- **consumes-from** external — TOOL-dSafePassage-2 and -4, TOOL-dWitnessedBar-13 and -15, TOOL-dLinkedLibrary-8, each landed at HEAD `04fefcde5c`, and DEPL-dShippedRelease-7's `read_adopter_reading`, reached through DEPL-dShippedRelease-16
- **hands-off** `DEPL-dShippedRelease-75` — `render_attended_order` and `check_orders`, which the `codex-retrust` row must satisfy (review id 85)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- The receipt's `orders` holds `apply`'s rows alone: `hole`, `machine`, `gate-legs`
  (`tools/govkit/govkit.py#_cmd_apply`, `#write_gate_legs`), and `write_gate_legs` says `update` maintains no
  list. `update`'s own orders are files with no row, each named `update-<kind>-`: `conflict`, `withdrawn`,
  `retired-edited`, `render-edited`, `unit` and `attended-step` through `#write_row_order`, and
  `preexisting-red`, `declined-red`, `rollback` and `reverted` beside it.
- `write_attended_order` files `update-attended-step-<slug>.md`, its kind read off `#ATTENDED_ORDER_PREFIX`. No
  reader of its text exists but its own module's docstring, so S1 moves no assertion.
- `#cmd_check` asserts each row's file exists and reds a stale hole order, and it needs a
  gov checkout, so it never runs in an adopter's bar. That is why one adopter's 16 orders, five of them
  rollbacks, were graded by nothing.
- `.governance/outbox/` is ordinarily untracked, as `#_cmd_update` says where it reaps an order, so a clone holds receipt rows with no
  files. A red on an absent file would red every CI clone.
- `tools/run-gates/check-receipt.py#main` takes an optional tree and runs its fixture arms,
  `#check_fixtures`, on every call. It returns early for no receipt, for a source-mode receipt whose rows are
  all unhashed, which is gov's own, and with `DEAD PROBE`, exit 1, for a receipt with no gradeable engine row.
- `check-receipt.py` reads the receipt with no policy and no gov checkout; so does S4.

### The order

```markdown
# Run this in your own session: <kind>

<why>

    <argv, one line, shell-quoted>
```

The shape ends at the command. What the next run does is part of `why`, since it differs by order: a
step's `up` says that the next `update --write` runs the witness first and skips the step once it holds; a
step's `down` says that the next `update --rollback` stops here again where the receipt records the step. No
run reads a witness for a hook, so a hook's `why` promises nothing of the next run.

`kind` is `step` or `hook`. A step's file is `.governance/outbox/update-attended-step-<slug>.md`, slug from
`render_order_slug`. A hook has no file of its own here: it is a section of the offer's order. When
DEPL-dShippedRelease-17 files one, `write_row_order` names it from the kind `attended-hook`.

### The hooks

```python
KIT_HOOKS = (
    ("test.seed", ("install", "update"), "memory-tree",
     ("python", "{kit}/legacy_ledger.py", "seed", "--all"), "<why>"),
    ("adopt", ("install",), "playbook-render",
     ("python", "{prefix}/playbook/core.py", "adopt", "census", "--build", "<slug>", "--unit", "<id>"), "<why>"),
    ("adopt", ("update",), "playbook-render",
     ("python", "{prefix}/playbook/core.py", "adopt", "declarations", "--build", "<slug>", "--unit", "<id>"), "<why>"),
)
```

A row's last value is its reason, `<why>` above, the text `render_attended_order` takes: what the run does and why it is owed.

An update's `adopt` run is `adopt declarations`, the one verb of the program that runs at update
(the design's `kits.update` row keeps `adopt.census` for an install; `flow-steps.md`'s `[adopt]` rows give
declarations both). `adopt declarations` is no verb of `tools/playbook/core.py#run_adopt` until
DEPL-dShippedRelease-28 adds it, and an order naming it before then prints that program's refusal.
`<slug>` and `<id>` stay literal in an order, never resolved. The tokens are `{prefix}` and `{kit}`, each the
hook kit's own at the target. The memory-tree command reads `{kit}`, as that kit's own files land, since an
install may set `kit.memory-tree.kit` and a path by `{prefix}` would then name no file.

Why no `OFFER_MODE` row: a row is keyed by a spawn site, and at this unit nothing spawns a hook.
`update` writes an order. DEPL-dShippedRelease-17's attended verb spawns one through `run_target_argv`,
already `refuse`, and refuses under the mode, so the eighth kind needs no row of its own.

### The states

| State | Meaning |
|---|---|
| `open` | a row whose file is on disk, with no `state = "applied"` |
| `discharged` | a row with `state = "applied"`, the mark `kits.update-attended` writes (DEPL-dShippedRelease-17) |
| `absent` | a row whose file is not on this tree: untracked in a clone, or deleted by the operator |
| `unrecorded` | a `.md` under the outbox no row names: `update`'s own orders and anything else there |

The line: `orders: <o> open · <d> discharged · <a> absent · <u> unrecorded`, zeros included. The short
words stand alone only where nothing is hidden by them:

- `orders: none` — an outbox, no row, and no file. An empty list beside a file no row names prints the counts
  and that file's line, as most installs hold.
- `orders: no outbox` — no outbox and no row. Rows with no outbox, as in a clone, print those words and then
  the counts on the same line.

`orders` that is no list, and a row that is no table, hold no `path` to read, so each is the `MALFORMED`
finding of S4.

### Inventory

Minted: `render_attended_order`, `read_kit_hooks`, `check_orders`, `check_tree`; `KIT_HOOKS`; the state words `open`,
`discharged`, `absent`, `unrecorded`; the row key `state` on an `orders` row; the field `orders_open` on
an `adopters` record. No order file prefix is minted for a hook, "The order" above. Naming cell `py.function`: each OK
by `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, at `04fefcde5c` but for `check_tree`, asked at
the fold (`grade_orders` was asked first and refused).

### Migration

Additive: a row with no `state` reads `open` or `absent`, so every existing receipt grades as it stands.

### Rollout

The grader prints from the first bar after an adopter's update carries it, moving no exit status.

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1, S2
- `tools/govkit/upgrade_steps.py`: `write_attended_order` renders through S1
- `tools/govkit/offer.py`: S3, and each plant of AC1 to AC4 and AC6 as a case of its own leg
- `tools/govkit/adopter_reading.py`: S5, the count and the environment of each git call
- `tools/govkit/selftest.py`: `check_kit_hooks`, the table over the real kits
- `tools/run-gates/check-receipt.py`: S4
- `help/offers.md`, `WIRE-INTO-PROJECT.md`: S6
- `tools/memory-tree/record-kinds.toml`: the `record.adopters` row lists `orders_open`
- `tools/run-gates/README.md`: what the receipt leg grades of the orders
- `help/currency.md`: `orders_open` among what gov keeps of an adopter
- `memory/map/generated/symbols.json`: the symbol map, regenerated over the new functions

### Alternatives rejected

- **A hook row in `OFFER_MODE` now.** The arm joins spawn sites, and a row naming no spawn reds its
  "declared but no longer spawning" half, the failure §4 of DEPL-dShippedRelease-16 measured.
- **Grading in `cmd_check`.** It needs a gov checkout (`tools/run-gates/check-receipt.py`'s docstring
  says so), which is the population that left the orders ungraded.
- **Running the witness of each order in the bar.** A leg would then run a program an order names; the
  join on `state` runs nothing.

## 5. Production-readiness checklist

- security — the grader reads JSON and a directory listing and spawns nothing. An order's argv is gov's
  template with one `{prefix}` or `{kit}`, each validated by `target_context`'s `demand_safe_token`, and it is
  written as text an owner reads, never run here. The adopter reading's local git calls hold no grant, S5.
- perf / scale — one listing per bar.
- error / empty / loading states — `orders: none` and `orders: no outbox` are distinct lines, and neither
  hides a row or a file, §4 "The states"; a malformed row, or `orders` that is no list, is named; no receipt
  keeps today's `SKIP`.
- observability — the `orders:` line prints on every receipt-holding tree; `adopters` records carry
  `orders_open`.
- risks — open orders never red, so an owner who ignores the line loses nothing but the visibility;
  §8 F1 prices that.
- testing — the arms of §7: each case of `offer.py` and each arm of `check-receipt.py` over a scratch tree, and
  `check_kit_hooks` in process over the real kits.
- migration — §4 "Migration".
- user docs — `help/offers.md`, `WIRE-INTO-PROJECT.md`.

## 6. Acceptance criteria

- **AC1** — When `python offer.py --fixture --plant hooks-unrun` runs over a scratch adopter whose
  `core.py` and `legacy_ledger.py` each write a canary when run, the offer of an update lands its branch
  and neither canary exists after it, in the clone or anywhere else.
  Red when: `kits.offer` runs `adopt` or `test.seed` in the adopter's tree.
  fixture: `--stub run-hooks` runs the two argvs from inside the fixture, so each canary is seen to fire.
- **AC2** — When the same run's order `update-offer-<release>.md` is read off the pushed branch by `git
  -C <remote> show`, it holds the exact line for `legacy_ledger.py seed --all` and for
  `core.py adopt declarations`, each at the target's prefix; and under `--plant no-memory-tree` the
  `test.seed` line is gone and one note names the unclaimed kit.
  Red when: an order omits a hook, or names a path the adopter's prefix does not hold.
- **AC3** — When `python offer.py --fixture --plant order-shape` renders a step's order and a hook's
  order through `write_attended_order` and `render_attended_order`, both open with the same heading
  and differ only in `kind`, `argv` and `why`.
  Red when: a second writer spells its own shape.
- **AC4** — When `python tools/run-gates/check-receipt.py <tree>` runs over a fixture tree holding one
  matching engine row, one
  `hole` row with its file, one row with its file gone, one row with `state` `applied` and two
  `update-rollback-*.md` no row names, it prints `orders: 1 open · 1 discharged · 1 absent · 2 unrecorded`
  and one line per open or unrecorded order, and its exit status is unchanged by them.
  Red when: a state is miscounted, or the line is absent on a green tree.
  fixture: built by `python offer.py --fixture --plant orders-graded`.
- **AC5** — When the same command runs over a tree with no outbox it prints `orders: no outbox`; over one
  whose `orders` is empty, `orders: none`.
  Red when: the two read alike, which is an empty population read as coverage.
- **AC6** — When `--plant orders-malformed` plants a row with no `path`, the same command exits 1 naming
  it.
  Red when: a row the grader cannot read counts as `open`.
- **AC7** — When `python adopter_reading.py --fixture --plant orders-open` reads a remote whose committed
  receipt holds two open rows, the `adopters` record's `orders_open` is `2`.
  Red when: the field is absent, or counts a `state` `applied` row.
- **AC8** — When `grep -c test.seed offers.md` runs from the `help` directory it prints at least `1`.
  Red when: the page does not state what the offer leaves undone.

## 7. Gates

`govkit selftest` · `govkit acceptance matrix` · `govkit refusal join` · `recall floor arms` · `policy fixtures` · `receipt sync (installed files match the receipt)` · `memory hygiene` · `offer selftest` · `recall floor`

New arm: tools/run-gates/check-receipt.py · covers AC4 AC5 AC6 · `check_fixtures` gains `check_order_arms`, whose trees `check_tree` grades whole, so each arm reads the exit status too, its failing case a tree with no outbox read as `orders: none` · none
New arm: tools/govkit/offer.py · covers AC1 AC2 AC3 AC4 AC6 · the cases `hooks-unrun`, `no-memory-tree`, `order-shape`, `orders-graded` and `orders-malformed` on the leg `offer selftest`, the failing case of the canaries `--stub run-hooks` · none
New arm: tools/govkit/selftest.py · covers AC2 AC3 · `check_kit_hooks` calls the functions over the real kits: each command is a file its kit ships there, one kit's prefix moves its command alone, an unclaimed kit is one note, and an order is the one shape; its failing case a command that names no file of its kit · none

## 8. Open questions

- **F1 — Does an open order red?** `gap-deploy-05` says "graded by nothing", and an adopter holds 16.
  Options: (a) report only, in the adopter's bar and on gov's `adopters` record; (b) red on any open
  order; (c) red past an age. (b) reds every adopter's landing on the day the kit lands, the failure
  `tools/run-gates/check-receipt.py`'s docstring declines for the `evidence` state, and it blocks a
  landing on an order the operator may have read and declined. (c) sets a bound no record gives. Each
  value of a new policy key would be a new public surface for a rule no clause asks. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3. A grade is a state per order, visible on both sides. widens: none · relaxes: none
- **F2 — Do `update`'s own orders join the receipt?** Options: (a) the grader joins the listing, marking
  them `unrecorded`; (b) `update` writes a row for each. (b) makes `cmd_check`'s existing arm
  (`tools/govkit/govkit.py#cmd_check`) red on any such file an operator deleted after handling it, and on
  every clone of an untracked outbox. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, smallest
  change that names every order. widens: none · relaxes: none
- **F3 — Which `adopt` verb does an update's order name?** The clause says `adopt`; `adopt.census` runs
  "once in a repository" (`flow-steps.md`). RESOLVED (agent, 2026-10-30, delegated): `adopt
  declarations` at update and `adopt census` at install, rung 1, flow-steps' `[adopt]` rows and
  layer-expansions:461. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 20, layer-expansions:460, `gap-deploy-05`,
  scout D's unit 20 row and the brief's I17 and I18.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 75); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §2 S1, S2, S4 and S6, §3, §4, §6 AC4, §8 F2 and F3, §10 · re-grounded on HEAD `04fefcde5c`: the parents landed, so the one order writer renders a landed shape and files through the landed `write_row_order`, the list of orders `update` leaves is re-derived, S4 states the grader's place beside the checker's two early returns, and citations become symbols, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-5 · 2026-12-29 · §2 S1 to S5, §4 The order, The hooks, The states, Inventory and Files touched, §5 security, error states, observability and testing, §7 the arm lines, and the leg line, which gains recall floor, whose guard the symbol map trips · the built unit's deviation records folded, each checked against the pass commit `5fa7b3c3f6`: 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1156 (an order ends at its command, and its reason says what the next run does), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1157 (a hook's row holds its reason, the memory-tree one reads `{kit}`, and `read_kit_hooks` answers rows and notes), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1158 (a hook is a section of the offer's order, with no file name minted), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1159 (the short words print alone only where they hide nothing, and unreadable `orders` are `MALFORMED`), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1160 (`check_tree` grades one tree), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1161 (the plants run on the offer's leg, and the suite reads the table over the real kits), 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1162 (the reading's local git calls hold no grant, and the count can be a dash) and 2026-12-29-build-DEPL-dShippedRelease-20-deviation-1163 (the files Files touched did not name), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-20-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seams extended are `tools/govkit/govkit.py#write_row_order` for the file, landed since the scout read, the
receipt's `orders` list (written by `#_cmd_apply`, read by `#cmd_check`),
`tools/govkit/upgrade_steps.py#write_attended_order` (TOOL-dSafePassage-2 S5), and `tools/run-gates/check-receipt.py`, the one receipt reader an adopter
holds. The scout's record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, says orders exist "but
none naming a hook run", which holds at `04fefcde5c`, so no existing seam fits for the hooks. Recall surfaced `gap-deploy-05`'s register
row and the debt-fold review's finding 11, which counted `adopt` and `test.seed` as a kind the offer's
list missed.

Recall terms used: `python tools/memory-recall/query.py "what target-side code does govkit update run and how is an unattended offer isolated" --terms "govkit update target-side code seven kinds GOVKIT_RERENDER outbox order hooksPath throwaway clone credential"`
