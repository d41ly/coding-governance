# DEPL-dShippedRelease-30 — the patch build's shared budget: one red, one patch, a draw on the root's lease and the third keep-waiting

**Status:** CLOSED · rev-6 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 16 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0440@a7f19c9e whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md](../build/2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md) | research | DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-27 |
| [2026-10-30-build-DEPL-dShippedRelease-30-deviation-301.md](../build/2026-10-30-build-DEPL-dShippedRelease-30-deviation-301.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-30-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1084.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1084.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1085.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1085.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1086.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1086.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1087.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1087.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1088.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1088.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-deviation-1089.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-deviation-1089.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-30-widen-49.md](../build/2026-12-28-build-DEPL-dShippedRelease-30-widen-49.md) | widen | — |
| [2026-12-29-build-DEPL-dShippedRelease-30-widen-50.md](../build/2026-12-29-build-DEPL-dShippedRelease-30-widen-50.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-28-prompt-DEPL-dShippedRelease-30-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-30-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-30-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-30-fix-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-fix-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-30-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-30-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Rework raised by a landing stays bounded. One red files one patch under the key (`default-branch-red`,
landed SHA), a chain of patch builds draws on its root's one budget, a draw on a closed root serialises on
the root's lease and always leaves it terminal, and a release hold ends at the third keep-waiting answer.
This is the budget half of P39 for the time after a build has closed.

## 2. Scope (IN)

This unit owns no node. It reads `item.deploy.core` and `item.deploy.released`, the items its filing and its
count hang from, and the keys `flow.rework-budget`, `leases.queued-claim-days` and `patch.ratify`, each read
through its owner's reader.

`budget.py` (TOOL-dDeclaredLoop-30) and the lease verb's `--lease acquire build <slug> --for draw`,
tombstones and `--lease prune` (TOOL-dPlacedRequest-16) serve at HEAD `04fefcde5c`
(`tools/loop/budget.py#record_draw`, `tools/unattended/unattended.sh#run_lease_verb`), and
DEPL-dShippedRelease-69 S5 to S9 extend them with what this unit draws through: `resolve_budget_root`,
`release-retry`, `--lease draw`, `--for draw` over an absent ref and the landing-origin patch admission.

**Build-run preconditions.** Landed at `04fefcde5c`: the claim's `origin-slug` and
`tools/loop/claim.py#read_claim_body` (TOOL-dPlacedRequest-21), and `tools/runtime/intake.py`
(TOOL-dWellOiledMachine-27), whose `landing` origin is DEPL-dShippedRelease-13 S12's. Specced, unbuilt and
ordered before this unit: `read_landing` (DEPL-dShippedRelease-1); `read_core_verdict` and
`derive_red_key` (DEPL-dShippedRelease-13); and `measure_keep_waiting` and the hold's chain
(DEPL-dShippedRelease-5). The post-close row is stated at DEPL-dShippedRelease-13 §4 "The post-close row".

- **S1** — The root. Every draw of this unit names the root `resolve_budget_root` walks to, the function
  DEPL-dShippedRelease-69 S5 builds in `tools/loop/budget.py` over `origin-slug` and the README's first
  `parents:` entry, a cycle or more than 32 steps refused there. `derive_patch_origin` answers that same walk,
  so the origin a build's claim names decides, and not the scenario its moves record. So a patch of a patch
  draws on the root, where TOOL-dDeclaredLoop-30 S7 drew on the middle build. Observed by AC1.
- **S2** — The draw, `run_root_draw(build, cause, item, root)`. `python budget.py draw`
  (TOOL-dDeclaredLoop-30) calls it for a build whose root is another build, and for the causes
  `patch:<slug>` and `release-retry`; every other draw is unchanged. It is the one hold on the root:
  `tools/unattended/unattended.sh#run_budget_draw`, which today acquires the root `--for draw` before
  `budget.py draw` and releases it `--as landed` after, drops both, and `#check_patch_peers` there goes with
  them (§8 F9). With `RUN_CLAIMS` off the acquire answers `lease — off`, no lease exists, and the draw takes
  the tracked home it takes today. It reads the root's lease class and
  takes the route of §4 "The draw". On a tombstone: `--lease acquire build <root> --for draw`, whose
  compare-and-swap serialises concurrent draws and bumps the epoch; then
  `read_root_budget(root_slug, root, at)`, `at` the hold just written, always after the acquisition, so a loser
  re-reads the remaining budget before it draws; then one push,
  `--lease draw build <root> --row <row> --after <at>` (DEPL-dShippedRelease-69 S7), writing a record with
  status `landed` at the same epoch, parented on the hold, whose body key `draw` is the row
  `draw · <cause> · <item> · <spent>/<total>`, with no draw id, its commit being its identity as a trailer
  row's is. That one commit is both the append and the release (pin C8).
  This unit narrows both acts in `tools/unattended/unattended.sh#run_lease_verb`. `--for draw` takes no lease
  that is not over: it refuses `live-holder` on the caller's own live or paused lease and on a `released` one,
  is never queued and runs no overlap probe. `--lease draw` takes `--after <tip>` and refuses `epoch-fence` on
  any other tip, so where two draws of one session share a hold, a row counted before the other landed is never
  written after it. `run_root_draw` fetches a default-branch tip this clone lacks, once.
  `exhausted` releases with no row and answers `exhausted`. A lost acquisition retries up to
  `DRAW_ATTEMPTS`, 5, at two-second pauses, then answers `contention`, which draws nothing
  (TOOL-dDeclaredLoop-30 S5). `budget.py draw` prints `loop: budget · contention · <why>` and exits 4 for it, a
  code it does not use today. Observed by AC2, AC3, AC9.
  **Readers:** by name: `run_budget_draw`'s two callers in the driver, the review round and the dispatch ·
  by value: both relay every exit but 0 as their own refusal, so exit 4 needs no arm there; the driver suite's
  arms over `run_budget_draw` and the `patch-concurrent` and `patch-claims-unread` plants of `budget.py`, which
  pin the hold and the peers' refusal, move with it.
- **S3** — The budget's reader. `read_root_budget` reads the root's `transition` rows through `budget.py`'s
  reader and adds each `draw` key on the root lease's first-parent chain, so spent and total stay derived,
  and the frozen total is the root's. `python budget.py state --build <root>` prints the sum, its line
  `open <spent>/<total>`, `spent` or `unfrozen <spent>/<total>`. `state`, `ending`, `target` and `count` all
  read it, through `read_drawn_budget` in `budget.py`, over this node's copy of the lease with no fetch, so one
  build has one count and a session's card waits on no remote; the draw alone reads it over the hold it has just
  written. Observed by AC1, AC2.
- **S4** — A live root. A red files at `deploy.core`, while the root's lease is live, and the patch draws
  after it claims. A root whose lease is live or paused, whether another session or the drawing one holds it, or
  `released` between two runs, answers `contention`, exit 4, no row written, and the draw site
  retries at its next act, which is TOOL-dDeclaredLoop-30 S5's "a wait on a lease another live build holds". The root reaches its tombstone at `deploy.unlease`, whose own build is not
  waiting on the draw. Observed by AC6.
- **S5** — A root with no lease (pin C8). An absent lease ref on a root whose README's `**Build status:**`
  line reads a token in `tree_lib`'s `TERMINAL` at the advertised tip is a closed root: `--for draw` creates
  the hold at epoch 1, parentless (DEPL-dShippedRelease-69 S8), and S2's push leaves the tombstone that
  root never had, so its first draw
  mints it. An absent ref on a slug with no README refuses `no-root`, exit 2; on a live README it answers
  `contention`. Observed by AC7.
- **S6** — `release-retry`, the member of `CAUSES` DEPL-dShippedRelease-69 S6 adds. Each retry in
  `run_release_promote` (`tools/integrations/release.py`, DEPL-dShippedRelease-15 S8), the first and each
  the owner's "retry again" orders, first draws
  `python budget.py draw --build <the landing's build> --cause release-retry --item item.release.promote`,
  the landed SHA's build read from `read_landing`, whatever the failed attempt's cause. A patch build's retry
  keeps the cause `release-retry` on its root. `tools/integrations/release.py#run_promote_tries` holds the
  answers. `exhausted` skips the retry and raises that function's owner item, and each further order over a
  spent budget raises an item of a new key, since an answered item read again under its own key asks nothing.
  `contention`, the landed build's lease not free, keeps the pass waiting for its next tick, its file saying
  that a retry is owed: the first tick runs inside the landed build's own walk, whose lease is live, so this is
  the usual first answer. A commit the environment already runs draws nothing. Observed by AC8.
- **S7** — One red, one patch. `derive_patch_slug(key, origin_slug)` gives
  `<the origin's node letter>Patch<key in letters>`, the 12-hex key `derive_red_key` gives with each digit
  `0` to `9` written `g` to `p` and `a` to `f` kept, since a build slug holds letters alone (§8 F8), so two
  nodes filing one red name one slug. A red's patch is a request whose kept text is the canonical
  `default-branch-red <sha>`, whose key is then `derive_red_key`'s. For one, `placement.py record`
  (TOOL-dPlacedRequest-4 S7) prints one more line, `slug: <that slug>`, and `claim.py body` refuses any other,
  exit 2; its check admits a `landing` intake's patch on a root not
  yet terminal by DEPL-dShippedRelease-69 S9, and the create of `refs/gov/claims/<slug>` is the fence. A
  filer whose derived slug is claimed under the same `content-key` prints
  `patch — already filed · <slug>`, exit 0, and draws nothing, whichever origin filed: a landing, or a
  Maintain patch whose offender is a landed SHA, filed `--origin cadence` under the same key. The claim is read
  at two sites (§8 F10): `placement.py check`, ahead of its intake and terminal facts, and
  `tools/unattended/unattended.sh#run_entry_claim`, where a lost create of any other request draws `route-back`
  and owes a fresh slug. Both ask `derive_red_patch` and `read_filed_patch` of `tools/loop/claim.py`, the driver
  through its verb `filed`, so the rule has one spelling and holds for a red's patch alone. The check fetches
  the claims first, takes claims that do not read as a failed fact, and writes nothing on the block it finds
  filed, so a claimant that resumes keeps its passed placement. An answer of `filed` that does not read ends the
  claim, exit 2, nothing drawn. dRankedPlan's
  `plan.dedupe`, which would otherwise catch it, is outside this build's closure. Observed by AC5.
- **S8** — The third answer. `KEEP_WAITING_LIMIT = 3` in `deploy_items.py`.
  `check_keep_waiting_limit(build, sha, root, answers)` runs in `run_release_step`, which the wake,
  `--deploy released` and `--deploy close` all go through, over the answers just read, reading
  `measure_keep_waiting`. So the third answer parks on whichever road it was written, and a node that died
  between that answer and the park leaves the park to the next read. A verified release and a missing expansion
  are read ahead of it, so either still ends a parked hold. At the limit it writes `answer: parked`, closes the
  wait and prints `released — <sha8> · parked at the third keep-waiting answer`; the wait is not re-declared
  and no later ceiling opens an item. It posts no mail (§8 F11): the item it reads is already `answered`. `--park` is
  not called, since it refuses a landed run. The owner ends a parked hold with
  `python deploy_items.py hold-close <build> <sha>`, through `tools/loop/policy_edit.py#check_terminal_proof`
  (TOOL-dDeclaredLoop-2 S5), which writes `close-unreleased` and runs the walk. It ends a parked hold alone,
  passes on one that is over, and refuses any other, exit 2. Observed by AC4.
- **S9** — The fixture and the page. `deploy_fixture.py` gains one `--case` per criterion, two clones of a
  bare remote racing through real subprocesses for AC2 and AC3. `help/deploy.md` gains a section on the
  shared budget: what draws, where the row lives, why a closed root's tombstone is taken and given back, and
  the third answer. Observed by AC1 to AC9; the page NOT OBSERVED by a criterion, read by the memory hygiene
  leg at the close.

## 3. Non-goals (OUT)

- No filing from `deploy.core`: DEPL-dShippedRelease-13 S8's. This unit fences what that filing can double.
- No `maintain.patch`: dTendedCadence holds no spec, and this unit gives it the key's rule and the same
  slug.
- No new policy key: "the third" is the clause's fixed word, not a value (§8 F1).
- No ending for a spent budget: `exhausted` is read by `flow.on-exhausted`, TOOL-dDeclaredLoop-31's.
- No tracked-file row for a draw on a root that has one on its lease: the tracked rows stay for a build
  drawing on itself, and DEPL-dShippedRelease-69 S5 points `derive_patch_origin` at the root.
- No raising of a budget: the owner's alone (flow-steps:446).
- No lease verb for a live holder's own draw: a root's holder does not draw on behalf of a patch.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing`, the `patch-key` and the landed SHA's build
- **consumes-from** `DEPL-dShippedRelease-13` — `read_core_verdict` and `derive_red_key`, the verdict behind a filing and the key one red files one patch under
- **consumes-from** `DEPL-dShippedRelease-5` — `measure_keep_waiting`, the count the third answer reads, and `run_release_step`, where the check sits
- **consumes-from** `DEPL-dShippedRelease-15` — `run_release_promote`, the retry site that draws `release-retry`
- **consumes-from** `DEPL-dShippedRelease-69` — `resolve_budget_root`, `release-retry`, `--lease draw`, `--for draw` over an absent ref and the landing-origin patch admission, which S1, S2, S5, S6 and S7 call (the 2026-12-04 ask fold, rows 16 and 17)
- **consumes-from** external — TOOL-dDeclaredLoop-30's `budget.py` and TOOL-dPlacedRequest-16's lease verb, landed at `04fefcde5c` and extended by DEPL-dShippedRelease-69
- **consumes-from** external — TOOL-dPlacedRequest-21's claim body and `run_entry_claim`, TOOL-dPlacedRequest-4's `placement.py` and TOOL-dWellOiledMachine-27's `intake.py`, each landed at `04fefcde5c`
- **hands-off** external — dTendedCadence's `maintain.patch`, which reads the same key and slug and has no spec to cite

## 4. Design

### Evidence

- `tools/loop/budget.py#record_draw` commits a draw into a tracked transition record, or writes it to a run-state file, so the row sits on the patch's
  branch until landing and a loser re-reading it sees the old count; the module's docstring concedes "two racing draws,
  which are two rows". The clause's re-read needs a row the remote holds at once, and pin C8 puts it on the lease
  ref.
- The landed draw is `run_budget_draw`'s three acts, the acquire, `budget.py draw` on a tracked home and the release, two pushes and a commit. The clause says the draw and the
  release are one push, so S2 makes them one commit; the acquisition stays its own compare-and-swap, as the
  clause says.
- `git ls-remote` over `refs/gov/leases/*/build` reads 36 refs while 253 build READMEs read CLOSED, PINNED at
  2026-12-26 on `04fefcde5c`: most roots still have no tombstone, which is S5.
- `tools/unattended/unattended.sh#verb_park` refuses a terminal run through `#refuse_if_terminal`, so S8
  cannot park through it.
- A build slug is `BUILD_SLUG_RE` of `tools/memory-tree/id_grammar.py#derive_slug_grammar`, letters alone, which
  `tools/loop/claim.py#check_claim_slug` holds a claim to. `dPatch0a1b2c3d4e5f` fails it, and its letters
  form `dPatchgahbicjdkelf` passes it and the grammar a new slug is minted under.
- `tools/loop/placement.py#check_disposition_fact` requires the patched build to be terminal, and a landing-origin red
  files before its root closes, which DEPL-dShippedRelease-69 S9 admits for a `landing` intake.

### The draw

| The root's lease, after one bounded fetch | Route | Answer |
|---|---|---|
| a `landed` or `withdrawn` tombstone | acquire `--for draw`, read, one push | `drawn`, or `exhausted` |
| a draw's `held` hold, live, another session's | retried up to `DRAW_ATTEMPTS`, the loser re-reading after it wins | as above, or `contention` |
| a draw's hold read stale | taken by TOOL-dPlacedRequest-16 S4, then as a tombstone | as above |
| a draw's `held` hold, the drawing session's own | shared, then as a tombstone, its `--after` the fence | as above |
| live or paused, whoever holds it, or `released` | refused `live-holder` | `contention`, exit 4 |
| absent, the root's README terminal | a parentless hold, then one push | `drawn`, and a tombstone minted |
| absent, the README live | none | `contention`, exit 4 |
| absent, no README | refused | `no-root`, exit 2 |

The record after a draw, status and epoch the tombstone's, the `draw` key its one addition:

```
gov-claim leases/<root>/build

status: landed
epoch: <n + 1>
renews: no
draw: draw · patch:dPatchgahbicjdkelf · item.entry.claim · 3/10
```

### Inventory

| Minted | Cell or kind |
|---|---|
| `run_root_draw`, `read_root_budget`, `derive_patch_slug`, `check_keep_waiting_limit` | `py.function`, `deploy_items.py`, OK from `lexicon.py --suggest` or put to it in the build pass |
| `read_drawn_budget` | `py.function`, `budget.py`, the one read of `state`, `ending`, `target` and `count` |
| `derive_red_patch`, `read_filed_patch` | `py.function`, `claim.py` |
| `run_promote_tries` | `py.function`, `release.py` |
| `DRAW_ATTEMPTS`, `KEEP_WAITING_LIMIT` | `py.constant` |
| `hold-close` | a `deploy_items.py` verb |
| `filed` | a `claim.py` verb |
| `--after <tip>` | a flag `--lease draw` takes, as `--lease fence` did already |

### Migration

None for records. A root's tracked draw rows count as before, and S3 adds the lease's. A root closed before
dPlacedRequest lands gains its tombstone at its first draw and never before.

### Rollout

Live at landing, since the clause is the bound. No patch has been raised by a landing yet, so the first draw
is the first use.

### Files touched (estimate)

- `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`
- `tools/loop/budget.py`: the root route and the lease rows in the reader
- `tools/loop/placement.py`, `tools/loop/claim.py`: `derive_patch_slug` taken for a red's patch, and S7's read
- `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`: S2's hold, and S7's lost create
- `tools/integrations/release.py`: the `release-retry` draw in `run_release_promote`
- `tools/integrations/release_fixture.py`: two cases plant the landed build's lease as over, so their retry draws
- `memory/guides/UNATTENDED-VERBS.md`, `memory/guides/UNATTENDED-STOPS.md` and their templates
  `tools/unattended/VERBS.template.md`, `tools/unattended/STOPS.template.md`: the hold, the peers' refusal gone
  and the filed patch
- `tools/loop/README.md`, `tools/integrations/README.md`: the same, and the retry
- `tools/govkit/usage.toml`: the usage row of `hold-close`
- `help/deploy.md`, `help/loop.md`, `help/release.md`

### Alternatives rejected

- **The row on a lander-carried default-branch commit.** It keeps TOOL-dDeclaredLoop-30's tracked home and
  needs the whole bar per draw, so two draws cannot serialise inside one lease hold. Rejected by the
  clause's "in one push".
- **A separate `refs/gov/` ledger per root.** It holds the row, and its write is not the release, so
  "appends the draw and releases the lease terminal again in one push" fails. Pin C8 chose the lease ref.
- **A key for "the third".** The clause fixes the number, and v2's `[policies]` holds no such row. A key
  would add a surface the clause does not name, with one legal value.
- **Filing to a holder's mailbox for a live root.** Rejected as a second channel for a case `contention`
  already answers; the risk is in §5.

## 5. Production-readiness checklist

- security: the door (TOOL-dWellOiledMachine-58 S4 (a)) admits S2's tombstone because the tip names the
  writer, the draw's own hold. `hold-close` needs the owner's terminal proof.
- perf / scale: one acquisition, one read and one push per draw; a loser pauses 10 seconds at most.
- error / empty / loading states: `contention` and `exhausted` are answers, a dead fetch is a refusal, and
  an empty chain reads spent 0.
- observability: `budget.py state`, and the `draw` key on the lease chain.
- risks: a key written in letters is still the key, digit for letter, so no two keys meet in one slug. Under `whole-close`, a red landing's root stays live until the owner answers, so its patch reads
  `contention` meanwhile, since `release.pick` requires a green verdict. The owner item at the ceiling is
  what moves it. A killed draw's hold stops other draws until TOOL-dPlacedRequest-17 reads it stale.
- testing: real concurrency on two clones of a bare remote.
- migration: S5 is the only change a pre-lease root sees.
- user docs: S9, and the other pages under §4 Files touched, which stated the hold, the peers' refusal or the
  retry as they were.

## 6. Acceptance criteria

- **AC1** — When `python deploy_fixture.py --case patch-chain` plants a root, a patch of it and a patch of
  that patch, `resolve_budget_root` prints the root for all three, each patch's draw lands on the root's
  lease, the middle build's own budget stays 0, and `python budget.py state --build <root>` prints
  `open 2/<total>`.
  Red when: a patch of a patch draws on the middle build.
- **AC2** — When `--case concurrent-draws` races two clones on one closed root whose budget admits one, one
  prints `drawn` and the other `exhausted`, the lease chain holds one `draw` key, and the ref reads a
  tombstone after.
  Red when: both land, which is a read before the acquisition.
  fixture: two clones of a bare remote under `%TEMP%` with short names.
- **AC3** — When `--case old-tombstone` races two draws on a root closed longer ago than
  `leases.queued-claim-days`, planted at `0` in `.governance/policy.toml`, with a budget admitting both,
  each prints `drawn`, neither is refused, and `unattended.sh --lease prune` then prints
  `prune refused — tombstone` for that ref.
  Red when: an aged tombstone refuses a draw, or the ref is pruned.
- **AC4** — When `--case keep-waiting-third` plants an owner answering `keep-waiting` three times, the first
  two re-declare the wait, the third prints `released — <sha8> · parked`, the hold's chain ends
  `answer: parked`, no fourth item opens past a planted ceiling, and
  `python deploy_items.py hold-close <build> <sha>` with no terminal exits 2.
  Red when: the third answer re-arms the wait.
- **AC5** — When `--case double-filing` files one red twice from one node and once from a second clone, and
  once `--origin cadence` under the same key, one claim ref exists at `derive_patch_slug`'s slug, which
  `check_claim_slug` admits, each later filer prints `patch — already filed` and exits 0, no request record
  gains a `route-back` row, and the root's chain holds one `patch:<slug>` draw.
  Red when: one red opens two patch builds.
- **AC6** — When `--case root-live` draws on a root whose lease another holder keeps live, it prints
  `contention`, exits 4 and the lease tip does not move; after that holder's `--deploy unlease`, the same
  draw prints `drawn`.
  Red when: a live root's lease is written, or the draw is refused for good.
- **AC7** — When `--case pre-lease-root` draws on a planted closed root with no lease ref, the draw prints
  `drawn`, the ref reads `status: landed` at epoch 1 with one `draw` key, and `--case no-root` on a slug
  with no README exits 2 naming `no-root`.
  Red when: a root with no tombstone refuses, or an unknown slug mints a lease.
- **AC8** — When `--case release-retry` drives a planted failing `run_release_promote` under a budget of 1,
  the retry writes one `release-retry` draw, and the owner's "retry again" reads `exhausted` and raises the
  item with no attempt; `python budget.py draw --cause no-such` still refuses.
  Red when: a release retry draws nothing, or the closed set opens.
- **AC9** — When `--case draw-epoch` reads the lease before and after one draw, made once by `budget.py draw`
  and once through the driver's `run_budget_draw`, each time the tombstone's `epoch` rose
  by one, the status reads `landed`, and the commit carrying the `draw` key is the one that wrote `landed`.
  Red when: the draw and the release are two pushes, or the epoch does not move.

## 7. Gates

`unattended kit gate` · `policy check` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `loop budget fixtures` · `loop placement fixtures` · `loop claim fixtures` · `integrations adapters` · `integrations release` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 · each `--case` above, the failing case `concurrent-draws` with the budget read moved before the acquisition · none
New arm: tools/unattended/unattended.test.sh · covers AC9 · the `run_budget_draw` arms moved, their failing case the driver taking its own hold around the root draw · none
New arm: tools/loop/budget.py · covers none · the `patch-concurrent` and `patch-claims-unread` plants re-stated, two live patches of one root both drawing · none

## 8. Open questions

- **F1 — Is "the third" a constant or a key, and does a silent owner count?** Options: (a) the constant 3, a
  decided answer counted; (b) a new key; (c) only a person's answers count. (b) adds a row v2 lacks for a
  value the clause fixes; (c) lets a silent owner wait forever, against P39. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 1, scout B F9, the clause's "the third". widens: none · relaxes: none
- **F2 — What does a third answer park, given `--park` refuses a landed run?** Options: (a) a `parked`
  answer on the hold's chain, the item held, and an owner verb to end it; (b) extending `verb_park` to
  terminal runs. (b) writes a tracked run-state file after landing, the commit pin C3 confines to one
  records landing. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F3 — Where does a draw on a live root go?** Disagreement 6. Options: (a) `contention`, retried; (b) the
  holder draws for the patch; (c) the row posted to the root's mailbox. (b) needs the holder to be alive and
  looking, and (c) is a second store. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1,
  TOOL-dDeclaredLoop-30 S5 names this case. widens: none · relaxes: none
- **F4 — Does a release retry draw when the failure was an unreachable remote?** TOOL-dDeclaredLoop-30 S5
  reads an unreachable remote as contention, and the clause says "each release retry". RESOLVED (agent,
  2026-10-30, delegated): each retry draws, rung 1, the clause's word over that spec's general rule, S6
  scoping it to `release-retry` alone. widens: none · relaxes: none
- **F5 — An ask for dDeclaredLoop.** TOOL-dDeclaredLoop-30's S3 and S7 put a patch's row on a tracked
  transition record, and S3's closed set lacks a release retry. Ask, target dDeclaredLoop: accept S7 says a
  patch's draw lands on the root's lease ref as DEPL-dShippedRelease-30 S2 writes it, S3's set admits
  `release-retry`, and S7's originating slug is the root `resolve_budget_root` walks to, seen as
  `budget.py --fixture` green with those three. RESOLVED (agent, 2026-10-30, delegated): pin C8. The ask is
  withdrawn, and DEPL-dShippedRelease-69 (order 11) builds the deliverable as its S5, S6 and S7, which this
  unit consumes: at HEAD `418a4dfed` `tools/loop/budget.py#CAUSES` lacks `release-retry`,
  `tools/loop/budget.py#derive_patch_origin` answers a first parent, and no `resolve_budget_root` exists.
  The build run closes the filed ask row DEPL-dShippedRelease-46 when unit 69 lands.
  widens: none · relaxes: none
- **F6 — An ask for dPlacedRequest.** TOOL-dPlacedRequest-16 S4 shows the draw as three pushes and defines
  `--for draw` over a tombstone or a hold only, and TOOL-dPlacedRequest-4's `patch` check requires a
  terminal build. Ask, target dPlacedRequest: accept `--lease draw` appends and releases in one commit,
  `--for draw` over an absent ref on a closed root creates the hold, and a `patch` placement from a
  `landing` intake admits a root not yet terminal, each seen on a fixture. RESOLVED (agent, 2026-10-30,
  delegated): pin C8. The ask is withdrawn, and DEPL-dShippedRelease-69 (order 11) builds the deliverable
  as its S7, S8 and S9, which this unit consumes: at HEAD `418a4dfed`
  `tools/unattended/unattended.sh#run_lease_verb` takes `--for draw` on `acquire build` alone with no
  `draw` act and no absent-ref hold, and `tools/loop/placement.py#check_disposition_fact` requires a
  terminal build for every `patch`. The build run closes the filed ask row DEPL-dShippedRelease-47 when
  unit 69 lands. widens: none · relaxes: none
- **F7 — "Always finding the root's tombstone", when most roots have none.** Options: (a) the first draw
  mints it; (b) a backfill of tombstones; (c) an absent ref reads as an empty budget. (b) is a mass write to
  the remote, and (c) refuses a patch on every old build. RESOLVED (agent, 2026-10-30, delegated): (a), rung
  1, pin C8; the difference is deviation 301. widens: none · relaxes: none
- **F8 — S7's slug held the key's digits, and a build slug holds letters alone.** `check_claim_slug` refuses
  `dPatch0a1b2c3d4e5f` at `04fefcde5c`. Options: (a) each digit written as a letter, one to one; (b) widen
  the slug grammar by digits; (c) a minted slug, the key found by a search of the claims. (b) changes the
  grammar every id and folder is read under, and (c) gives two nodes two slugs, so the create fences nothing.
  RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, the only option the landed grammar admits with one
  slug per key. widens: none · relaxes: none
- **F9 — Who holds the root while a patch draws?** The driver's landed `run_budget_draw` acquires the root
  before `budget.py draw` and releases it after, and refuses a draw while another live run patches the same
  root, because each patch counted its own rows. S2's route takes the same hold and releases it with the row.
  Options: (a) S2's route is the one hold, and the driver's acquire, release and peers' refusal go; (b) the
  driver keeps the hold and the module writes the row under it. (b) is two pushes, which AC9 reds on, and keeps
  a refusal whose reason S3 ends, the rows being on the root's one lease. RESOLVED (agent, 2026-12-26,
  delegated): (a), rung 3, veto 1 on (b). widens: none · relaxes: the peers' refusal, two live patches of one
  root now serialising on its lease
- **F10 — Where is "already filed" read?** At `04fefcde5c` a claim taken under another claimant draws
  `route-back` and owes a fresh slug, which opens the second patch build, and a `cadence` intake never ratifies,
  so its patch is refused before any claim. Options: (a) the read at the placement check and at the lost
  create; (b) at the lost create alone. (b) leaves the `cadence` filer refused, which AC5 reds on. RESOLVED
  (agent, 2026-12-26, delegated): (a), rung 3, veto 1 on (b). widens: none · relaxes: none
- **F11 — What tells the mailbox a hold was parked?** S8 posted an ack with a body, and `--mail ack` posts an
  empty one (`tools/unattended/unattended.sh#write_mail_ack`), on a row that already reads `answered`. Options:
  (a) no post, the chain's `parked` commit and the printed line saying it; (b) a post of another kind. (b)
  opens a row nobody owes an answer. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, the chain being the
  answers' record. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, the spec run.
- rev-2 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-3 · 2026-12-04 · §2, §3, §4, §8 · F5's and F6's asks withdrawn: S1, S2, S5, S6 and S7 consume `resolve_budget_root`, `release-retry`, `--lease draw`, `--for draw` over an absent ref and the landing-origin patch admission from DEPL-dShippedRelease-69, which builds them, so the Inventory and Files touched drop them, and the preconditions and Edges re-cite the landed `budget.py` and lease verb, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-21-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 16, 17.
- rev-4 · 2026-12-26 · §2 preconditions, S2, S3, S7 and S8, §3, §4, §5, §6 AC1, AC5 and AC9, §7, §8 F8 to F11, §10 · re-grounded on HEAD `04fefcde5c`: a build slug holds letters alone, so S7 writes the key in letters (F8), the landed driver already holds the root around a draw and refuses a second live patch, so S2 takes that hold over (F9), a claim lost to another claimant owes a fresh slug and a cadence intake never ratifies, so S7 reads an already filed patch at both sites (F10), an ack carries no body (F11), a lease row carries no draw id, `state`'s line is stated, the parents read as landed, the leg line gains the loop kit's fixture legs, and line citations and the retired reuse lookup give way to names and the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-28 · §2 S1 to S4 and S6 to S8, §3 Edges, §4 The draw, Inventory and Files touched, §5 user docs, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `67b3d0886f`: 2026-10-30-build-DEPL-dShippedRelease-30-deviation-301 (written with the spec: S5, F7 and Migration already state that the first draw mints a closed root's missing tombstone, so nothing moved for it), 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1084 (a draw takes no lease that is not over, and writes only on the hold it counted over; S2, S4 and the draw's table), 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1085 (every reader of a budget's state counts the lease's draws off this node's copy, and a claim's origin decides; S1, S3, Inventory and §10), 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1086 (a retry that cannot be drawn waits, and each spent order asks under a new item; S6), 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1087 (both sites ask `claim.py`, for a red's patch alone, and leave the placement as it is; S7), 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1088 (the third answer parks wherever it is read, and a verified release still ends a parked hold; S8 and the edge to DEPL-dShippedRelease-5) and 2026-12-28-build-DEPL-dShippedRelease-30-deviation-1089 (the guides, templates, READMEs, help pages, usage row and fixture cases; Files touched and §5; §7's leg line gains `recall floor` and `recall floor arms`, whose guard `memory/guides/UNATTENDED-VERBS.md` trips, and `govkit selftest`, `govkit refusal join` and `govkit acceptance matrix`, whose guard `tools/govkit/usage.toml` trips); no criterion moved, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-30-fold.

## 10. Reuse audit

The seams extended: `tools/loop/budget.py#record_draw` and its reader (TOOL-dDeclaredLoop-30),
`--lease acquire --for draw` with the driver's `run_budget_draw` (TOOL-dPlacedRequest-16 S4),
`tools/loop/claim.py#read_claim_body` and `run_entry_claim` (TOOL-dPlacedRequest-21), all landed at
`04fefcde5c`, with `derive_red_key` from DEPL-dShippedRelease-13. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md`, names them in its row for this unit, and for the
root's one row and its release in one push no existing seam fits. Its name for the count, `count_keep_waiting`, is now
`measure_keep_waiting`, and its claim that this unit owns the count moved to DEPL-dShippedRelease-5, as
shared interface I14 says. The `parents:` read is `tools/loop/budget.py#read_patch_parent`'s, which
`resolve_budget_root` asks where no claim is here, through `parse_relations` of `tools/memory-tree/gen_build_index.py`.

Recall terms used: patch-build rework-budget root tombstone draw terminal-lease origin-slug epoch
compare-and-swap keep-waiting
