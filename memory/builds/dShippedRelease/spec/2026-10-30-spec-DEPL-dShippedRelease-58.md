# DEPL-dShippedRelease-58 — every `step.deploy` item has a verb and an adapter row, and the documented order reaches `run_deploy_land`

**Status:** CLOSED · rev-5 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 11 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-58-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-892.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-892.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-893.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-893.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-894.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-894.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-895.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-895.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-896.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-896.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-deviation-897.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-deviation-897.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-widen-22.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-widen-22.md) | widen | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-widen-23.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-widen-23.md) | widen | — |
| [2026-12-27-build-DEPL-dShippedRelease-58-widen-24.md](../build/2026-12-27-build-DEPL-dShippedRelease-58-widen-24.md) | widen | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-27-prompt-DEPL-dShippedRelease-58-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-58-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-58-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-58-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-58-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-58-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-58-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-58-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-77 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 DEPL-dShippedRelease-78 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 2 of `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`, HIGH,
item H3. Unit 4 S1 runs each item through its own `--deploy <item>`, yet the audited set defined no
such verb for three of them. Unit 4 was then built with `--deploy parents` among its verbs, which left
this unit `--deploy land` and `--deploy recommend`. Its S14 rows leave command items with none, where
TOOL-dWellOiledMachine-6 S8 runs a command item only through its row, and its S15 order lands by the bare
lander and never reaches `run_deploy_land`, so `write_queue_entry` never runs.
This unit wires the population and proves it by a join.

## 2. Scope (IN)

- **S1** — The verbs, in `tools/unattended/unattended.sh`: `--deploy land <slug>` over
  `python deploy_items.py land --build <slug>`, which exits as its callee does, and
  `--deploy recommend <slug> [<sha>]` over `--recommend <slug> --stage deploy` (TOOL-dDeclaredLoop-22 S3).
  `--deploy parents <slug>` already stands, landed by DEPL-dShippedRelease-4.
  `tools/unattended/unattended.sh#run_recommend` writes a new record under the build's `build/` folder at
  each call and stages it, and the card snapshot's writer refuses an index with staged changes, as the
  records landing refuses an unclean tree. So `tools/unattended/unattended.sh#run_deploy_recommend` holds
  one record per landing:
  - It takes the landed commit as the items after the landing do: `<sha>`, else the commit the build's
    run-state file names.
  - It commits its record alone, a `Pass: none` commit. Where the build folder holds a committed deploy-stage
    recommendation record that the landed commit's tree lacks, it prints that record and writes none.
  - A record left staged by a killed run or a refused commit is committed by the next run. The refused commit
    itself exits 2.
  - Over an index holding other staged changes it exits 2 with nothing scored.
  - A refusal by `--recommend` keeps that verb's exit 1.
  - While `RUN_CLAIMS` is off it prints `deploy — dark: RUN_CLAIMS is off` and exits 0, since no records
    landing follows there to carry the commit.

  Observed by AC1, AC2, AC5.
- **S2** — The adapters. The `[[adapter]]` rows at `point.command-adapters` in
  `tools/runtime/points.toml` cover every command item of `step.deploy`, the rows
  `tools/loop/loop_lib.py#read_items` returns for the kit directory, kept where `step` and a `command:`
  actor match, each `run` in unit 4 S14's form, `{slug}` its last word. DEPL-dShippedRelease-4 landed the
  rows of the other core items and retired `record-door`. This unit adds the rows of `deploy.parents`,
  `deploy.recommend` and `deploy.released`. The
  landed `lander` row, which served `deploy.land` by `push-main.sh` and so passed the queue by, moves its
  `run` to `--deploy land` and keeps its class `reconcile` and its probe. Unit 4's AC12 reads that count from
  the rows, never a typed nine. The `deploy.released` row carries `owed = "DEPL-dShippedRelease-5"` until that
  unit builds its verb (§8 F1). Observed by AC3.
  **Readers:** by name: none beyond the registry · by value: `tools/runtime/supervise.py#run_command_item`,
  which takes the first row serving a name, and `#run_plant_adapters` there, whose lander case reads
  the landed probe and stays green.
- **S3** — The order. `tools/unattended/VERBS.template.md`, rendered to
  `memory/guides/UNATTENDED-VERBS.md`, states `--deploy run <slug> --to-land`, `--close`,
  `--deploy land <slug>`, `--landed`, `--deploy run <slug>`, so a landing goes through
  `run_deploy_land`. Beside the order it states where the landing stays the lander's own: under `primary`,
  which makes no prepared merge for the item's `--land` to push
  (`tools/push-main.sh#check_prepared_merge`), and where no loop kit resolves or `RUN_CLAIMS` is off.
  Observed by AC2.
- **S4** — The join. `check_deploy_items_wired(root)` in `tools/loop/deploy_items.py`, reached as
  `python deploy_items.py check-wired`, reads every `[[item]]` of `step.deploy` that is on no `[[stand-in]]`
  row. It exits 1 naming each item that has no `--deploy` verb in `unattended.sh`, that no adapter row or
  more than one serves, or whose row's `run` is not that item's `--deploy` verb. A definition with no item of
  the step is refused, exit 2, since a join over nothing would pass. A row
  carrying `owed` is excused the verb alone and printed `<item> · unarmed · owed <unit>`, and one whose verb
  the driver holds is a failure, so the field goes with the landing that fills it. Observed by AC4.

## 3. Non-goals (OUT)

- `--deploy released`'s body: DEPL-dShippedRelease-5, which this unit hands the adapter row.
- The recommendation's scoring: TOOL-dDeclaredLoop-22.

### Edges

- **consumes-from** `DEPL-dShippedRelease-4` — `run_deploy_items`, the `--deploy parents` verb, and S14's adapter rows and S15's order, both of which this unit completes
- **consumes-from** `DEPL-dShippedRelease-11` — `run_deploy_parents`, under `--deploy parents`
- **consumes-from** `DEPL-dShippedRelease-12` — `run_deploy_land` and `write_queue_entry`, under `--deploy land`
- **hands-off** `DEPL-dShippedRelease-5` — the `deploy.released` adapter row, whose `owed` field goes when that unit builds `--deploy released`, the verb the row runs
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 54, 58, 78, 79)

## 4. Design

### Evidence

- At the round-1 audit a grep of `--deploy <verb>` over the set listed carries, close, core, current, distill, field, mandate, notify, record, released,
  review, run, snapshot and unlease (report id 2's reason). Of the three verbs it missed,
  DEPL-dShippedRelease-4 landed `parents` in its pass commit `ad23698c82`, since the walk its verbs guide
  names needs it.
- Unit 11 S2 and unit 12 S9 define `deploy_items.py parents` and `deploy_items.py land`, and unit 5 S1 defines `--deploy released`.
- Unit 4 S1 prints `stand-in <owner>` for an item on a `[[stand-in]]` row and goes on. At `04fefcde5c` that table
  holds four Deploy items, `current`, `parents`, `land` and `close`, PINNED there, and
  `tools/loop/loop_table.py#check_transition_tables` admits a row only for an item a transition names, so
  `item.deploy.released` can have none. Unit 4 S1 prints `unarmed` for an item with neither a row there nor a verb.
- `python supervise.py --check-adapters` prints `<n> command adapter row(s), <m> refused` over the whole point,
  `bar` and `visual-capture` included, so its count is not the Deploy items'.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_deploy_items_wired` | function, `tools/loop/deploy_items.py` | `py.function`, OK by `--suggest` at writing |
| `--deploy land`, `--deploy recommend`, `check-wired` | verbs | none |

### Files touched (estimate)

- `tools/unattended/unattended.sh`: S1
- `tools/runtime/points.toml`: S2
- `tools/loop/deploy_items.py`: S4
- `tools/loop/deploy_fixture.py`: the names of §6 and the checks they reach
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: S3
- `tools/unattended/unattended.test.sh`: its row of the driver's form line, which names each item, and the
  new exits of `--deploy recommend`
- `help/deploy.md`: the landing and recommendation steps, and the order
- `help/runtime.md`: the `lander` row's command, and `owed`
- `tools/loop/README.md`: `check-wired`

## 5. Production-readiness checklist

- security — N/A — no new write path, stored-content class, outbound call or automation surface.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — S1 and S4 name each refused, dark and empty state.
- observability — each state prints the line §2 names, on green and red.
- risks — an operator's habit of `--land` still lands; it skips the queue as it does with no
  `--slug`, and the walk's `deploy.land` then reads the class `nothing-pushed`, the item's outcome
  `already-held`. Under `primary` the landing is always the lander's own (S3), so it takes no place in the
  queue.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — `memory/guides/UNATTENDED-VERBS.md`, rendered from its template, and `help/deploy.md` state
  the order; `help/runtime.md` states the landing's adapter row and `owed`.

## 6. Acceptance criteria

`engine-to-land`, `engine-land-order`, `engine-recommend-rewalk` and `engine-wired` are names in
`tools/loop/deploy_fixture.py#CASE_NAMES`: `--case` runs the landed cases `engine-spec-run-land`,
`landing-written`, `engine-records` and `engine-walk` for them, in that order, and each check there is named by
its criterion. No name builds a world of its own.

- **AC1** — When `unattended.sh --deploy parents fixture` runs on a fixture with one held parent it exits
  3 printing `awaiting`, and `python deploy_fixture.py --case engine-to-land` runs that verb through
  the walk, `run_deploy_items` from after `item.deploy.mandate` to the landing, which stops on its exit 3.
  Red when: `deps.landing` is unenforced on the walk.
- **AC2** — When `python deploy_fixture.py --case engine-land-order` reads the documented order from
  `tools/unattended/VERBS.template.md`, that order is S3's, and once the fixture build is landed by the command
  it names between `--close` and `--landed`, the queue ref holds the build's entry. The walks, `--close` and
  `--landed` are run in the worlds that already held them, not here.
  Red when: the order bypasses `run_deploy_land`, so the queue stays empty.
- **AC3** — When `python supervise.py --check-adapters` runs at the pass, it exits 0 printing `0 refused`,
  and each command item of `step.deploy` is in the `commands` of exactly one row, whose `run` names that
  item's `--deploy` verb.
  Red when: a command item has no adapter, the state unit 4's AC12 named and could not see.
- **AC4** — When `python deploy_items.py check-wired` runs at the pass it exits 0; with one adapter
  row taken out of a scratch copy it exits 1 naming the item, and so it does with `owed` planted on a row
  whose verb the driver holds. `python deploy_fixture.py --case engine-wired` holds each over the shipped
  tables.
  Red when: a new item with neither a verb nor an adapter passes.
- **AC5** — When `python deploy_fixture.py --case engine-recommend-rewalk` runs `--deploy recommend fixture`
  twice after a landing, the branch gains one commit holding one recommendation record, its trailer
  `Pass: none`, the index is empty, and `--deploy snapshot fixture` then commits its card.
  Red when: a staged record refuses the snapshot and the records landing, or each re-walk writes another.

## 7. Gates

`recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC4 AC5 · `engine-land-order`, its failing case the documented order with plain `--land` · none
New arm: tools/unattended/unattended.test.sh · covers none · the form line naming `land` and `recommend`, `--deploy recommend` dark, and its exit 2 over no commit and over a staged change, staged against the driver before the pass, which has neither verb · none

## 8. Open questions

- **F1 — How does `check-wired` pass `item.deploy.released` before DEPL-dShippedRelease-5 builds its verb?**
  The table refuses it a `[[stand-in]]` row, and the walk prints it `unarmed` (unit 4 §8 F8). Options: (a) an
  `owed` field on its adapter row, naming the unit, red once the verb exists; (b) the join passes any item
  whose verb is missing; (c) a one-line verb here. (b) passes the state S4 exists to red, and (c) is
  scaffolding whose exit 0 the walk would read as done. `check_command_adapter_row` reads named fields alone,
  so the field reds nothing. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3. widens: none · relaxes:
  none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review id 2 (HIGH, item H3) of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 106); no scope, design or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §2 S1, S2 and S4, §3, §4, §5, §6 AC3, AC4 and new AC5, §7, §8 F1, §10 · re-grounded on HEAD `04fefcde5c`: the landed `lander` adapter row is moved rather than added, the landed recommendation verb writes and stages a record at each call, so S1 commits one, `item.deploy.released` can hold no stand-in row, so its adapter row says what it is owed (F1), AC3 reads the rows and not the whole point's count, versions are the lander's to mint, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §6 AC1 and AC5: the fixture build is `fixture`, since the slug grammar refuses the two-letter `fx`.
- rev-5 · 2026-12-27 · §1, §2 S1 to S4, §3 Edges, §4 Evidence, Inventory and Files touched, §5 error states, risks, testing and user docs, §6 lead, AC1, AC2 and AC4, §7 · the built unit's deviation records folded, each checked against the pass commit `a339f83fa2`: 2026-12-27-build-DEPL-dShippedRelease-58-deviation-892 (`--deploy parents`, the other core items' rows and the end of `record-door` are DEPL-dShippedRelease-4's), 2026-12-27-build-DEPL-dShippedRelease-58-deviation-893 (the new cases are names of landed cases, and the order is read from the verbs guide), 2026-12-27-build-DEPL-dShippedRelease-58-deviation-894 (the join asks for one row, whose `run` is the item's verb, and refuses an empty step), 2026-12-27-build-DEPL-dShippedRelease-58-deviation-895 (`--deploy recommend` takes the landed commit, is dark with `RUN_CLAIMS` off, refuses other staged changes and commits a record left staged), 2026-12-27-build-DEPL-dShippedRelease-58-deviation-896 (the landing stays the lander's own under `primary`, with no loop kit and with `RUN_CLAIMS` off) and 2026-12-27-build-DEPL-dShippedRelease-58-deviation-897 (the driver's suite, two help pages and the loop kit's page join the change); §7 gains the suite's arm line, and its leg line stands, since the added paths trip no leg it lacks; no status, label or number moved.

## 10. Reuse audit

The seam extended is DEPL-dShippedRelease-4's `run_deploy_items`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no walker of items, and at
`04fefcde5c` the landed loop kit holds none: `tools/loop/loop_lib.py#derive_needs_order` orders items and
runs nothing. So no existing seam fits outside the parent's own
module. The recall probe surfaced scout A's row for unit 4 and report items B3 and H1, which agree
with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does the deploy walk resume after a held item and which items hold the lease" --terms "deploy walk idempotent held exit run_deploy_items landing record tombstone lease unlease close"`
