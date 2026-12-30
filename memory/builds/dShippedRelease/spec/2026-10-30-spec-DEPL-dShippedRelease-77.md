# DEPL-dShippedRelease-77 — the engine answers an empty environment, a named service and a failed restart

**Status:** CLOSED · rev-9 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 14 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-77-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-77-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-77-deviation-979.md](../build/2026-12-28-build-DEPL-dShippedRelease-77-deviation-979.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-77-deviation-980.md](../build/2026-12-28-build-DEPL-dShippedRelease-77-deviation-980.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-77-widen-39.md](../build/2026-12-28-build-DEPL-dShippedRelease-77-widen-39.md) | widen | — |
| [2026-12-28-build-DEPL-dShippedRelease-77-widen-40.md](../build/2026-12-28-build-DEPL-dShippedRelease-77-widen-40.md) | widen | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-3-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-3-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-4-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-4-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-5-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-5-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-6-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-6-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-fold.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md) | journal | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief.md) | journal | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 DEPL-dShippedRelease-78 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 94 of `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`,
HIGH, item H21, in the engine that DEPL-dShippedRelease-6 landed. That engine reads one thing, the
digest that runs, for every verb. An environment E with no container, a systemd unit with no
`GOV_IMAGE` and a unit that is down each exit 4 from `read-current`. So the first promote into a new
environment has no id for `--expect`, and a failed deployment has none when its rollback needs it. A
compose project of two services has no key that says which one's image is the deployment. A restart
that fails after the env file or the override is written is refused in words that do not say so.

## 2. Scope (IN)

- **S1** — What `read-current <E>` prints, by the ordered rule of §4 "The read". It is the digest that
  runs, where the unit is active or every container of the service is running and they run one digest;
  else the digest in the file the engine wrote on the host, where that file exists; else the digest the
  containers or the unit hold, whatever their state; else `none`. `none` needs a positive empty answer
  from a daemon that answered, and any other failure is exit 4. `promote` and `rollback` compare
  `--expect` with this same read inside the lock, so `--expect none` equals an empty environment alone,
  and a change a person made by hand is refused as stale. The source is S27, S28 and S58 of
  DEPL-dShippedRelease-106, which keeps their ids; §8 F3 departs from the letter of S27 and S28.
  Observed by AC1, AC3, AC6, AC8.
- **S2** — The service. One more value, `release.engine.compose-systemd.<environment>.service`: the
  compose service whose image is the deployment id. Empty is legal where the project's containers
  belong to one service, and exits 2 naming the key where they belong to two or more. A name that no
  container of a project with containers carries exits 2 naming the key too, so a misspelled one never
  reads as `none`. A systemd host does not read it. Observed by AC2.
- **S3** — A failed restart. Once the env file or the override is written, a `daemon-reload`, a
  `restart` or an `up -d` that fails, and one that exits 0 and leaves the unit or a container of the
  service not running, exits 2 printing `swap written · restart failed` and the daemon's last line.
  The file stays. Where the deployment is down, `read-current` prints the file's digest. Where an `up -d`
  or a `daemon-reload` failed and the old deployment still runs, it prints the old digest. `rollback
  --expect <the digest printed>` compares and proceeds in both. Since the file can now be the id, it is
  written beside its place and moved into it, and one that names no digest exits 2 naming the file.
  Observed by AC3, AC6.
- **S4** — `already there` needs the digest that runs, by the read of S5, to be the target, and the
  engine's file, where it exists, to name it too. A unit that is not active, or a project whose
  containers have exited, with the target configured, runs its swap again where `--expect` is the digest
  `read-current` prints, and exits 3 where it is not (§8 F2). So does a rollback to old containers that
  still run after a failed `up -d`, which puts their digest back in the file. Observed by AC3, AC4.
- **S5** — `read-back <E> <sha>` keeps its own, strict read, and never the file: the unit is active,
  or every container of the service is running, and the digest that runs is the commit's. The daemon
  answered and that does not hold: exit 2, nothing on stdout. The daemon did not answer: exit 4. The
  check after a swap is this read too. Observed by AC5.
- **S6** — Where a first deployment starts. One more value,
  `release.engine.compose-systemd.<environment>.project-dir`, the directory on the host that holds the
  compose file, read only where the project has no container. There the swap runs compose with that
  project directory and leaves `COMPOSE_FILE` unset, so compose finds its own files, and hands on the
  directory's `.env` as the landed swap does. Empty there, the swap exits 2 naming the key before it
  writes the env file or runs `up -d`. A systemd host does not read it, since its unit file is on the
  host already. Observed by AC1.
- **S7** — What the two values owe, as unit 6 S5 states of its seven: a catalogue row each with
  `summary`, `usage`, a pattern and `or = [""]`; a literal read in `read_engine_values`; a place on the
  presets' `never` list and in the kit's `policies`; an `unnamed-keys` row by one widening record; and
  the rendered reference page. `help/release.md`, the kit's README and the two files' own headers state
  the reads of this unit in place of the ones they state now. Observed by AC7.

## 3. Non-goals (OUT)

- The pick and its floor: DEPL-dShippedRelease-55.
- A new exit for a failed restart, review id 95: it stays 2 here, and DEPL-dShippedRelease-105 moves it.
- An active unit that was never started again under its new override: the engine's header names that
  limit, and it stands.
- The release program: `tools/integrations/release.py` takes `none` as an id already.

### Edges

- **consumes-from** `DEPL-dShippedRelease-6` — the verbs, the host script and the seven rows
- **consumes-from** `DEPL-dShippedRelease-15` — `run_engine_verb` and the pick's stored id, through which `none` reaches `--expect`
- **hands-off** `DEPL-dShippedRelease-105` — S3's exit 2, which that unit moves to its own code (review id 95)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 21, 37, 38, 76, 111)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 65)

## 4. Design

### Evidence

Read at HEAD, the engine having landed on the run's branch at `ff600bc211`.

- `tools/integrations/engines/compose-systemd-host.sh#read_live_digest` is the one read. `read`, the
  comparison in `#run_swap` and the check after a swap all call it.
- `#read_compose_digest` there lists the project's containers with `docker ps --all`. No container, or
  one that is not running, exits 4. It names no service, so every container must run one digest.
- `#read_systemd_digest` there exits 4 unless `ActiveState=active`, and on a unit with no `GOV_IMAGE`.
- `#run_swap` there prints a failed `run_<kind>_swap` as `failed part way, so read what it runs`, exit 2,
  the file left as written.
- `#run_compose_swap` there learns the directory, the compose files and the env files from the labels of
  the project's first container, so a project with none has no start.
- `tools/integrations/engines/compose_systemd.py#cmd_read_back` and `#cmd_read_current` call one
  `#read_live_digest`. Left shared, a `read-back` over S1's read would verify an environment that is down.
- `tools/integrations/release.py#DEPLOYMENT_ID` admits `none`, and `#cmd_promote` of the engine takes it
  as an `--expect`. `tools/integrations/README.md` rules that `read-back` exits 2 where the environment does
  not run the commit, which is S5's exit for one that is down.
- `systemctl show` answers for a unit that does not exist too, with `LoadState=not-found` and an empty
  `Environment`, so an empty `Environment` alone is no positive answer. PINNED 2026-12-28, systemd 249 in
  this node's Linux, where it runs as the first process: it gave that reply, and the host script sent there
  exits 4 for the missing unit and prints `none` for a loaded one with no `GOV_IMAGE`.
- PINNED 2026-12-28, Docker Compose v5.8.1 on this node: `docker compose -p <p> --project-directory <dir>
  --env-file <file> config`, run from another directory, finds the compose file of `<dir>` and its override
  file; with `COMPOSE_FILE` set to the empty string it fails; `create` with `GOV_IMAGE` unset exits 1, "neither
  an image nor a build context specified"; `docker ps` of a project with no container exits 0 and prints nothing.

### The read

`read-current` and the comparison take the first line that holds:

1. The daemon does not answer, or the unit's `LoadState` is not `loaded`: exit 4, so the row's probe stays
   dead over a dead daemon even where the file exists.
2. The project's containers belong to two or more services and `service` is empty, or the project has
   containers and none carries the `service` that is set: exit 2 naming the key.
3. The unit is active, or every container of the service is running, and what runs is one digest: that
   digest. One that runs an image with no registry digest exits 2, as now, since only a hand puts it there.
4. The engine's file exists, `<state-dir>/<E>.env` or `<unit>.service.d/gov-image.conf`: the digest of its
   `GOV_IMAGE`. This is the unit that is down, the container that exited, and the containers that a swap
   which failed part way left running two digests. A file that names no digest exits 2, and one that
   cannot be read exits 4.
5. What the service's containers, or the unit's `Environment`, hold in any state: the one digest, exit 2
   naming the service where containers hold two, and `none` where the project has no container or the
   unit's `Environment` holds no `GOV_IMAGE`.

| State of E, the daemon answering | `read-current` | `read-back` of the commit |
|---|---|---|
| the commit configured and running | its digest | its digest |
| the commit configured, the unit or a container down | its digest | exit 2 |
| the commit configured, another image running, by hand or by a failed `up -d` | the digest that runs | exit 2 |
| the commit configured, the containers running two digests | its digest | exit 2 |
| no file, the commit's containers exited | its digest | exit 2 |
| no file and no container, or no `GOV_IMAGE` | `none` | exit 2 |

### The exits, as they read with this unit

| Exit | Meaning |
|---|---|
| 0 | done, or `already there`: the target runs, and the engine's file names no other |
| 3 | `--expect` differs from what `read-current` prints, `none` among it |
| 2 | refused: a value unset or ambiguous, the signature refused, an argument, a swap whose restart failed, or one that did not change what runs |
| 4 | unreachable, or `locked` |

### Inventory

| Minted | Kind |
|---|---|
| `read_current_digest`, `read_running_digest` | `sh.function`, the host script, in place of `read_live_digest` |
| `read-current <host-kind> <unit> <service> <environment> <state-dir> <unit-dir>` | a call of the host script |
| `read-running <host-kind> <unit> <service>` | a call of the host script; the two take the place of `read` |
| `<service> <project-dir>` | the last two words of the host script's `swap` |
| `release.engine.compose-systemd.<environment>.service` | catalogue row, `allowed` the pattern of `unit` without its `@`, or empty; default empty |
| `release.engine.compose-systemd.<environment>.project-dir` | catalogue row, `allowed` the pattern of `state-dir`, or empty; default empty |

One list of the project's containers serves both needs: the service's are picked from it by the label
`com.docker.compose.service`, and compose's own labels are read from any of them, so a database a person
started first still tells the swap its files.

### Files touched (estimate)

- `tools/integrations/engines/compose_systemd.py`: S1 to S7, its header, its stubs and its cases
- `tools/integrations/engines/compose-systemd-host.sh`: S1 to S6, and its header
- `tools/integrations/kit.toml`: the two keys in `policies`
- `tools/integrations/README.md`: the sentence that `compose-systemd` reads its id from no file, which holds now only while the deployment runs
- `tools/policy/catalogue.toml`: the two rows
- `tools/policy/presets.toml`: the two names on `never`
- `memory/project/unnamed-keys.txt`: the two keys, widened by one record in this build's `build/` folder
- `memory/project/shell-role.txt`: the host script's row at its new count of code lines, by a second widening record of this unit, since the ledger only shrinks without one
- `help/reference/policy.md`: rendered from the catalogue by `render_playbook.py --reference`
- `help/release.md`: the two values, the first deployment, and what is read of a deployment that is down; its paragraph on what the comparison does not stop stays
- `tools/run-gates/selftest-budgets.txt`: the engine leg's row, priced again for its added cases
- `memory/map/generated/`: the map, rendered again

### Bug classes

- `two-answers-to-one-question` — the configured and the running digest are two facts, and a verb that takes the wrong one is this unit's defect
- `fallback-fabricates-the-passing-value` — `none` printed for a read that failed
- `budget-row-not-remeasured-after-added-arms` — the engine's leg gains cases

## 5. Production-readiness checklist

- security — both values reach the host as quoted positional arguments, and each row's pattern admits no
  shell metacharacter, as for the seven. No new grant: the engine still reads no secret.
- perf / scale — N/A — a file read and one label more on calls that already run once per landing.
- error / empty / loading states — §4 "The read" gives each state its answer, and none is a silent empty.
- observability — each refusal names its key, its file or the daemon's last line.
- risks — a change made by hand is seen by the comparison while it runs one digest. One that is down, or
  that leaves the containers running two digests, is read from the engine's file and is not seen. A first
  deployment of a project with two services and an empty `service` is refused by its key after its swap,
  since the services are known from containers; the value set, `read-back` then answers. A first `up -d`
  that fails with only another service's container made exits 2 naming `service`, by line 2, until a person
  takes that container down. Until DEPL-dShippedRelease-105 lands, the release program's second try after a
  failed restart that left the deployment down reads `stale`, its `--expect` being the id from before.
- testing — the criteria of §6 and the arm of §7. No criterion needs a real daemon.
- migration — no stored form moves, and a file the landed engine wrote reads as it is. The engine is dark:
  no environment is listed by default.
- user docs — `help/release.md`, by S7. It loses the advice to start the project once by hand.

## 6. Acceptance criteria

- **AC1** — When `python compose_systemd.py --fixture --case first-deploy` runs with no container, no env
  file and `project-dir` set, `read-current` prints `none`, and `promote <E> <sha> --expect none` records one
  `up -d` under that directory and exits 0. With `project-dir` empty the promote exits 2 naming the key, with
  no `up -d`, no env file and no lock left. On a systemd host whose loaded unit has no `GOV_IMAGE`,
  `read-current` prints `none` and the same promote exits 0. `--expect none` over a deployment exits 3.
  Red when: no adopter can make a first deployment, or `none` compares equal to a live one.
- **AC2** — When `--case two-services` runs with `service` empty, `read-current` exits 2 naming the key; with
  it set the digest read is that service's; with a name no container carries it exits 2 naming the key.
  Red when: a multi-service compare reads an arbitrary container, or a misspelled name reads `none`.
- **AC3** — When `--case restart-fails` plants, under each `host-kind`, a restart that exits 1 and leaves the
  deployment down, `promote` exits 2 printing `restart failed`, the file stays, `read-current` prints the
  file's digest, and `rollback <E> <sha> --expect <that digest>` exits 0 once the plant is gone. A restart
  that exits 0 and leaves the unit or the container down exits 2 the same way. Where it plants an `up -d`
  that exits 1 with the old containers still running, `promote` exits 2 the same way, `read-current` prints
  the old digest, and `rollback` to the old commit with that digest as `--expect` exits 0 with the file
  naming it again.
  Red when: a failed deployment has no id, or prints one that does not run while another does.
- **AC4** — When `--case target-stopped` runs with the target configured and, under each `host-kind`, the
  unit failed or the containers exited, a `promote` of that target with the configured digest as `--expect`
  records a swap and exits 0 without printing `already there`; with another `--expect` it exits 3 and
  records none.
  Red when: a promote of a deployment that is down answers `already there`.
- **AC5** — When `--case read-back-stopped` runs with the commit configured and, in turn, the unit failed and
  one of two containers exited, `read-back` exits 2 with nothing on stdout while `read-current` prints that
  commit's digest; with each running, `read-back` prints it and exits 0.
  Red when: `read-back` takes the read of `read-current`, and verifies an environment that is down.
- **AC6** — When `--case daemon-down` runs with the engine's file there and then without it, `read-current`
  exits 4 both times, as it does over a unit whose `LoadState` is `not-found`; `--case two-replicas`, two
  running containers of two digests, exits 2 naming the service with no file and prints the file's digest with
  one; and, the deployment down, a file that names no digest exits 2 naming the file.
  Red when: a read that failed prints `none` or a digest.
- **AC7** — When `--case planted-policy` runs, `read_engine_values` returns the nine values of a planted
  policy file, `service` and `project-dir` among them; `--case hostile-words` shows that neither row's pattern
  admits a metacharacter; and `grep -nE 'environment>\.(service|project-dir)' help/release.md` prints a row for each.
  Red when: a value has no row, no reader or no word in the page.
- **AC8** — When `--case hand-change` runs with the engine's file naming one digest and every container
  running another, `read-current` prints the one that runs, `promote --expect <the file's digest>` exits 3
  with no swap recorded and the file as it was, and `promote --expect <the running digest>` exits 0.
  Red when: a promote overwrites a change made by hand.

## 7. Gates

`policy fixtures` · `policy check` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `integrations adapters` · `integrations release` · `compose-systemd engine fixtures`

New arm: tools/integrations/engines/compose_systemd.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the cases of §6, first seen red over the landed host script, where `read-current` of an empty E exits 4 and, once S1 stands alone, `read-back` of a failed unit exits 0, `hand-change` over a read that takes the file first · none

Three landed cases assert what this unit changes, and move with it: `unreadable` (no container and exited
containers exit 4), `systemd-promote` (a failed unit and one with no `GOV_IMAGE` exit 4) and
`planted-policy` (seven values). `lock-released` holds as it stands, its old container still running.

## 8. Open questions

- **F1 — Where does a first compose deployment learn its files, with no container to read them from?**
  Options: (a) one more value, `project-dir`, read only where the project has no container; (b) the operator
  runs `docker compose create` by hand first, which leaves containers whose labels name the files. (b) fails
  while `GOV_IMAGE` is unset, as §4 Evidence measures, so it needs an image named by hand before the engine
  that names images has run. RESOLVED (agent, 2026-12-28, delegated): (a), the ruling of the run's driver.
  widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 the row
  `release.engine.compose-systemd.<environment>.project-dir`, beside the `service` row that
  DEPL-dShippedRelease-106 F3 grants.
- **F2 — Does the swap that runs again for a configured target still compare `--expect`?** Options: (a) yes,
  with the digest `read-current` prints; (b) no, as `already there` ignores it. (b) restarts a deployment
  for a holder whose id is stale, and only an answer that changes nothing may skip the fence. DEPL-dShippedRelease-125 S39
  also routes the exit 3 that (a) gives. RESOLVED (agent, 2026-12-28, delegated): (a).
  widens: none · relaxes: none
- **F3 — Which is read first, what runs or the engine's file?** Options: (a) what runs, the file only where
  the deployment is down or its containers run two digests; (b) the file wherever it exists, the letter of
  S27 and S28 of DEPL-dShippedRelease-106. (b) hides a change made by hand from the comparison, so the next
  promote overwrites a live hotfix in silence, which the compare-and-swap of DEPL-dShippedRelease-6 is for
  and which the landed engine stops. S27 and S28 need the file for a unit that is down and a swap that failed
  part way, and (a) gives it there. RESOLVED (agent, 2026-12-28, delegated): (a), the ruling of the run's
  driver, a departure from the letter of S27 and S28, whose spec is not edited here.
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review id 94 (HIGH, item H21) of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 105, 106); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 125); no scope, design or criterion moved.
- rev-4 · 2026-12-26 · §2 S2, §4, §7, §10 · re-grounded on HEAD `04fefcde5c`: the new catalogue row owes an `unnamed-keys` widening and a re-rendered reference page and owes `unsummarised-keys.txt` nothing, so Files touched and the leg line follow, the catalogue rule is cited by its heading, and the retired reuse lookup gives way to the scout's record; no criterion moved, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S2, §4: the eighth row also owes the presets' `never` list and `or = [""]`, as unit 6 S5 states of its seven.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-28 · §1 to §8, §10 · stated against the engine that landed at `ff600bc211`, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief: the key moves under the engine's own prefix, S1 takes the corrected read of DEPL-dShippedRelease-106 S27, S28 and S58, S4 gains the compose half and its compare (F2), `read-back` gets its strict read (S5), a first deployment gets `project-dir` (S6, F1), what the two values owe is S7, AC1 to AC3 are widened and AC4 to AC7 are new, and the leg line gains `policy check`.
- rev-8 · 2026-12-28 · §2 S1, S3, S4, §4, §5, §6 AC3, AC6, AC8, §7, §8 F2, F3 · by the ruling of the run's driver on rev-7, what runs is read before the engine's file, which answers only for a deployment that is down or runs two digests, so a change made by hand is still refused as stale (AC8), `read-current` after a failed `up -d` over running containers prints theirs, and the misspelled `service` is refused before the file is read.
- rev-9 · 2026-12-28 · §4 Evidence and Files touched · the built unit's deviation records folded, each checked against the pass commit `86249de98a`: 2026-12-28-build-DEPL-dShippedRelease-77-deviation-979 (the host script's growth owes the shell-role ledger a row, by a second widening record) and 2026-12-28-build-DEPL-dShippedRelease-77-deviation-980 (systemd answers on this node, so its reply for a missing unit is observed and the mark goes); no status, label or number moved.

## 10. Reuse audit

The seam extended is `tools/integrations/engines/compose_systemd.py#run_host_script`, the one way to the host
and one code path for `promote` and `rollback`; the map's dossier of the kit,
`memory/map/features/integrations.md`, says to extend it by a verb of the host script, which §4's two reads
are. The release program needs no change, its `run_engine_verb` taking `none` as an id. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md`, predates the engine and finds none, so the source
at HEAD outranks it, and no existing seam fits outside the landed engine. The recall probe surfaced report
item H21, item M13 of the round-2 report and item M29 of the round-3 one, which agree with this reading, and
unit 6's `ActiveState=active` read, which S1 supersedes for `read-current` alone.

Recall terms used:
`python tools/memory-recall/query.py "how does the compose-systemd engine read an environment whose containers are gone or whose restart failed" --terms "compose-systemd engine read-current none first deploy read-back running container override env file project-dir service restart failed"`
