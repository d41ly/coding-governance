# DEPL-dShippedRelease-142 — `record-clean` compares the return's `key` with this landing, so a stale clean return is refused

**Status:** CLOSED · rev-4 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 16 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-140-round5-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-140-round5-disposal-return.md) | research | DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-142-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1074.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1074.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1075.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1075.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1076.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1076.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1077.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1077.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1078.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1078.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-142-deviation-1079.md](../build/2026-12-28-build-DEPL-dShippedRelease-142-deviation-1079.md) | deviation | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-142-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-142-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-142-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-142-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-142-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-142-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-142-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-142-fold.md) | research | — |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 40 of `reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md`, HIGH, item H4: `record-clean`
left the return's `key` unread. The harness builds that key from the kind, the round and both ends of the range, and every
return carries it. So the previous landing's clean return, or one re-used after a re-fire, wrote `## Verdict: CLEAN` under
a range line the verb took from the pin, and no later term could catch it. It needed no adversary, only a wrong file
argument. This unit reads the key, holds its range to this landing, and writes the record's range line from it. Unit 135
says at its fifth revision that the `key` names the range and that this unit reads it, so nothing is repaired there.

## 2. Scope (IN)

- **S1** — The row. `write_clean_record` admits a return only when `key` opens
  `diff-review-r<round>-<base12>-<head12>-` and names this landing: `<round>` is the return's `round`, `<head12>` the first
  12 hex of the verb's `<sha>`, and `<base12>` the first 12 hex of the tip before the landing. That tip is held by the rule a
  report's range is held to, DEPL-dShippedRelease-90's, now `test_range_names_landing` and serving both, because two nodes
  can pin two tips for one landing. On the node that landed, the recorded tip passes, and so does the one the graph answers.
  On a node that derives its tip, a return which starts later refuses, exit 2, writing nothing, printing
  `record-clean — <sha8> · unpinned · <why>`: it may be the honest one of the node that landed. The key is read last, after
  unit 135 S1's keys, so a return of another kind still prints `shape`. Observed by AC1, AC2, and the reads of another
  node's tip by the first arm of §7.
- **S2** — The refusal. A `key` naming another landing's range or another round, absent, or holding an `unresolved-` subject
  refuses, exit 2, writing nothing, printing `record-clean — <sha8> · not a clean return · key`, unit 135 S2's line.
  Observed by AC1, AC2.
- **S3** — A refused pin. Where the pin refuses there is no tip to compare with, so the verb refuses, exit 2, printing
  `record-clean — <sha8> · pin refused · <why>`, writing nothing. `<why>` is the pin's own words, such as that no merge
  the lander prepared is on the first-parent line of the commit. Unit 114 S3 already sends that landing to `dispose-with-reason`, and
  unit 138 S35 refuses on `dispose-landing` too. Observed by AC3.
- **S4** — The plants. Each clean return `tools/loop/deploy_fixture.py` builds for units 113, 114 and 135 carries the
  `key` that landing's pin derives, so those criteria stand. Observed by AC4.

## 3. Non-goals (OUT)

- `inputPrint`, the key's last field: it hashes the run's inputs, so nothing here can derive it, and S1 compares the
  prefix.
- A spec's statement of what a return lacks citing the line it read: the audit's left-shift item.
- A fixture planting another range against every verb that admits a return: the audit's left-shift item.
- The harness: `tools/workflows/tier2-review.js` keeps its key.

### Edges

- **consumes-from** `DEPL-dShippedRelease-135` — S3, §3's third bullet, §4's row and §5, which this unit restates
- **consumes-from** `DEPL-dShippedRelease-113` — S1's verb and S4's refusals
- **consumes-from** `DEPL-dShippedRelease-114` — §4's table and the `review-harness-return` case, whose plants gain the key
- **consumes-from** `DEPL-dShippedRelease-109` — `read_pin_range`, S1's base

## 4. Design

### Evidence

- `tools/workflows/tier2-review.js#deriveSubjectPair`: two full SHAs give `<base12>-<head12>`, and anything else `unresolved-<hash>`.
- `#deriveReviewKey` there answers `` `${kind}-r${round}-…-${inputPrint}` ``, the run holds it as `reviewKey`, and every return carries it as `key`: both clean ones, each deferred one through `#renderDeferral`, and the success one.
- The file defaults `kind` to `diff-review`, and unit 14 S3's pin passes that kind with a full `base` and `head`.
- Unit 109 S3: `read_pin_range` reads `base` from that pin's JSON line, so the range is comparable with no new door. Two nodes can answer two tips: the one the lander recorded, and the one the graph derives.
- Unit 135 §3's third bullet and its §4 table say at rev-5 that `key` names the range reviewed and that this unit reads it. Both agree with the functions above.

### What the admission reads

Unit 135 §4's table, with its last row changed and this row added.

| Key | Read | Why |
|---|---|---|
| `key` | opens `diff-review-r<round>-<base12>-<head12>-`, its round the return's and its range this landing's, by S1 | a clean return for any other range is no review of this landing |
| `root`, `identity`, the rest | ignored | nothing in the record depends on them |

### The range line of the record

It is written from the `key`, once S1 finds that range to be this landing's, and not from the pin. The review ran over that
range, and another node may have pinned it. So the close's term `landing` reads what the review ran over, and the same
return gives the same record on each node.

### Supersedes

- Unit 135 §3's third bullet, "Binding a return to the landing", which hands the read to this unit: this unit binds it, and the bullet needs no correction.
- Unit 135 S3, both sentences: the range line is the `key`'s and no longer the verb's own, so the `landing` term reads the review's range, and a stale `diff-review` return now fails S1.
- Unit 135 §4's row `root`, `key`, `identity`, the rest, and §5's "this unit leaves that unread" with its range line and its statement that the clean return of an earlier landing passes: §4 and §5 here.

### Files touched (estimate)

- `tools/loop/deploy_items.py`: S1, S2, S3, the range line of §4, and the row `clean-words-one-set` of §7
- `tools/loop/deploy_fixture.py`: S4, the cases of §6 and the arms of §7
- `tools/loop/README.md`: the `key` among the keys read, and each new refusal
- `help/deploy.md`: what each new refusal means and what to do on it
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: the refusals named
- `memory/map/generated/symbols.json`: the generated symbol list, re-rendered

### Alternatives rejected

- **Comparing the whole key.** `inputPrint` hashes the lens set, the specs and the round's context, which the verb cannot derive and which change no binding.
- **A new `landing` field on the harness return.** A second key for the fact the first one states, in a file this build does not own.

## 5. Production-readiness checklist

- security — the verb stops certifying another landing's review. What stays unseen: the key is not signed, so a session able to write a return can write its key, the exposure units 83 to 90 §5 state; and a clean return for this same range at an earlier round still passes, since it reviewed these bytes.
- perf / scale — N/A — one string compare per disposal.
- error / empty / loading states — S1 names the `unpinned` return, S2 the key states and S3 the refused pin. A dead pin read stays unit 138 S34's and S17's line.
- observability — the refusal names `key`, and the `unpinned` and `pin refused` lines say why.
- risks — a harness that respells the key is a miss of `engine-walk`, ahead of a real run: the row `clean-words-one-set` holds how the key opens, and how its two ends are cut, to the harness's script. `dispose-with-reason` is the way out for a landing that meets one first.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — `help/deploy.md`, `tools/loop/README.md` and both copies of the verbs guide say what the new refusals mean, where each said that the clean return of an earlier landing passes or that the verb does not check it.

## 6. Acceptance criteria

- **AC1** — When `python deploy_items.py record-clean <sha> <return.json>` runs on a clean return whose `key` names another
  landing's range, it exits 2 printing `key`, and `git status --porcelain` lists no new record.
  Red when: a stale clean return writes `## Verdict: CLEAN` for an unreviewed landing.
- **AC2** — When it runs on a clean return with `key` absent, and on one holding an `unresolved-` subject, each exits 2
  printing `key`.
  Red when: a return with no bound range passes on the verb's own range line.
- **AC3** — When `python deploy_fixture.py --case record-clean-pin-refused` runs the verb on a landing whose pin refuses, it
  exits 2 printing `pin refused` and the pin's own words, that no merge the lander prepared is on the first-parent line of
  the commit, and no record is written.
  Red when: a refused pin raises, or a return passes with no base to compare.
- **AC4** — When `python deploy_fixture.py --case review-harness-return` and unit 135 AC3's two clean returns run, each
  `key` is derived from that landing's pin, and each writes `## Verdict: CLEAN`.
  Red when: the admission refuses a real clean return, or a plant carries a typed key.

## 7. Gates

`recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `integrations release`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC4 · `record-clean-stale-key`, its failing case the `key` row cut from the admission · none
New arm: tools/loop/deploy_fixture.py · covers none · the row `clean-words-one-set` of `VERDICT_SETS`, which `engine-walk` asks, gains how the key opens and how its two ends are cut, its failing case a scratch copy of `tools/workflows/tier2-review.js` with the key respelled or an end cut shorter · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 40 (HIGH, item H4) of the round-5 spec audit.
- rev-2 · 2026-12-26 · §4, §10 · re-grounded on HEAD `04fefcde5c`: the key still opens with the kind, the round and both ends of the range on every return, unit 135 is cited by its headings, line citations become names, and the retired reuse lookup gives way to the scout's record; no scope or criterion moved, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-3 · 2026-12-27 · §7 · the leg line gains `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-4 · 2026-12-28 · §1, §2 S1 to S3, §4 Evidence, What the admission reads, The range line of the record, Supersedes and Files touched, §5 error, observability, risks, testing and user docs, §6 AC3, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `68c9e8eea8`: 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1074 (the `key` is held to the landing by the rule a report's range is held to, so the return of another node passes or reads `unpinned`; S2 and §10 follow), 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1075 (a refused pin is printed in the pin's own words), 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1076 (the record's range line is written from the `key`, so unit 135 S3's first sentence no longer stands), 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1077 (the row `clean-words-one-set` holds the form of the key to the harness's script, and §7 names that arm), 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1078 (the kit's README, the help page, both copies of the verbs guide and the generated symbol list) and 2026-12-28-build-DEPL-dShippedRelease-142-deviation-1079 (unit 135 says at rev-5 that the `key` names the range and that this unit reads it). The leg line gains `recall floor` and `recall floor arms`, whose guards the rendered guide and the symbol list trip. No status, and no criterion's label or number, moved.

## 10. Reuse audit

The seam extended is `write_clean_record` (units 113 and 135), read against
`tools/workflows/tier2-review.js#deriveReviewKey`, the seam the report's citation found. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no reader of a harness return's key, and at
`04fefcde5c` no Python file reads one, so
no existing seam fits outside those two but the range rule of DEPL-dShippedRelease-90, which this unit splits from
`test_report_names_landing` as `test_range_names_landing`. The recall probe surfaced units 135 and 113, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "what binds a harness clean return to the landing it reviewed" --terms "reviewKey key deriveSubjectPair record-clean return base head round stale clean landing"`
