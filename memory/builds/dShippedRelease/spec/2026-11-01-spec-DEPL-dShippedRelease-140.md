# DEPL-dShippedRelease-140 — the `mint-` cases move to `tools/govkit/matrix.py`, so no gov-only fact sits in a shipped kit file

**Status:** CLOSED · rev-8 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 32 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-140-round5-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-140-round5-disposal-return.md) | research | DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-11-01-build-DEPL-dShippedRelease-144-token-fix-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-144-token-fix-return.md) | research | DEPL-dShippedRelease-144 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-140-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-140-deviation-1276.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-deviation-1276.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-140-deviation-1277.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-deviation-1277.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-140-deviation-1278.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-deviation-1278.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-140-deviation-1279.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-deviation-1279.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-140-deviation-1280.md](../build/2026-12-30-build-DEPL-dShippedRelease-140-deviation-1280.md) | deviation | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-140-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-140-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-140-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-140-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-140-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-140-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-140-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-140-fold.md) | research | — |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 23 of `reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md`, HIGH, item H2. The specs of units 127
and 128 put a `read_descriptors` walk and a `target_context` call in `tools/integrations/ci/ci_emit.py`. That file ships, its
in-file arms run as the kit's `emitted ci self-test` leg, and an adopter has no registry and no em-dash answer, so
the cases would exit 1 and red that adopter's bar on a fact about gov, the failure unit 54's goal records. In-process calls
also break "a kit imports no sibling", and a second classification walk stands beside `tools/govkit/matrix.py#check_outcome_probes`.
This unit gives every gov-only `mint` case one home in the deployer's own harness, which never travels. Units 122,
126, 127 and 128, orders 30 and 31, built their cases there from the start, so this unit moves none and holds that
none ships. Id 49, item M24, is the same defect's guard half, in
DEPL-dShippedRelease-144.

## 2. Scope (IN)

- **S1** — The door. `python tools/govkit/matrix.py --case <name>` runs one entry of `MINT_CASES`, a dict in that file,
  and exits as that case does. With no argument `main` runs, after `check_outcome_probes`, every entry of
  that dict, `mint-regenerate-kits` too, the one that takes minutes. This unit's pass left that one out, by a constant
  `MINT_HELD`, and printed it as not run. DEPL-dShippedRelease-145 took the constant and those lines out of the same
  file, since without the case the leg saw no kit whose own regenerate stops a landing. An unknown name exits 2 naming
  it. Observed by AC1. NOT OBSERVED by a criterion: that the run with no argument takes every entry.
- **S2** — The home. `mint-moved-kit` (units 122 and 127), `mint-answer-dash` (unit 126), `mint-regenerate-kits` and
  `mint-no-outcome-kit` (unit 128) stand in `MINT_CASES`, where those units wrote them, so none is moved here and
  `tools/integrations/ci/ci_emit.py` is not changed. `mint-moved-kit` prints the lines of `mint` for its kit, held or
  missed. Unit 138's `mint-no-descriptor` and `mint-memory-tree-stop` are left to that unit, whose key on the outcome
  row the second one needs, and their home is `MINT_CASES` too. Observed by AC1.
- **S3** — The liveness term. `check_answers_armed(deploy, descs)` in `tools/govkit/matrix.py` holds unit 127 S2's term.
  It reads the two arguments it is given, plants nothing and makes no copy: it calls `target_context` for the
  `integrations` descriptor of `descs`, which has to hold DEPL-dShippedRelease-126 §8 F2's `[mint-plant]` table, since
  an answer no descriptor names is not graded. Over a descriptor with no plant it is false, so a clone that lost its
  plant is seen. `mint-moved-kit` hands it the clone's answers and descriptors, right after the row that holds the
  clone's `.governance/deploy.toml` to be the blob gov tracks. A caller with no clone hands it `ROOT`'s answers and a
  copy of the descriptor that it planted itself. Observed by AC2.
- **S4** — Nothing gov-only stays. `tools/integrations/ci/ci_emit.py` holds no `mint-` case, no import of govkit by
  name, and no spawn of `tools/push-main.sh`. Its `load_deployer` stays: it loads the deployer's engine from the tree
  where there is one, for the cases `apply-*` and `stop-kit-file-absent`. Those read how an install of this kit ends in
  a project, a fact of the kit, over a source and a project both made in a scratch folder, and no registry, descriptor
  or answer of gov's own. In a project with no deployer each of the six prints `NOT DRIVEN` and exits 0. Unit 127 AC3's
  lander run was never a case of that file, and its home is the arm id 24 states in DEPL-dShippedRelease-144.
  Observed by AC3.
- **S5** — The adopter. A scratch install of the integrations kit runs its `--fixture` and exits 0 with no `mint-` line,
  and `tools/govkit/matrix.py` travels nowhere, so these cases owe no skip. Observed by AC4.

## 3. Non-goals (OUT)

- What `mint-regenerate-kits` runs: DEPL-dShippedRelease-145.
- The leg that reds a respelled answer at its landing, and which answers count: review ids 15 and 49, in
  DEPL-dShippedRelease-144.
- Running every kit's fixture cases in a scratch adopter install, as a gate: the audit's left-shift item, a gate of
  its own.
- A `[gate_leg.gov]` value on `emitted ci self-test`: nothing gov-only stays in that leg's arms to scope. The cases that
  load the deployer hold a fact of the kit, and say `NOT DRIVEN` where a project has none.

### Edges

- **consumes-from** `DEPL-dShippedRelease-122` — AC1's `mint-moved-kit` and §7's arm, with `MINT_CASES` and the door `--case`, which this unit finds built in `tools/govkit/matrix.py`
- **consumes-from** `DEPL-dShippedRelease-126` — AC3's `mint-answer-dash` and §7's arm, which this unit finds built in `MINT_CASES`
- **consumes-from** `DEPL-dShippedRelease-127` — S2's term, `check_answers_armed`, AC1, AC2 and §7's arm, which this unit finds built in `tools/govkit/matrix.py`
- **consumes-from** `DEPL-dShippedRelease-128` — S1, S2 and §7's first arm, which this unit finds built in `MINT_CASES`
- **hands-off** `DEPL-dShippedRelease-138` — AC18's and AC19's cases, which that unit writes, whose home is `MINT_CASES` and never `tools/integrations/ci/ci_emit.py`
- **hands-off** `DEPL-dShippedRelease-145` — `MINT_CASES` and `--case`, the home of that unit's run
- **hands-off** `DEPL-dShippedRelease-144` — `MINT_CASES` and `check_answers_armed`, which ids 15, 17, 24 and 49 read

## 4. Design

### Evidence

- The `[[gov_only_pin]]` row of `tools/govkit/registry.toml` for `{prefix}/govkit/*` reads "the deployer itself, which never travels", and an `[[exempt_leg]]` row there exempts `govkit acceptance matrix` on the same ground.
- The comment of `tools/push-main.sh#run_minter` says govkit stays in gov, so `mint` never runs at an adopter.
- `tools/govkit/matrix.py#main` took no argument at `04fefcde5c`, and calls `#check_outcome_probes` there first, which already walks `read_descriptors`. DEPL-dShippedRelease-122 gave it `--case`.
- `tools/gate-legs.json` gives `govkit acceptance matrix` a ceiling of 7030, where unit 8 §5 prices `emitted ci self-test` at "seconds at most", and no spec supersedes that line.
- `tools/govkit/upgrade_steps.py#resolve_shell_argv`, which `govkit.py` imports, is one `matrix.py` can call and `ci_emit.py` may not, because a kit imports no sibling.
- `git grep -l` over the spec folder finds the six case names in units 122, 126, 127, 128 and 138 alone. PINNED at `e4c33972`.

### Supersedes

- The four built units were built to the rows below on them, and their own specs say so now. Unit 138's spec says so since its rev-12.
- Unit 122 AC1's and AC3's `python ci_emit.py --fixture --case`, and §7's second New arm: the door of S1, with AC3's run at id 24's arm.
- Unit 126 AC3's command and §7's New arm: the door of S1.
- Unit 127 AC1's and AC2's command: the door of S1, and §7's New arm reads `tools/govkit/matrix.py`. Its S2 stands: the term is called on the clone, as S3 here says.
- Unit 128 S1's home, AC1's and AC2's command, and §7's first New arm's home.
- Unit 138 AC18's and AC19's command, and §7's `ci_emit.py` arm: the door of S1.
- Each unit's `tools/integrations/ci/ci_emit.py` line under Files touched, for these cases.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_answers_armed` | function, `tools/govkit/matrix.py`, built by DEPL-dShippedRelease-127 | `py.function`, OK by `--suggest` at writing |
| `MINT_CASES` | constant, `tools/govkit/matrix.py`, built by DEPL-dShippedRelease-122 | none |
| `--case` | flag of `tools/govkit/matrix.py`, built by DEPL-dShippedRelease-122 | none |
| `check_adopter_fixture` | function, `tools/govkit/matrix.py` | `py.function`, OK by `--suggest` at the fold |
| `mint-not-shipped` | key of `MINT_CASES` | none |

### Files touched (estimate)

- `tools/govkit/matrix.py`: the lines `#check_moved_kit` prints for S2, and `#check_adopter_fixture`, the arm of AC4. The case this unit's pass left out in `#main` and `#print_verdict` is back by DEPL-dShippedRelease-145, S1

The emitter, `ci_emit.py`, is not changed.

### Alternatives rejected

- **Keeping each case in `ci_emit.py` with a named skip, moving only the walk.** It leaves two clone builders in two kits, with no shared home, a bash spawn that kit cannot resolve, and a leg priced at seconds running clones.
- **A `[gate_leg.gov]` value on the leg.** It scopes the leg at an adopter and leaves a gov-only import in a shipped file.
- **A ctx override on `check_outcome_states`.** With unit 145 the population reads `cmd_mint`'s exit, so no classification needs a second context.

## 5. Production-readiness checklist

- security — N/A — fixture code in one gov file, which travels nowhere.
- perf / scale — the clone cases run in the leg whose ceiling is 7030 and never in the one priced at seconds. S1 runs one case alone, and a run with no argument takes every one, the one that takes minutes too, since DEPL-dShippedRelease-145.
- error / empty / loading states — S1 names the unknown case, and each case has its own failures.
- observability — each case prints the lines its unit states.
- risks — a case of `mint` written into `ci_emit.py` later reds AC3 and `mint-not-shipped`. The leg sees a kit whose own regenerate stops a landing by `mint-regenerate-kits` alone, and holds the route, its context and the tokens by `mint-moved-kit`, `mint-no-outcome-kit` and `mint-descriptors`.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — N/A — no surface a reader of `help/` meets changes.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/matrix.py --case mint-moved-kit` runs at gov's root it exits 0 printing
  `ci-not-declared`, and `--case nope` exits 2 printing `nope`.
  Red when: a moved case lost its plant, or a misspelt name reads as an empty run.
  cost: one clone and one `mint`, under 20 seconds, PINNED at `e4c33972`; the clone alone took 44 s across two volumes, PINNED at `04fefcde5c`.
- **AC2** — When `python -c` calls `check_answers_armed` with `ROOT`'s tracked `.governance/deploy.toml` and a copy of the
  `integrations` descriptor that the caller planted, it returns true naming `answers.stream_ownership`. With that answer
  respelled in the loaded dict it returns false, and so it does over the descriptor with no plant.
  Red when: the term reads a fixture, so a respelled answer leaves it green over an empty population, or it plants for
  itself, so a clone that lost its plant reads true.
- **AC3** — When `git grep -n -e 'mint-' -e 'push-main.sh' -e 'target_context' -e 'read_descriptors' -e 'import govkit' -- ci_emit.py`
  runs at the close in the `tools/integrations/ci` folder, it prints nothing.
  Red when: a gov-only case stays in a file that ships.
- **AC4** — When `python tools/govkit/govkit.py apply --target <scratch> --kits <ids>` has run, `<ids>` being `integrations`
  and every kit it requires, since `apply` refuses `integrations` alone, and the installed `ci_emit.py --fixture` runs in
  `<scratch>`, that fixture run exits 0 and its output holds no `mint-` line.
  Red when: a case bound to gov's tree reds an adopter's bar.
  fixture: a scratch adopter install under `%TEMP%`; the tree holds none today.
  The pass ran that `apply` by hand and each installed case by its name. The whole `--fixture` in one run, with its exit 0,
  is OWED, as the unit's acceptance ledger says, and `mint-not-shipped` of §7 is the arm that runs it.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `offer selftest` · `kit walk selftest` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/govkit/matrix.py · covers AC1 AC2 · `mint-moved-kit` and `check_answers_armed`, its failing case `stream_ownership` respelled in the loaded dict · none

New arm: tools/govkit/matrix.py · covers AC4 · `mint-not-shipped`, the installed `--fixture` over the files an install lands, its failing case one `mint-` case written into the installed emitter · none

`mint-not-shipped` writes into a scratch project the files that the kit and all it requires land, as `resolve_entry`
answers them. It holds that no program of the deployer is among them, that the installed `--fixture` exits 0 with no
word of `mint-`, and that a case there says it was not driven. It runs no `apply`: that would run each kit's adopter,
which no case of the fixture reads. The arm is not in the emitter, which AC3 asks to hold no such word and which would
need the deployer to install itself.

## 8. Open questions

- **F1 — Which cases move?** The report's fix moves S1's walk and unit 127 S2's term, and keeps in `ci_emit.py` the
  cases that spawn `mint` as a child. Options: (a) as the report states, with a named adopter skip on each case left;
  (b) every gov-only case moves. (a) leaves two clone builders in two kits for ids 16, 17, 32 and 48 to fix twice, and
  a bash spawn id 17 must resolve inline. (b) restates five units' commands and leaves nothing to skip. RESOLVED (agent,
  2026-11-01, delegated): (b), rung 3, one home for one family of cases. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 23 (HIGH, item H2) of the round-5 spec audit.
- rev-2 · 2026-12-26 · §1, §2 S3, §4, §6 AC1, §10 · re-grounded on HEAD `04fefcde5c`: `target_context` grades an answer only where a descriptor names it, so `check_answers_armed` reads a copy that does (DEPL-dShippedRelease-126 §8 F2), the harness, the lander and the registry rows are cited by symbol, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-3 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-4 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-5 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-30 · §1, §2 S1 to S4, §3's last non-goal and its edges to units 122, 126, 127, 128 and 138, §4 Evidence, Supersedes, Inventory and Files touched, §5's security, perf, error, observability and risks lines, §6 AC2 and AC4, §7's leg line and arms, §10 · the built unit's deviation records folded, each checked against the pass commit `bc92b01674`: 2026-12-30-build-DEPL-dShippedRelease-140-deviation-1276 (a run with no argument leaves out `mint-regenerate-kits` and names it), 2026-12-30-build-DEPL-dShippedRelease-140-deviation-1277 (the units before wrote each case in the matrix, so none moves and the emitter is not changed), 2026-12-30-build-DEPL-dShippedRelease-140-deviation-1278 (the liveness term plants nothing and reads what its caller hands it), 2026-12-30-build-DEPL-dShippedRelease-140-deviation-1279 (the emitter keeps `load_deployer` for its own install cases) and 2026-12-30-build-DEPL-dShippedRelease-140-deviation-1280 (the arm of AC4 is `mint-not-shipped`, and its `apply` names every required kit); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-140-fold. No status and no criterion's label or number moved.
- rev-8 · 2026-12-30 · §2 S1, §4 Supersedes, Inventory and Files touched, §5's perf, observability and risks lines · a run with no argument takes every entry of `MINT_CASES`, `mint-regenerate-kits` too: DEPL-dShippedRelease-145 reversed the exception that rev-7 folded and took out its constant and its lines, by its record 2026-12-30-build-DEPL-dShippedRelease-145-deviation-1283; unit 138's spec spells its two cases on the door of S1 since its rev-12; read against `tools/govkit/matrix.py` at 1797a98cb9, by the brief 2026-12-30-prompt-DEPL-dShippedRelease-138-spec-legs-brief. No status and no criterion moved.

## 10. Reuse audit

The seam extended is `tools/govkit/matrix.py#check_outcome_probes` and `#main` there, the deployer's own harness.
`mint-not-shipped` is one more entry of the `MINT_CASES` that DEPL-dShippedRelease-122 built there, on
`tools/govkit/fixture_target.py#build_target`.
The scout's record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names the outcome grammar and not
`matrix.py`, the seam the report's citation found, which holds at `04fefcde5c`, as the since-retired `reuse_lookup` probe
missed it. The recall probe surfaced DEPL-dCarriedReceipt-6 and this round's report,
which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "which gate module holds a walk over kit descriptors for gov only facts" --terms "matrix check_outcome_probes read_descriptors adopter skip shipped kit gate_leg gov-only fixture cases sibling import"`
