# DEPL-dShippedRelease-98 — One table of remote shapes drives the predicate, the strip and the block, and fails on a disagreement

**Status:** CLOSED · rev-4 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 20 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md) | research | DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-98-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1137.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1137.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1138.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1138.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1139.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1139.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1140.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1140.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1141.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1141.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-98-deviation-1142.md](../build/2026-12-29-build-DEPL-dShippedRelease-98-deviation-1142.md) | deviation | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-98-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-98-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-98-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-98-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-98-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-98-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-98-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-98-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-100 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-93 DEPL-dShippedRelease-103 DEPL-dShippedRelease-92 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-90 DEPL-dShippedRelease-86 DEPL-dShippedRelease-91 DEPL-dShippedRelease-105 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-104 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-106 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 48 of `reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md`, HIGH, which shares item H7 with ids 22, 33 and 93
(DEPL-dShippedRelease-96, -97, -99). Unit 64 §10 calls `test_credential_bearing` the reused seam while
its S1 minted a second predicate that diverged from it, and no table planted the shape they parted on. Two
predicates hold one rule across the kit boundary. This unit gives that rule one table and a test that reads
every end that holds it.

It also repairs the rule, for the ask DEPL-dShippedRelease-172. The predicate, the strip and the block agreed on
some malformed addresses and were wrong together, so a table alone would have held them to the wrong answer.

## 2. Scope (IN)

- **S1** — The table. `PUBLIC_REMOTE_PLANTS` in `tools/govkit/selftest.py`, which units 63 and 96 landed, gains a
  column, whether the address holds a credential, beside the value a receipt records of it, and the shapes it
  lacked: `ssh+git://git@example.invalid/g`, those of S4, and others of both kinds. It is the one table, with no
  second beside it. Observed by AC1.
- **S2** — The check. `check_remote_shapes()` in the same file drives each row through
  `tools/govkit/upgrade_steps.py#test_credential_bearing`, `derive_public_remote`, over a scratch repository
  whose `origin` is the row's address, and `test_remote_userinfo`, loading the block from
  `tools/lib/remote_userinfo.py` or from the copy it is handed. It reads a fourth end too, the shipped
  `tools/run-gates/receipt_fields.py#check_release_field`, over the address and over what was recorded of it. It
  returns a mapping from each row the ends part on to what each of them answered, empty when none does. A row is
  named as the table spells it, its secret and its host as holes. Observed by AC1, AC2.
- **S3** — The record. The docstring of `tools/lib/remote_userinfo.py` says that the block is a copy for the far
  side of the kit boundary, that it reuses nothing at run time, and that the table of S1 is what keeps the two
  agreed. Unit 64's spec is not edited: its §5 was corrected by its own rev-5, and the first sentence of its §10
  still calls the predicate the seam reused. Observed by AC2.
- **S4** — The repair. The predicate and the block see a password in four places where both answered no: behind an
  `@` that opens the userinfo, where a token is seen too; behind the bare user of an ssh address; with a raw `/`
  in it; and in the scp form, `user:<secret>@host:path`. The predicate reads the scp form only under a key that
  holds an address, and its proxy form sees the opening `@` and the raw `/`. The redactor,
  `render_redacted_config`, took out the first two already, and now takes out a password with a raw `/`, and one
  in the scp form inside a key that holds an address. The strip takes the secret out of the first two and records
  `null` for the other two. It also records `null` where an `@` is left behind once it has taken a userinfo out.
  Observed by AC1.

## 3. Non-goals (OUT)

- Merging the block and the predicate: the kit boundary is unit 64's reason, and it stands.
- A repo-wide audit of URL classifiers: the audit's left-shift item is this table's class, over two
  callers.
- A text that reads as an address with no secret in it: `https://user:12/x@host`, a port and a path, as is a
  password that opens with the `/`; `https://a/b@host`; and `user:<secret>@host/path`, with no second `:`. To
  refuse one is to refuse a correct address of the same shape, so no end sees a secret there. The docstrings of
  the predicate, the block and the receipt check say so.

### Edges

- **consumes-from** `DEPL-dShippedRelease-96` — `derive_public_remote`, the strip this unit's table drives and S4 repairs, and the ssh rows of the table
- **consumes-from** `DEPL-dShippedRelease-97` — `test_remote_userinfo`, the block this unit's table drives and S4 repairs
- **consumes-from** `DEPL-dShippedRelease-64` — `tools/lib/remote_userinfo.py`, whose docstring S3 rewrites, and §10's claim, which that docstring answers
- **consumes-from** `DEPL-dShippedRelease-63` — the plant table, `PUBLIC_REMOTE_PLANTS`, which S1 extends
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 61, 68)

## 4. Design

### Evidence

- Unit 64 §10 opens on `test_credential_bearing` as the seam reused, and its S1 mints `test_remote_userinfo`.
- Unit 64 §5, since that spec's rev-5: no arm holds the two predicates agreed yet, and this unit is the one that makes one table grade both ends.
- `tools/govkit/selftest.py` runs in a gov checkout, where both kits' files are present.
- At `2cd6644a49^`, the parent of this unit's pass, the predicate and the block both answer no for each shape of S4, read by a scratch probe over the table's rows. The receipt check failed only a password behind an odd `@`, by its password test.

### Supersedes

- Unit 64 §10's "seam reused" sentence, by the docstring of S3 and not by an edit.
- Unit 63 §7's arm: `check_public_remote` reads the table through `check_remote_shapes`, at every end.
- Unit 63 S1's reading that an scp-shaped remote stands, for one that holds a password.
- Unit 97 S2's password test and the line it alone printed: the block sees what that test saw. With them go the shapes that unit's arm typed.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_remote_shapes` | function, `tools/govkit/selftest.py` | `py.function`, OK by `--suggest` at writing |
| `SPLIT_PASSWORD`, `SPLIT_USERINFO_RE`, `SCP_PASSWORD_RE`, `ADDRESS_KEY_RE` | module constants, `tools/govkit/upgrade_steps.py` | none |
| `REMOTE_PASSWORD_RE` | module constant, `tools/lib/remote_userinfo.py`, inlined in `tools/run-gates/receipt_fields.py` | none |

### Files touched (estimate)

- `tools/govkit/selftest.py`: S1, S2, and the arm of §7
- `tools/govkit/upgrade_steps.py`: S4, the predicate, its proxy form and the redactor
- `tools/govkit/govkit.py`: S4, the strip, `derive_public_remote`
- `tools/lib/remote_userinfo.py`: S3, S4
- `tools/run-gates/receipt_fields.py`: S4, the inlined block; `PASSWORD_RE` and the line only it printed are gone
- `tools/run-gates/check-receipt.py`: `check_source_arms` keeps one address with a credential, for the one line that names one. An installed copy cannot read a table of gov's own suite, so each credential shape it typed is a row of S1's table, which the suite reads through the same shipped reader
- `help/upgrade-steps.md`: what §5 names
- `memory/map/generated/symbols.json`: the symbol map, rendered again for the new function
- the build's generated indexes, rendered again for the records of the pass

## 5. Production-readiness checklist

- security — S4 makes the check at the write boundary, the config guard of an update step and the read side stricter together, and no line that the strip or the receipt check prints holds a value. A finding of `check_remote_shapes` may show the planted secret, which is no real one.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — the criteria of §6 name each refused and empty state.
- observability — each state prints the line §2 names, on green and red.
- risks — the table holds only the shapes it lists, and a shape outside it can still diverge; DEPL-dShippedRelease-99's re-read is the write's backstop. S4 is stricter: an update step that ran before may now be refused, and a correct address whose path itself holds `@x:` reads as a password in the scp form and is recorded as `null`.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — `help/upgrade-steps.md` says that an update step is refused over a password in the scp form, in a
  key that holds an address, and over one with a raw `/` in it, and says what is not seen. Its section on where
  an install came from says that such an address of gov is recorded as `null`.

## 6. Acceptance criteria

- **AC1** — When `python -c` imports the arm and calls `check_remote_shapes()` on the tree, it returns
  an empty mapping, and the line it prints counts every row of `PUBLIC_REMOTE_PLANTS` as read and none as parted.
  Red when: the table reads fewer ends than it names, so an empty population passes.
- **AC2** — When the block's `:` clause is cut from a scratch copy of `remote_userinfo.py` and the call
  repeats over that copy, it names the row that holds the shape `ssh://u:tok@example.invalid/g`, spelled
  `ssh://user:{pw}@{host}/g`, and the block as the end that changed. When the predicate's scp rule alone is taken
  out it names `user:{pw}@{host}:g` and the predicate, and when the strip alone stops at the first `@` it names
  `https://user:{pw}@{pw}@{host}/g` and the strip.
  Red when: two ends diverge with no finding.

## 7. Gates

`recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · `check_public_remote`, which reads the whole table through `check_remote_shapes`, then breaks one rule at one end alone, three times: the block's `:` clause cut from a scratch copy, the predicate's scp rule taken out, and the strip stopped at the first `@`. Each run is handed the row it must name and one clean row, and must name the first alone · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 48 (HIGH, item H7) of the round-2 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 125); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §2 S2, §4, §10 · re-grounded on HEAD `04fefcde5c`: the predicate's module is named, since it landed in `tools/govkit/upgrade_steps.py`, and S2 states how a row reaches a function that takes a root, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-29 · §1, §2 S1 to S3 and the new S4, §3 the unseen texts and Edges, §4, §5 security, risks and user docs, §6 AC1 and AC2, §7 · the built unit's deviation records folded, each checked against the pass commit `2cd6644a49`: 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1137 (the landed table is extended, and the call returns a mapping: S1, S2, Supersedes, Inventory, AC1), 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1138 (the rule is repaired at the predicate, the strip and the block, for the ask DEPL-dShippedRelease-172: §1, S4, §3, Evidence, Files touched, §5 security and risks), 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1139 (the second password test and its line are gone, and the receipt arm types one address with a credential: Supersedes, Files touched; its clause that the arm keeps one address for each line is not folded, since `check_source_arms` still holds more than one under the line for an address that is a path), 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1140 (a fourth end is read, and the arm breaks each of the three, each time over the row it must name and a clean one: S2, AC2, §7), 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1141 (the block's docstring says what S3 asks and unit 64's spec is not edited: §1, S3, Edges, Evidence, Supersedes) and 2026-12-29-build-DEPL-dShippedRelease-98-deviation-1142 (the help page, the symbol map and the build's generated indexes, the map's guard adding the leg `recall floor`: Files touched, §5, §7), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-98-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seam extended is unit 63's shape table in `tools/govkit/selftest.py`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names no comparer of two predicates, and none has
landed at `04fefcde5c`, so no existing seam fits for the compare. The recall probe surfaced unit 63 and report item
H7, and the gotcha `second-implementation-is-not-a-second-opinion` the report names is this class.

Recall terms used:
`python tools/memory-recall/query.py "what makes an ssh url with a password credential bearing" --terms "test_credential_bearing SSH_BARE_USER_SCHEMES userinfo ssh password source_remote receipt strip derive_public_remote"`
