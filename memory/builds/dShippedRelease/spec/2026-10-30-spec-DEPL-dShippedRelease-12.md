# DEPL-dShippedRelease-12 — the landing queue, the landing turn, and the lander's outcome record

**Status:** CLOSED · rev-7 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams deployer · order 6 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0422@c488c531 whole
**Carries:** node:item.deploy.land
**Carries:** node:policy-key.landing.order

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md](../build/2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md) | research | DEPL-dShippedRelease-11 DEPL-dShippedRelease-27 DEPL-dShippedRelease-30 |
| [2026-10-30-build-DEPL-dShippedRelease-12-deviation-121.md](../build/2026-10-30-build-DEPL-dShippedRelease-12-deviation-121.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-12-1-acceptance-ledger.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-824.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-824.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-825.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-825.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-826.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-826.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-827.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-827.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-828.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-828.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-829.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-829.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-830.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-830.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-deviation-831.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-deviation-831.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-12-widen-12.md](../build/2026-12-26-build-DEPL-dShippedRelease-12-widen-12.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-26-prompt-DEPL-dShippedRelease-12-1-prompt-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-12-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-12-2-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-12-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-12-fix-brief.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-12-fix-brief.md) | research | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-12-fold.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-12-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Landing order among verified builds is undefined, the first landing silently stales the others'
verdicts, and no queue exists: the turnstile is a host semaphore `push-main.sh` never takes
(`gap-flow-08`). One landing turn at a time across nodes, taken by compare-and-swap, landed since as the
landing ticket, which orders no waiter. This unit builds the queue, ordered as `landing.order` says, and
fences the turn into the push. It also closes `gap-deploy-09`'s gated half: exit 0
covers three landings and exit 1 many refusals, so a reader must scrape lines, and the lander now
writes one outcome record by SHA.

## 2. Scope (IN)

- **S1** — The queue, `refs/gov/landing-queue/<branch>`, one ref whose commits are its entries, each
  built by `build_gov_commit` and written by `write_gov_ref` (TOOL-dPlacedRequest-11), both reached
  through the sourced unattended driver, as `tools/loop/breakpoints.py#run_sourced` reaches it, with the
  keys `slug`, `tree`, `sha` and `fleet-tag`. `write_queue_entry` appends one when a build first
  reaches `deploy.land`, unless one for that slug and tree is present; a lost compare-and-swap
  re-reads and retries once. Chain position is the only order: no clock is read (§8 F3). Observed by
  AC1.
- **S2** — The order, `derive_landing_queue(root)` in `tools/loop/deploy_items.py`, under
  `read_policy_value("landing.order", root)`, the literal call the reader-coverage arm counts. An
  entry is skipped, keeping its place, while its build lease reads neither `live` nor `held` in
  `--claims`, while its slug reads `landed`, `withdrawn` or `superseded`, or while a parent of it is not
  `landed`. Those states are `derive_parent_state`'s (DEPL-dShippedRelease-11), the table
  `read_parent_state` calls, asked at one advertised tip the queue reads once. A build is judged once, by
  its newest entry, its lease first, and its parents are read off its README at the commit it queued, or at
  that tip where the commit does not read here. The values are §4 "The values".
  Observed by AC2, AC3 and AC4.
- **S3** — Admission, `check_landing_admitted(build, root)` and `python deploy_items.py admit --slug
  <slug>`, exit 0 admitted, 3 not yet, naming the head and the value. The head is the first entry
  not skipped, and its build is admitted. Where there is no head, a build skipped for its lease or its end
  is admitted too, since it would wait for nobody, and one whose parent has not landed is not. `owner-orders` raises the
  `landing-order` item once per build through `tools/runtime/owner_items.py#raise_owner_item`, a word
  added to `OWNER_ITEM_KINDS` there, options `land-next` and `hold`, recommended `hold`, and admits only a
  build whose item disposes `land-next`. Observed by AC3 and AC4.
- **S4** — The turn, landed as the landing ticket and narrowed here (§8 F6).
  `tools/push-main.sh#run_ticket_take` takes `refs/gov/landing-ticket/<branch>` for one landing a branch,
  waits for a live holder and exits 6 past the wait, nothing pushed, and the EXIT trap alone drops it
  through `tools/push-main.sh#remove_landing_ticket`, since `INT` and `TERM` resume over a push in flight.
  What is left: `--land` keeps the ticket on a failure, so `run_deploy_land` runs `push-main.sh --release
  --slug <slug>` on `refused`, and a build returning to Test holds the branch from nobody. Observed by AC5
  and AC6.
  **Readers:** by name: `tools/push-main.sh`'s two traps, the EXIT trap also calling
  `write_landing_outcome` with the exit before it drops the ticket (S7), the signal trap unchanged · by value: `cmd_release`, which this
  unit gains as a caller and does not move.
- **S5** — The fence (§8 F1). The landing push under `--slug` gains a fourth lease:
  `tools/push-main.sh#write_effect_push` carries `--force-with-lease=<ticket ref>:<ticket tip>` and
  `<renewed ticket>:<ticket ref>` beside its landed branch, lease and mail refspecs, the renewed ticket
  built by `build_ticket_commit`, factored out of `run_ticket_take`, and passed through
  `check_push_door`, so a stale holder's push is rejected whole. A re-push of an unchanged tip sends no
  command, hence the renewal. `tools/push-main.sh#derive_push_failure` reads the ticket after the lease,
  names its new holder and answers `race`, never `unfenced`. Observed by AC7.
  **Readers:** by name: `write_effect_push` and `derive_push_failure`, both landing paths · by value:
  `tools/push-main.test.sh`'s fenced-push and ticket cases, which count the refspecs sent.
- **S6** — The lander's admission. `cmd_land` and the attended landing given `--slug` run
  `check_landing_admitted` before `run_ticket_take` and exit 5 on 3. An exit 5 first reads the ticket
  and sets `TICKET_DROP`: `--prepare` may have left this build the ticket, and the queue's head would wait
  on a build the queue holds back. With `RUN_CLAIMS` off, with no `--slug`, or with no loop kit beside the lander, each prints
  one `push-main: no landing turn — <why>` line and lands as before.
  `tools/push-main.sh`'s header states exit 5, a code it does not use today. Observed by AC8.
- **S7** — The outcome record (I8). `write_landing_outcome` writes
  `<git common dir>/gov/landing-outcome/<sha>` from the EXIT trap, on every exit past argument parsing but
  the class `argument`: `class`, `landing_prior_tip`, `allow`, `bar`, `remote-before` and `remote-after`. The
  classes are §4 "The classes". `landing_prior_tip` is `R` in `cmd_land` or `was` in the attended path, the
  tip before the push, since `<current default>..HEAD` is empty once pushed. On the class `nothing-pushed` it
  is instead the prior tip the SHA's earlier record names, where one names a tip other than the SHA, since a
  second attempt replaces the record and the tip it reads is the landed SHA; `remote-before` still holds the
  tip this run read. Exit codes keep their meanings. Observed by AC9.
- **S8** — The reader, `read_landing_outcome(sha, root)` in `tools/loop/deploy_items.py` and `python
  deploy_items.py outcome <sha>`. Where the local record is absent, on a second node, it derives from
  the remote: the SHA on the tip reads `landed-ungated`, with `landing_prior_tip` the SHA's first
  parent; neither present reads `nothing-pushed`. Observed by AC10.
- **S9** — The item armed. `run_deploy_land(build, root)` and `python deploy_items.py land --build
  <slug>` enqueue, run the lander with `GOV_PUSH_MAIN_MAX_RETRIES=1`, whose own call of
  `check_landing_admitted` (S6) is the one admission, and route by class per §4.
  The `[[stand-in]]` row for `item.deploy.land` leaves `tools/loop/loop.toml`, and its landed `[[item]]`
  row gains the outcome `held`, routed to itself and listed in `waits`, beside the six it declares, whose
  `already-held` is the class `nothing-pushed`. A `WAIT_KINDS` row `landing-turn` in
  `tools/runtime/waits.py`, `on` the ticket ref, one ref being all a wait names, wake none, outcome
  `owner-item`, deadline `leases.expiry-hours`. Observed by AC11.
- **S10** — The key. The `landing.order` row of `tools/policy/catalogue.toml` gains `summary` and
  `usage`, values and default untouched, `policy.py lists --write` drains it from
  `tools/policy/unsummarised-keys.txt`, and `help/reference/policy.md` re-renders with the key's anchor, so
  the row `policy:landing.order` leaves `memory/project/docs-undocumented.txt`, which
  `tools/govkit/docs_leg.py` reds while it stays. Observed by AC12.
- **S11** — The docs: `help/loop.md` gains the queue and the classes, and `help/landing.md`, which states
  the ticket and exit 6, gains exit 5, the fence and the release on `refused`. NOT OBSERVED as behaviour:
  prose.

## 3. Non-goals (OUT)

- The landing record, which reads the outcome: DEPL-dShippedRelease-1.
- `deploy.core` and the post-merge bar: DEPL-dShippedRelease-13.
- The notice and the beat in the push: TOOL-dWellOiledMachine-60 and TOOL-dPlacedRequest-15, both
  landed, the two refspec sets S5 joins.
- The ticket's own rules, its life, its wait and `--release`: TOOL-aQueuedLanding-1, which leaves the order
  among verified builds to this unit.
- Plan priority. Its field is dRankedPlan's, outside this build's closure (§8 F4).
- The turnstile. It is a host semaphore of `tools/run-gates/run-gates.sh` and stays untouched.
- `gap-deploy-09`'s adapter half, routing a class to an item: the record is the interface, and each
  route is the reader's.

### Edges

- **consumes-from** `DEPL-dShippedRelease-11` — `derive_parent_state`, the table `read_parent_state` calls, without which the queue could admit a build whose parent has not landed
- **hands-off** `DEPL-dShippedRelease-1` — `read_landing_outcome` and `landing_prior_tip`, the class and the tip the landing record copies
- **hands-off** `DEPL-dShippedRelease-27` — `landing_prior_tip`, from which `carries` reads its range
- **consumes-from** external — TOOL-aQueuedLanding-1 (the landing ticket, `run_ticket_take`, exit 6), TOOL-dPlacedRequest-11 (`write_gov_ref`, `build_gov_commit`), -15 (the fence, the atomic push), TOOL-dWellOiledMachine-18 (`WAIT_KINDS`), -48 (`raise_owner_item`), -58 (the record door), -60 (the landing push), TOOL-dDeclaredLoop-12 and -13 (the item row, `[[stand-in]]`), each landed at `04fefcde5c`
- **hands-off** `DEPL-dShippedRelease-51` — `landing_prior_tip`, the recorded base of a landing review (review id 29)
- **hands-off** `DEPL-dShippedRelease-58` — `run_deploy_land`, the program under `--deploy land` (review id 2)
- **hands-off** `DEPL-dShippedRelease-59` — `check_landing_admitted` and `write_queue_entry`, which that unit gives the records rule (review id 3)
- **hands-off** `DEPL-dShippedRelease-70` — `read_landing_outcome`'s no-record branch, which that unit reads by containment (review id 76)
- **hands-off** `DEPL-dShippedRelease-71` — `derive_landing_queue` and `run_deploy_land`, which that unit gives a written exit (review id 77)
- **hands-off** `DEPL-dShippedRelease-72` — `check_landing_admitted`'s exits, which that unit reads deny by default (review id 78)
- **hands-off** `DEPL-dShippedRelease-78` — the turn, the classes and the race fixtures, which the minors batch repairs (review ids 21, 35, 44, 49, 79, 80, 106)
- **hands-off** `DEPL-dShippedRelease-81` — `write_queue_entry`'s keys and S2's parent clause, which that unit supersedes (review id 2)
- **hands-off** `DEPL-dShippedRelease-82` — `check_landing_admitted` and `run_deploy_land`, which that unit walks to the push (review id 87)
- **hands-off** `DEPL-dShippedRelease-93` — `derive_landing_queue` and `write_landing_outcome`, beside which that unit writes the exit (review id 7)
- **hands-off** `DEPL-dShippedRelease-103` — S1's presence test, which that unit makes read past an exit row (review id 91)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 13, 108)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 55)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/push-main.sh#cmd_land` reads the tip, takes the ticket, reads the tip again, then runs the carry
  checks, the verdict check, the fence and the notice, and only then touches the marker and pushes; the
  attended path runs the same reads in its own loop. A landed push whose allow record is missing exits 4,
  and a tip or a ticket nothing can read exits 3, so only the EXIT trap sees every path.
- `derive_push_failure` returns `refused`, `unreachable`, `unchanged`, `refenced`, `fenced`, `unfenced`
  or `race`.
- The ticket names its holder `build:<slug>`, lives 10800 seconds by default (PINNED at `04fefcde5c`,
  `GOV_LANDING_TICKET_LIFE`), is taken where `.unattended.conf` reads `RUN_CLAIMS="on"`, and is no lease of
  the driver's: the push carries no lease on it, so a push that ignored it is only reported afterwards.
- Every write under `refs/gov/` passes the record door, which judges the writer of the namespaces it
  lists and scans the rest; the queue ref is one of the rest, as `refs/gov/waits/` is.
- `leases.expiry-hours` defaults to 24.
- No cross-node reader of a verified tree exists, which S1's entry supplies.

### The values

| `landing.order` | Order over unskipped entries | Reason printed |
|---|---|---|
| `first-verified` | chain order | none |
| `plan-priority-then-first-verified`, the default | chain order | `landing.order: plan-priority-then-first-verified reads first-verified — no plan priority in this tree`, on every run |
| `owner-orders` | none; a build is admitted only by its `landing-order` item's `land-next` | the item's id |

### The classes

| Class | Test | Exit | `deploy.land`'s route |
|---|---|---|---|
| `landed-gated` | remote-after holds the SHA, remote-before did not, the allow record names it and the bar record is a real bar | 0 | `item.deploy.core` |
| `landed-ungated` | as above, with no such allow record, or a bar record reading a stub | 0 or 4 | `item.deploy.core`, recorded ungated |
| `nothing-pushed` | remote-before held the SHA | 0 | the outcome `already-held`, to `item.deploy.core` |
| `refused` | nothing reached the remote and a check refused, a race included | 1 | `transition`, to Test |
| `unreachable` | a failed probe, after no refusal, the attended landing's own failed fetch included, which exits 2 where `--land` gives that failure 3 | 1, 2 or 3 | itself, past the deadline `refused` |
| `held` | the queue, exit 5, or the turn, exit 6, stopped it before any push | 5 or 6 | itself, S9's new outcome |
| `argument` | exit 2, save that fetch's, keyed by no SHA, so the verb reads the exit and no record | 2 | an ask on the adapter |

`held` is a seventh class beside I8's six. flow-steps:437 says the queue admits a landing, and an
admission that says no is neither a refusal nor a failure, so routing it to `refused` would re-enter
Test for nothing.

### The turn, in order

```
check_landing_admitted → exit 5 if not, the ticket dropped
run_ticket_take → exit 6 where another holder kept it past the wait
loop attempts:
  read_fence_line, read_notice_line, build_ticket_commit → beat, chain, renewed ticket
  touch "$marker"; clear verdict files
  git push --atomic … <branch refspec> <beat>:<lease> <chain>:<mail> <renewed ticket>:<ticket ref>
EXIT trap: rm marker; write_landing_outcome; remove_landing_ticket where TICKET_DROP is set
```

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `derive_landing_queue`, `check_landing_admitted`, `read_landing_outcome`, `run_deploy_land` | functions, `tools/loop/deploy_items.py` | `py.function`, OK by `--suggest` at `04fefcde5c` |
| `build_ticket_commit`, `write_landing_outcome`, `write_queue_entry` | functions, `tools/push-main.sh` and the module | `sh.function`, OK by `--suggest`; `write_queue_entry` is `py.function` |
| `admit`, `outcome`, `land` | verbs of `deploy_items.py` | none |
| `refs/gov/landing-queue/<branch>` | ref namespace | none |
| `landing-turn`, `landing-order` | wait kind, owner-item kind | none |
| `landing_prior_tip` | record field | none |

The turn's ref is the ticket's landed one, `refs/gov/landing-ticket/<branch>`, and mints nothing.

### Migration

None for a repository with `RUN_CLAIMS` off, which lands as before, saying so. The outcome
directory is new, untracked and local, and nothing prunes it: it holds one small file per SHA a landing
attempted, a second attempt at one SHA replacing the first. The runner's sweep of `gate-verdict/` keys on trees
and never reads it, and a removed record would make a gated landing read `landed-ungated` (S8).

### Rollout

Live at landing, under the default order. `refs/gov/landing-queue/` joins the namespaces the
record door scans and applies no writer rule to, as `refs/gov/waits/` is: it carries no authority.

### Files touched (estimate)

- `tools/push-main.sh`: S4, S5, S6, S7
- `tools/push-main.test.sh`: the arms of §7
- `tools/loop/deploy_items.py`: S1, S2, S3, S8, S9
- `tools/loop/loop.toml`: S9
- `tools/runtime/waits.py`, `tools/runtime/owner_items.py`: `landing-turn`, `landing-order`
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S10
- `help/loop.md`, `help/landing.md`: S11
- `tools/govkit/usage.toml`: a usage row for each of `admit`, `land` and `outcome`
- `tools/loop/README.md`: the kit's own page, the queue and the landing
- `tools/loop/kit.toml`: the policy keys the kit now reads, `landing.order` and `leases.expiry-hours`
- `help/runtime.md`: the sentence that counts the wait kinds, and `landing-turn`
- `tools/run-gates/selftest-budgets.txt`: the lander suite's budget row

### Alternatives rejected

- **The turnstile's FIFO.** Rejected on its own evidence: it keys on a host directory and cannot order
  two nodes.
- **Ordering by a timestamp on each lease.** It needs a clock two nodes agree on, and
  TOOL-dPlacedRequest-17's declared clock judges deadlines, not order; a chain on one ref needs none.
- **Releasing the turn only inside the atomic push.** A failed landing still needs a separate release,
  so the trap must exist either way, and a release in the push fights TOOL-dWellOiledMachine-60 S4's
  rule that the landing push releases nothing.
- **A turn bound of this unit's own.** The ticket's life is the landed bound; the fence makes a stale
  holder harmless, so the bound is only how long the others wait.
- **`tools/deploy/landing_queue.py`, scout B's home.** Pin C1 rejects a new core kit.

## 5. Production-readiness checklist

- security — a queue entry carries a slug, a tree and a sha; it grants nothing. The turn's fence
  means a stale holder cannot land, and `owner-orders` defaults to `hold` on silence.
- perf / scale — one bounded fetch of two refs per admission; the queue's chain grows by one commit a
  landing, read from its tip back to the oldest unlanded entry.
- error / empty / loading states — an empty queue admits its only entry; a failed fence exits 1, a
  refused admission 5 and a kept ticket 6, and each pushes nothing; a local record absent derives from the remote.
- observability — the reason line on every default run; the `held` class names the head; the outcome
  record holds both remote readings.
- risks — a node dying between its push and its trap holds the turn until the ticket's life ends, and
  every other landing waits; the `landing-turn` wait raises an owner item past its own deadline. The fence
  keeps a revived holder from landing. A lander older than S6 takes the ticket with no admission, so the
  order binds a landing only once each node runs this one.
- testing — fixtures with one bare remote and two clones, per §6.
- migration — none.
- user docs — `help/loop.md`.

## 6. Acceptance criteria

- **AC1** — When `python deploy_items.py --fixture --plant two-enqueue` runs, two clones appending at
  once to one bare remote, both entries land on the ref in one chain and a repeat of a slug and tree
  adds none.
  Red when: an append is lost, or an order depends on a timestamp.
- **AC2** — When `--plant queue-first-verified` runs under a committed
  `landing.order = "first-verified"`, the second-queued build exits 3 from `admit` and the first exits 0; after the
  first lands the second exits 0.
  Red when: queue position does not decide admission.
- **AC3** — When the fixture has no policy file, `admit` orders as chain order and prints the line
  `landing.order: plan-priority-then-first-verified reads first-verified — no plan priority in this tree`.
  Red when: the default admits silently, or orders by anything else.
- **AC4** — When `--plant owner-orders-no-order` runs under `landing.order = "owner-orders"`, a queued
  build with no disposition, `admit` exits 3 and exactly one `landing-order` item exists after a second
  run; with `land-next` disposed it exits 0; with `hold` it exits 3.
  Red when: an `owner-orders` landing is admitted with no order, the clause's second seen-red case.
- **AC5** — When `--plant two-nodes-one-turn` runs, two clones running `bash push-main.sh --land --slug`
  at once against one bare remote with `GOV_LANDING_TICKET_WAIT=0`, exactly one holds the turn and pushes,
  and the other exits 6 having pushed nothing; after the first's exit the ticket ref is gone and the
  second lands.
  Red when: two nodes hold one turn, the clause's first seen-red case.
- **AC6** — When `--plant turn-released-on-failure` runs, a landing that exits 1 at the carry check and
  at a race, and one that exits 4, each through `python deploy_items.py land`, leaves no ticket of its own
  on the remote; when `INT` arrives mid-push the ticket is not dropped until the process exits.
  Red when: a failed landing keeps the turn, or a signal frees it under a live push.
- **AC7** — When `--plant stale-holder` runs, a turn taken over between one clone's fence and its push,
  that push is rejected whole: neither the branch nor the build lease moves, and the line printed names
  the ticket's new holder.
  Red when: a stale holder lands.
- **AC8** — When `bash push-main.sh --land --slug fixture` runs in a fixture with `RUN_CLAIMS` off, or with
  no loop kit beside it, it prints `no landing turn —` naming why and lands as before.
  Red when: an adopter without the kit is refused, or the skip is silent.
- **AC9** — When a fixture drives each class, `python deploy_items.py outcome <sha>` prints `landed-gated`
  with a real bar, `landed-ungated` with a stub, `nothing-pushed` on a re-push, `refused` on a planted
  red, `unreachable` on a dead remote and `held` on exits 5 and 6; `landing_prior_tip` equals the tip read
  before the push on each landed class.
  Red when: two classes share one reading, or the prior tip is the landed SHA.
- **AC10** — When the record is deleted, `outcome <sha>` on a landed SHA prints `landed-ungated` and the
  SHA's first parent.
  Red when: a second node cannot read a landing, or reads it gated with no evidence.
- **AC11** — When `python loop_lib.py --check` and `python loop_table.py check` run, each exits 0 with
  `item.deploy.land` no `[[stand-in]]` row; `python deploy_items.py land --build fixture` maps each class to
  the route of §4.
  Red when: the item stays a stand-in, or a class has no route.
- **AC12** — When `python tools/policy/policy.py get landing.order` runs with no policy file it prints
  `plan-priority-then-first-verified`; `grep -c "landing.order" unsummarised-keys.txt` prints 0, and so does
  `grep -c "policy:landing.order" memory/project/docs-undocumented.txt`; and
  `git grep -c 'read_policy_value("landing.order"'` over the loop kit prints at least 1.
  Red when: the row lacks `summary` or `usage`, a list still holds its name, or no literal reader exists.

## 7. Gates

`push-main self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `record door fixtures` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `runtime waits fixtures` · `runtime owner fixtures` · `loop item kind` · `loop termination` · `help reference pages` · `docs` · `recall floor` · `recall floor arms` · `policy fixtures` · `policy check` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/loop/deploy_items.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC10 AC11 · its `--selftest`, which runs every plant over a bare remote and two clones, `two-nodes-one-turn`, `turn-released-on-failure`, `stale-holder`, `no-turn-claims-off` and `no-turn-no-kit` each running the lander there, its failing case `owner-orders-no-order` · none
New arm: tools/push-main.test.sh · covers AC5 AC6 AC7 AC8 · rows 92 to 97 (PINNED at `9e9336ebb3`), which run those five plants and `class-queue`, S6's exit 5, through `deploy_items.py --fixture` and hold no fixture of their own, its failing case two holders of one turn · `FLOOR_ASSERTIONS`, by one a row

## 8. Open questions

- **F1 — How the turn fences and when it is released.** Options: (a) a fourth lease in the atomic push
  fences, the EXIT trap releases on every path; (b) a separate write after the landing and no fence;
  (c) release inside the atomic push. (b) lets a holder taken over land anyway. (c) needs the trap
  regardless and contradicts TOOL-dWellOiledMachine-60 S4. RESOLVED (agent, 2026-10-30, delegated):
  (a), rung 3. widens: none · relaxes: none
- **F2 — How long a dead holder stalls the queue.** Options: (a) `leases.expiry-hours`, the lease's
  own staleness, with an owner item at that deadline; (b) a shorter constant; (c) a new policy key.
  (c) trips veto 2 outside the grant, and (b) is a value no reader can tune, for a wait the fence has
  already made safe. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, flow-steps:437's own bound.
  widens: none · relaxes: none
- **F3 — First verified across nodes.** Options: (a) position in one compare-and-swap chain, an entry
  appended when a build with a current verdict first reaches `deploy.land`; (b) a node-stamped time;
  (c) the declared clock. (b) is exposed to skew, and (c) judges deadlines, not order. A build verified
  earlier and arriving later queues later, which is the one thing (a) does not see. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F4 — The default before dRankedPlan (C7).** Options: (a) `plan-priority-then-first-verified` reads
  `first-verified` with a recorded reason, on every run; (b) add dRankedPlan as a parent; (c) refuse
  the default. (b) changes the closure the packet pins, and (c) stops every landing. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3, pin C7, recorded as deviation 121. widens: none · relaxes: none
- **F5 — Where the outcome lives.** Options: (a) a local record by SHA in the common dir, with the
  remote as a second node's reading; (b) a ref; (c) lines on stdout. (c) is what `gap-deploy-09`
  refuses, and (b) moves every refusal to the remote. RESOLVED (agent, 2026-10-30, delegated): (a),
  rung 3. widens: none · relaxes: none
- **F6 — The turn, now that TOOL-aQueuedLanding-1 landed one.** Options: (a) the landing ticket is the
  turn, S4 narrowed to the release on `refused` and S5's fourth lease put on the ticket ref; (b) the
  driver's run lease beside it, as first written; (c) the run lease in its place. (b) is two locks on one
  act, which two landings can take in opposite orders, and (c) takes out a landed feature for the same
  exclusion. F1's fence and F1's EXIT release both hold under (a); F2's bound is the ticket's life rather
  than `leases.expiry-hours`, which stays the owner item's deadline. RESOLVED (agent, 2026-12-26,
  delegated): (a), rung 3, `[reuse]`. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 12, `gap-flow-08`, `gap-deploy-09`,
  flow-steps:437, :479-482, coordination:194-195, scout B's row, disagreements 8, 10, 11 and §4, and
  the spec brief's I8 and pin C7.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 51, 58, 59, 70, 71, 72, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 81, 82, 93, 103, 106); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 125); no scope, design or criterion moved.
- rev-5 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-6 · 2026-12-26 · §1 to §8, §10 · re-grounded on HEAD `04fefcde5c`: TOOL-aQueuedLanding-1's landing ticket is the turn (F6), so S4 narrows to the release on `refused`, S5 fences the ticket ref and exit 6 joins the class `held`; an exit 5 drops the ticket; the landed item row's outcomes are mapped and gain `held`; line citations become symbols; `tools/unattended/unattended.sh` leaves Files touched with the legs it brought, and the leg line gains the legs the write set trips, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S10, §4, §6 AC8, AC11 and AC12, §7: Migration says the outcome directory is never pruned, as DEPL-dShippedRelease-78 S74 has it, documenting `landing.order` drains its row of the docs ledger too, and the fixture build is `fixture`, since the slug grammar refuses the two-letter `fx`.
- rev-7 · 2026-12-26 · §2 S2, S3, S4, S7 and S9, §3 Edges, §4 The classes, The turn, in order and Files touched, §7 · the built unit's deviation records folded, each checked against the pass commit `9e9336ebb3`: 2026-12-26-build-DEPL-dShippedRelease-12-deviation-824 (the lander's admission is the one admission), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-825 (the EXIT trap writes the outcome record), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-826 (a build skipped for its lease or its end is admitted where there is no head), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-827 (the queue reads its builds and their parents at one advertised tip), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-828 (the landing fixtures are plants of `deploy_items.py`, which the lander's suite runs), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-829 (Files touched gains the files the build reached, and the leg line the legs they trip), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-830 (a re-run that pushed nothing keeps the first landing's prior tip), 2026-12-26-build-DEPL-dShippedRelease-12-deviation-831 (an attended fetch that fails is recorded `unreachable` under its exit 2); no criterion moved. By the brief 2026-12-26-prompt-DEPL-dShippedRelease-12-fold.

## 10. Reuse audit

The seams extended are the landing ticket, `tools/push-main.sh#run_ticket_take` and
`#remove_landing_ticket` there, the fenced atomic push, `tools/push-main.sh#write_effect_push`,
`tools/push-main.sh#derive_push_failure`, `write_gov_ref`, and `tools/runtime/waits.py#WAIT_KINDS`. The
scout's record, `2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md`, finds no existing seam that
orders landings, and the ticket, landed since, states that it orders no waiter; no queue exists. Scout B's row
holds at source, with these corrections:
pin C1 replaces its `tools/deploy/landing_queue.py`, I8's six classes gain `held`, and its trap note
misses that `INT` and `TERM` resume, so the release must sit on EXIT alone.

Recall terms used: `python tools/memory-recall/query.py "how are landings ordered across nodes through a landing queue and turn" --terms "landing queue landing-turn landing.order compare-and-swap lander outcome class gap-flow-08 gap-deploy-09 first-verified"`
