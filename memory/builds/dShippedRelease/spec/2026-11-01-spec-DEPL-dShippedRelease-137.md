# DEPL-dShippedRelease-137 — `read_appendix_table` reads `malformed` on a row it cannot place

**Status:** CLOSED · rev-5 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 15 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md) | research | DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-137-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-137-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-137-deviation-1063.md](../build/2026-12-28-build-DEPL-dShippedRelease-137-deviation-1063.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-137-deviation-1064.md](../build/2026-12-28-build-DEPL-dShippedRelease-137-deviation-1064.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-137-deviation-1065.md](../build/2026-12-28-build-DEPL-dShippedRelease-137-deviation-1065.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-137-deviation-1066.md](../build/2026-12-28-build-DEPL-dShippedRelease-137-deviation-1066.md) | deviation | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-137-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-137-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-137-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-137-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-137-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-137-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-137-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-137-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-134 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-131 DEPL-dShippedRelease-138 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 58 of `reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md`, HIGH, item H9. Unit 116 S1 promises
every table row. The kept loop holds `elif table: break`, so one stray blank or wrapped line ends the table with
`table` still `ok`, and every later row is gone. The other half of the finding, a `zip(header, cells)` that truncated a
row, is landed as a refusal in `tools/workflows/replay_scorer.py#parse_appendix_rows` (TOOL-dFairHearing-48), and must
survive unit 116's split of that function. Confirmed rows vanish, `<n>` is low, fewer patches are filed, and the term agrees, because writer and term
read one door. This is the class `memory/gotchas/parser-drops-rows-it-cannot-place.md` names.

## 2. Scope (IN)

- **S1** — A row it cannot place, narrowed to keeping what landed. `read_appendix_table` holds the cell-count refusal
  `parse_appendix_rows` makes today, `malformed: row <id> holds <n> cells against <m> columns`, so the door reads
  `malformed` on such a row and `zip` never truncates one. Where unit 116's pass already moved the test with the loop,
  nothing is left of S1 but its arm. Observed by AC1.
- **S2** — A table cut in two. The table ends at its first line that opens on no bar. From there to the end of the
  report, a line that opens or closes on an unescaped bar reads `malformed: line <n> is a row below the end of the table`,
  `<n>` the line of the first such row, so the `break` never hides a row. So a last row that lost its leading
  bar is refused too. A bar inside a sentence is no row. A head with a blank line under it and rows below that reads the same error,
  and a head with nothing below it still reads `no-appendix`. Observed by AC1, which plants the blank line between two
  rows; the forms a lost edge bar and a cut head take are NOT OBSERVED by a criterion of §6, and the arms
  `facts-row-unplaced` and `replay-row-unplaced` of `tools/workflows/review_replay.py` plant them.
- **S3** — Unit 115 S4 reads the rest. A `malformed` table fails `check_report_table` under any verdict, so
  `dispose-landing` refuses, exit 2, and the term prints `forged · count`. Observed by AC2.
- **S4** — The replay stands. `parse_appendix_rows` carries the `malformed:` error to its callers, the refusal shape
  `parse_record_findings` already reports. Observed by AC3.
  **Readers:** by name: `parse_record_findings`, `parse_candidates` and `measure_known_set` in
  `tools/workflows/replay_scorer.py`, the arms of `tools/workflows/review_replay.py`, and `read_record_slugs` in
  `tools/workflows/review_dispose.py`, each of which reports an error it is handed · by value: the arms
  `check_appendix_pipe_arm` and `check_appendix_break_arm` of the scorer, which pin S1's line.

## 3. Non-goals (OUT)

- A `verdict` cell outside the set: DEPL-dShippedRelease-118 S1.
- A table with no rows: DEPL-dShippedRelease-136.
- Stdin and the door's failures: review ids 24 and 61, in the minors batch.

### Edges

- **consumes-from** `DEPL-dShippedRelease-116` — S1's `read_appendix_table` and S2's `malformed`
- **consumes-from** `DEPL-dShippedRelease-115` — S4, which fails a `malformed` table under any verdict
- **hands-off** `DEPL-dShippedRelease-143` — S1, S2 and §4's first Supersedes bullet, whose promise that unit completes (round-5 id 41)
- **hands-off** `DEPL-dShippedRelease-144` — `review-replay selftest`, which joined §7's list at rev-4, and the batch reads S3, §6 and the rest of §7 (round-5 ids 10, 30, 52)

## 4. Design

### Evidence

- `tools/workflows/replay_scorer.py#parse_appendix_rows` holds the kept loop, its `elif table: break`, the cell-count refusal and the `zip`. `review_replay.py` imports it.
- Its docstring records that "one cut row ends the table and drops every row after it".
- `tools/workflows/tier2-review.js` says, beside the prompt that orders the appendix copied, that the copy is not verified, so a wrapped row is a real input.
- A wrapped row in the middle of a table is refused today by its own short cell count. What passed before this unit was a blank or prose line between two whole rows, and a last row with no leading bar; a head cut off from its rows read `no-appendix`. The three are S2's shapes.
- A read-only probe over the 244 tracked reports holding an appendix found no row whose cell count differs from its header's, and no `|` line after a table's end. PINNED at `e8ced8ac`. At `04fefcde5c` the same walk over 458 reports finds neither. PINNED there. Over the 948 review records tracked at `99f06c7bb5`, the built parser answers as the one before it did, and calls no table `malformed`. PINNED there.

### Supersedes

- Unit 116 S1's "every table row": each row is returned, or the table reads `malformed`.
- Unit 116 S2's `malformed` holds these two states, the first landed in `parse_appendix_rows`. A head cut off from its rows moves to it from `no-appendix`.
- Unit 115 S4's "A table the door calls `malformed`, a missing column" reads with both.
- Unit 85's entry of `tools/loop/deploy_fixture.py#check_count_reads` that counted a report without the row under its blank line: it holds that report to a refusal now, under the name `a row under a blank line`.

### Files touched (estimate)

- `tools/workflows/replay_scorer.py`: S1, S2, S4
- `tools/workflows/review_replay.py`: the arms of §7
- `tools/loop/deploy_fixture.py`: the case of §6, and the entry of `check_count_reads` that Supersedes names
- `help/deploy.md`: the refusal and its remedy, beside the other reasons a table does not read
- `tools/workflows/README.md`: where a table ends, and what a row below that end does
- `tools/loop/README.md`: the row below the end, among what makes a table `malformed`

### Alternatives rejected

- **Padding a short row with empty cells.** It files a finding from half a row, and the verdict cell may be the missing one.
- **Skipping a blank line inside the table.** It reads a row the copy may have cut, and a wrapped row still splits.

## 5. Production-readiness checklist

- security — closes a count that agrees with itself on a damaged report; no new surface.
- perf / scale — N/A — one length compare per row.
- error / empty / loading states — S1 and S2 name the two damaged shapes, a row of another length and a row below the table's end. AC1 plants one of each, and the arms S2 names plant its other forms.
- observability — `--facts` prints `malformed`, and the error names the row, by its id in S1 and by its line in S2.
- risks — a harness that wraps one honest row reds its landing, and `dispose-with-reason` is the way out; a silent low count is the alternative.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — no tracked report holds either shape, as §4's probes show.
- user docs — `help/deploy.md` lists the refusal and its remedy beside the other reasons a table does not read; `tools/workflows/README.md` states where a table ends, and `tools/loop/README.md` names the row below that end.

## 6. Acceptance criteria

- **AC1** — When `python tools/workflows/review_replay.py --facts <plant>` reads a table with a blank line between
  two rows, and one with a row of too few cells, each prints `table` `malformed`.
  Red when: the `break` stands, or the split loses the cell-count refusal, and rows after the damage vanish.
- **AC2** — When `python deploy_items.py dispose-landing <sha> <report>` runs on either plant, it exits 2, `review` keeps
  its value and the intake stub's log is empty.
  Red when: writer and term agree on a low count.
- **AC3** — When `python tools/workflows/review_replay.py --known <plant> --candidate <record>` reads such a plant, it
  exits 2 printing `malformed`.
  Red when: the replay benchmark scores a table the door refuses.

## 7. Gates

`verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `review-replay selftest` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `spawn-guard self-test` · `govkit selftest`

New arm: tools/workflows/review_replay.py · covers AC1 AC3 · the two inline plants, their failing case the existing `break`, and a split that leaves the cell-count refusal behind · `ARMS_DECLARED` there rises by two

New arm: tools/loop/deploy_fixture.py · covers AC2 · a report holding either plant, its failing case `malformed` meaning a missing column alone · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 58 (HIGH, item H9) of the round-4 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 143, 144); the bullet to unit 144 carries the sentence this unit's own pass needs, because that batch builds last, and no other section moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test`, whose guard Files touched's `tools/workflows/review_replay.py` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §1, §2 S1 and S4, §3, §4, §6 AC1, §7, §10 · re-grounded on HEAD `04fefcde5c`: the cell-count refusal landed in `parse_appendix_rows` (TOOL-dFairHearing-48), so S1 narrows to carrying it through unit 116's split and S2 is what is left to build, the parser is cited in `replay_scorer.py` with its readers and joins Files touched, the tracked population is re-measured, the leg line gains `review-replay selftest`, and line citations and the retired reuse lookup give way to names and the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-28 · §2 S2, §4 Evidence, Supersedes and Files touched, §5 error, observability, migration and user docs, §7 · the built unit's deviation records folded, each checked against the pass commit `31c6c6a24a`: 2026-12-28-build-DEPL-dShippedRelease-137-deviation-1063 (a line below the table that opens or closes on a bar is a row there, and a bar inside a sentence is none), 2026-12-28-build-DEPL-dShippedRelease-137-deviation-1064 (a head cut off from its rows reads `malformed` and no longer `no-appendix`), 2026-12-28-build-DEPL-dShippedRelease-137-deviation-1065 (unit 85's entry of `check_count_reads` holds a report with a row under a blank line to a refusal) and 2026-12-28-build-DEPL-dShippedRelease-137-deviation-1066 (the help page and two kits' READMEs say what a misplaced row does). The leg line gains `govkit selftest`, whose guard `tools/workflows/README.md` trips now that Files touched names it. No status, and no criterion's label, number or text, moved.

## 10. Reuse audit

The seam extended is `read_appendix_table` (unit 116 S1), the loop of
`tools/workflows/replay_scorer.py#parse_appendix_rows`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no table reader, and the class is
`memory/gotchas/parser-drops-rows-it-cannot-place.md`, which a read of the report found, so
no existing seam fits outside that loop. The recall probe surfaced PLAY-dOrderedCharter-24 and TOOL-dTotalRecall-97,
which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does a table parser refuse a row it cannot place" --terms "parser drops rows cannot place cell count header malformed blank line break zip appendix table"`
