# DEPL-dShippedRelease-122 — `mint` reads a regenerate exit through the accepted-outcome rule, so a declared stop lands

**Status:** CLOSED · rev-10 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 30 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md) | research | DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-122-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-122-deviation-1254.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-deviation-1254.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-122-deviation-1255.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-deviation-1255.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-122-deviation-1256.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-deviation-1256.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-122-deviation-1257.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-deviation-1257.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-122-deviation-1258.md](../build/2026-12-30-build-DEPL-dShippedRelease-122-deviation-1258.md) | deviation | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-122-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-122-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-122-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-122-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-122-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-122-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-122-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-122-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-123 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-124 DEPL-dShippedRelease-119 DEPL-dShippedRelease-121 DEPL-dShippedRelease-120 DEPL-dShippedRelease-125 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 47 of `reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md`, HIGH, item H8. Unit 87 prices
`render`'s exit 3 for `apply` and `update` only. `cmd_mint` also runs each `[[regenerate]]` argv and fails on
any non-zero exit (`tools/govkit/govkit.py#cmd_mint`), unit 8 S6 makes `render` the kit's regenerate row,
and gov declares no `[gate_runner.ci]`. Once an integrations file moves, `push-main.sh --prepare` prints
`FAILED · regenerate exited 3` and resets, so gov can land no change to that kit. This unit teaches the
third caller what `update` already knows.

## 2. Scope (IN)

- **S1** — The route. `cmd_mint` classifies each regenerate exit by `classify_outcome(root, desc, ctx, rc)`
  and `outcome_accepted(rc, oc, declares_outcome_for(desc, rc))`, as `update` does in
  `tools/govkit/govkit.py#_cmd_update`. An exit of 0 takes the route too: one whose own row asks for a result
  that is not there is refused, as `update` refuses it, where `mint` accepted every 0 before. A refused exit
  prints the `FAILED` line, then a line naming the entry whose declared outcomes accept no such exit, since
  `regenerate exited 0` alone does not read as a failure, then the end of the argv's output, and returns 1.
  S31 of DEPL-dShippedRelease-138, still to be built, asks for every exit 0 to stand again and for a key on
  the row that `mint` may accept. Observed by AC1, AC2, AC3, and at an exit 0 by the first arm of §7.
- **S2** — The context. `ctx` is `derive_home_ctx(root, eid, desc)`, the context `derive_regenerate_argvs`
  resolves the argv by, built for each raised entry ahead of its regenerate loop. So a probe names the kit
  folder the argv it judges ran from. `cmd_mint` calls neither `load_deploy` nor `target_context`, so no answer
  of gov's own `.governance/deploy.toml` can end a landing. An accepted non-zero exit prints
  `mint: <eid> · <means> · regenerate stopped` and goes on. Observed by AC1.
- **S3** — Every caller, named. `update` already classifies, `selfcheck --fix` prints the argvs and runs
  none, and `tools/run-gates/regen.py` reads a `[[regenerate]]` row only when it carries `stage`, which
  unit 8 S6's row does not. NOT OBSERVED: a statement of what stands, each cited in §4.

## 3. Non-goals (OUT)

- A mode of `render` that exits 0 on no table: §8 F1.
- A checklist item that a new exit lists every caller of its argv: the audit's left-shift item, and S3 is
  its one instance.

### Edges

- **consumes-from** `DEPL-dShippedRelease-87` — `EXIT_NOT_DECLARED`, the exit this unit routes
- **consumes-from** `DEPL-dShippedRelease-8` — S6's `[[regenerate]]` row
- **consumes-from** `DEPL-dShippedRelease-120` — the `code = 3` row, which accepts the exit in gov's own root
- **hands-off** `DEPL-dShippedRelease-126` — S1's route and S2's `ctx`, already the one S2 of that unit asks for, which it finds built (round-4 id 1)
- **hands-off** `DEPL-dShippedRelease-127` — AC1, AC3 and §5, which that unit restates (round-4 id 21)
- **hands-off** `DEPL-dShippedRelease-128` — S1's route, whose population that unit runs (round-4 id 54)
- **hands-off** `DEPL-dShippedRelease-138` — the text and code the batch repairs, S1's reading of an exit 0 among them (round-4 ids 45, 46)
- **hands-off** `DEPL-dShippedRelease-140` — AC1's `mint-moved-kit`, `MINT_CASES` and the door `--case`, which that unit finds built in `tools/govkit/matrix.py`, so this unit leaves it no case to move out of the emitter (round-5 id 23)
- **hands-off** `DEPL-dShippedRelease-145` — S1's route, which that unit's population runs, and S2's `ctx` ahead of the loop and AC1's `build_mint_clone`, which it finds built (round-5 id 3)
- **hands-off** `DEPL-dShippedRelease-144` — AC1 and AC3, observed in this unit's own pass and graded again at order 31 by unit 127's proof; the batch restates them, and its S22 gives AC3's run an arm (round-5 ids 4, 20, 24, 48)

## 4. Design

### Evidence

- Before this unit's pass, the regenerate loop of `tools/govkit/govkit.py#cmd_mint` returned 1 on any `rc != 0` and accepted every exit 0.
- `tools/push-main.sh#write_prepared_merge`: a failed `run_minter` resets the merge and returns 1, and the attended landing holds the second call.
- `--prepare` takes the landing ticket on the remote first (`tools/push-main.sh#run_ticket_take`), since `.unattended.conf` reads `RUN_CLAIMS="on"`, so a scratch lander run needs a scratch remote. The slug grammar admits three letters or more, so `fx` is refused, exit 2, before any write.
- `tools/govkit/govkit.py#derive_regenerate_argvs`'s docstring names `selfcheck --fix` and `mint` as its readers.
- `tools/govkit/govkit.py#derive_home_ctx` reads `{kit}` as the entry's own home, where `target_context` can name another folder than the argv ran from.
- `tools/integrations/ci/ci_emit.py` ships and an adopter has no `mint`, so a case of `mint` there would red a bar that is not gov's. `tools/govkit/matrix.py` travels nowhere.
- `tools/run-gates/regen.py#build_items`: a `[[regenerate]]` row carrying no `stage` is not an item, and one carrying a `check` and no `stage` is refused.
- `.governance/deploy.toml` exists at gov's root and holds no `gate_runner` key, and `.github/workflows/` holds only `remote-ci.yml`, so `render` exits 3 there and the row's `must_not_exist` holds.

### Supersedes

- Unit 87 §5's risks line: it names `update`'s row, and `mint` joins it.
- `cmd_mint`'s docstring line "a regenerate exiting non-zero", which reads "a regenerate exit `outcome_accepted` refuses".

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1, S2
- `tools/govkit/selftest.py`: `#check_mint_outcomes`, the first arm of §7
- `tools/govkit/matrix.py`: the case of AC1, `#check_moved_kit`, on the clone of `#build_mint_clone`, with `MINT_CASES` and the door `--case`
- `tools/integrations/ci_import.py`: its scratch project calls its one remote by the constant `FX_HUB`, where two lines spelled the common name, the repair of a red DEPL-dShippedRelease-19 left in the check on remote literals

The emitter, `ci_emit.py`, is not changed.

### Alternatives rejected

- **A `render --no-table-ok` mode for the `[[regenerate]]` row.** Two exits for one state, and `update` already reads the row by its outcome block.

## 5. Production-readiness checklist

- security — N/A — no new write path, stored-content class, outbound call or automation surface.
- perf / scale — N/A — one probe per minted kit's regenerate argv.
- error / empty / loading states — a descriptor declaring no `[[outcome]]` keeps today's reading, since `outcome_accepted` refuses every non-zero exit with no block and accepts an exit 0 with none. An exit 0 whose own row asks for a result that is not there is refused.
- observability — S2's line prints on the stop, and on a refusal the `FAILED` line, with the line under it that names the entry whose rows accept no such exit.
- risks — an exit 0 that `mint` accepted before can now refuse a landing, where the kit's own row asks for a result its render did not leave. It is a loud exit 1 the lander already routes. No target context is built in `mint`, so no answer of gov's own file is a risk to it.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — N/A — no surface a reader of `help/` meets changes.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/matrix.py --case mint-moved-kit` edits a file under the kit in a scratch
  clone with no `[gate_runner.ci]` and runs `python tools/govkit/govkit.py mint --base <rev>`, it exits 0
  printing `ci-not-declared`, and the kit's version moved. The clone is `build_mint_clone`'s: it borrows its
  objects, carries this tree's uncommitted edits and leaves the build records out of its work tree.
  Red when: a declared stop reads as a failed regenerate.
- **AC2** — When the case stubs a regenerate argv to exit 1 on a kit with no matching row, `mint` exits 1
  printing `FAILED`.
  Red when: the route accepts a real failure.
- **AC3** — When `bash tools/push-main.sh --prepare --slug tMint` runs after that edit, committed on a run
  branch of a scratch clone whose `origin` is a bare scratch remote, it exits 0 and its branch holds the
  prepared merge.
  Red when: every gov landing that moves the kit is refused and reset.
  cost: a bare remote, a clone and a whole prepare, as the lander suite's mint arm takes.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `integrations adapters` · `integrations release` · `offer selftest` · `playbook render selftest` · `emitted ci self-test` · `run-gates adopter e2e`

New arm: tools/govkit/selftest.py · covers AC2 · `check_mint_outcomes`, a stub regenerate argv and a row a case, an exit 0 with no result among them, its failing case every exit accepted · none

New arm: tools/govkit/matrix.py · covers AC1 · `mint-moved-kit`, its failing case `rc != 0` restored · none

No arm covers AC3. A probe observed it once, `--prepare` in a scratch clone with a bare scratch remote, and the
unit's acceptance ledger holds the run. S22 of DEPL-dShippedRelease-144 gives it an arm beside arm 24 of the
lander's own suite, `tools/push-main.test.sh`.

## 8. Open questions

- **F1 — Where does the exit become acceptable?** Options: (a) `cmd_mint` routes through the rule `update`
  uses; (b) the row reads a mode exiting 0 on no table. (b) gives one state two exits and undoes unit 87's
  reserved code. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3, a third caller of one helper.
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 47 (HIGH, item H8) of the round-3 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 126, 127, 128, 138); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 140, 145, 144); the bullet to unit 144 carries the sentence this unit's own pass needs, because that batch builds last, and no other section moved.
- rev-4 · 2026-12-26 · §1, §2 S1, §4, §6 AC3, §10 · re-grounded on HEAD `04fefcde5c`: `mint`, `update` and the lander are cited by symbol, AC3's lander run names a slug the grammar admits and a bare scratch remote, because `--prepare` now takes a landing ticket there, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · §7 · the leg line gains playbook render selftest, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-10 · 2026-12-30 · §2 S1 and S2, §3's edges to units 126, 138, 140, 145 and 144, §4 Evidence and Files touched, §5's error, observability and risks lines, §6 AC1, §7's arms, §10 · the built unit's deviation records folded, each checked against the pass commit `2c6ebe6cf6`: 2026-12-30-build-DEPL-dShippedRelease-122-deviation-1254 (the exit is read in `derive_home_ctx` and no answer of a target is read), 2026-12-30-build-DEPL-dShippedRelease-122-deviation-1255 (the case lives in the deployer's matrix, on one clone builder), 2026-12-30-build-DEPL-dShippedRelease-122-deviation-1256 (no arm covers AC3, which a probe observed), 2026-12-30-build-DEPL-dShippedRelease-122-deviation-1257 (an exit 0 is judged too, and a refusal names the entry) and 2026-12-30-build-DEPL-dShippedRelease-122-deviation-1258 (the fixture of the imported CI jobs names its own remote, and the emitter is not changed); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-122-fold. No status and no criterion's label or number moved.

## 10. Reuse audit

The seam extended is `tools/govkit/govkit.py#classify_outcome` and `#outcome_accepted`, called as `#_cmd_update` calls them there.
The context is the landed `#derive_home_ctx` of the same file, which `#derive_regenerate_argvs` reads, and the case of AC1 extends `tools/govkit/matrix.py#main`.
The scout's record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names
`classify_outcome` as a seam, the one this unit calls, as the since-retired `reuse_lookup` probe did, and it holds at `04fefcde5c`. The recall probe surfaced unit 3 and
TOOL-dRedressedBar-9, whose helper this is, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "what reads a regenerate exit code" --terms "regenerate exit mint classify_outcome outcome_accepted run_minter lander cmd_mint declared stop update"`
