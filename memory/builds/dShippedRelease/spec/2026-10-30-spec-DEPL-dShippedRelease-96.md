# DEPL-dShippedRelease-96 — `derive_public_remote` strips the whole userinfo whenever the predicate says credential-bearing

**Status:** CLOSED · rev-3 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 20 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md) | research | DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-29-build-DEPL-dShippedRelease-96-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-96-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-96-deviation-1124.md](../build/2026-12-29-build-DEPL-dShippedRelease-96-deviation-1124.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-96-deviation-1125.md](../build/2026-12-29-build-DEPL-dShippedRelease-96-deviation-1125.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-96-deviation-1126.md](../build/2026-12-29-build-DEPL-dShippedRelease-96-deviation-1126.md) | deviation | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-96-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-96-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-96-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-96-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-96-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-96-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-96-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-96-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-100 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-93 DEPL-dShippedRelease-103 DEPL-dShippedRelease-92 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-90 DEPL-dShippedRelease-86 DEPL-dShippedRelease-91 DEPL-dShippedRelease-105 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-104 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-106 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 22 of `reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md`, HIGH, which shares item H7 with ids 33, 48 and 93
(DEPL-dShippedRelease-97, -98, -99). TOOL-dSafePassage-44 exempts an ssh scheme only when its userinfo
holds no `:`, so `ssh://u:p@h/r` stays credential-bearing. As the audit read them, unit 63 S1 stripped a
non-ssh scheme alone and its S2 removed the only other strip, so the predicate would answer true, nothing
would strip, and a token would ship in an adopter's committed `.governance/install.json`, against unit 25
S4's "no credential may survive it".

Units 25 and 63 closed that gap in their own passes: the predicate alone decides, on every scheme, and the
whole userinfo goes from the start of the value. What is left here is the cases: the ssh shapes that the one
table of addresses lacked.

## 2. Scope (IN)

- **S1** — The strip, which stands as it was. `derive_public_remote(root)` strips the whole userinfo whenever
  `test_credential_bearing("source_remote", url)` is true, on every scheme: the span
  `tools/govkit/upgrade_steps.py#REDACT_USERINFO_RE` matches at the value's start, so one userinfo goes,
  a raw `@` in its password with it. A second userinfo in the value that is a credential makes the whole
  value `null`, by unit 25 S4's re-read. A colon-free bare user on
  `SSH_BARE_USER_SCHEMES` reads false and stands, and an scp-shaped remote holds no `://` and stands.
  Unit 25 S4 landed the strip under the predicate and unit 63 S1 bound it to the start of the value, so this
  unit leaves the function unchanged and writes its cases alone: a second strip beside the first would break
  unit 63 S2. Observed by AC1, AC2, and the raw `@` by the arm of §7.
- **S2** — The shapes. The strip reads `SSH_BARE_USER_SCHEMES` through the predicate alone, so the
  function names no scheme. The shapes are rows of `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`, the one
  table, which `check_public_remote` there already reads: a scheme in capitals, a raw `@` in an ssh password,
  a password under `git+ssh`, and a bare user under `git+ssh`. Observed by AC1, AC2 and the arm of §7.

## 3. Non-goals (OUT)

- The read of a receipt that holds such a value: DEPL-dShippedRelease-97.
- A value that survives the strip: unit 25 S4's re-read already records it as `null`, and the words of the
  line it prints are DEPL-dShippedRelease-99's.
- Any new predicate: this unit calls TOOL-dSafePassage-38's.

### Edges

- **consumes-from** `DEPL-dShippedRelease-63` — S1's strip, which the predicate already decides on every scheme, so it holds no clause for this unit to supersede, and the table `PUBLIC_REMOTE_PLANTS`
- **consumes-from** `DEPL-dShippedRelease-25` — `derive_public_remote` with its strip, its re-read and its `null`, and S4's value
- **hands-off** `DEPL-dShippedRelease-98` — `derive_public_remote`, the strip that unit's table drives, and the ssh rows of `PUBLIC_REMOTE_PLANTS`
- **hands-off** `DEPL-dShippedRelease-99` — the strip's output, which the re-read that unit states already reads

## 4. Design

### Evidence

- `tools/govkit/upgrade_steps.py#test_credential_bearing`, landed: a match is exempt when its lowercased scheme is in `#SSH_BARE_USER_SCHEMES` there and its userinfo holds no `:`, so `ssh://u:p@h/r` reads credential-bearing.
- The tuple is `("ssh", "git+ssh", "ssh+git")`.
- Run over the shapes of §6 at `04fefcde5c`, the strip S1 states leaves no value the predicate calls credential-bearing.
- Unit 25 S4: "the whole userinfo goes with one … no credential may survive it".
- `tools/govkit/govkit.py#derive_public_remote` at the pass commit `82e97c4d7d`, which leaves that file as it was: it matches the span at the value's start, takes it out when the predicate says yes, with no test of the scheme, and asks the predicate again of the result, where yes records `null`.
- Every shape of §6 read as its criterion says before any edit of this unit, by the probe of 2026-12-29-build-DEPL-dShippedRelease-96-1-acceptance-ledger. The address grammar that lets `git+ssh` through is DEPL-dShippedRelease-97 S3's.

### Supersedes

- Nothing: unit 63 S1 holds no scheme clause, and says that the predicate alone decides, on every scheme.
- Unit 63 AC2 stands: `ssh://git@example.invalid/g` is a bare user the predicate exempts.

### Files touched (estimate)

- `tools/govkit/selftest.py`: S2, the rows of `PUBLIC_REMOTE_PLANTS`

## 5. Production-readiness checklist

- security — this is the write boundary of a value that ships into an adopter's tree, and the predicate is the one rule.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — the `null` and its line are unit 25 S4's, and `PUBLIC_REMOTE_PLANTS` holds the shapes that reach them.
- observability — a value recorded as `null` prints unit 25 S4's line, which names no value.
- risks — the unit's only change is rows of a test table; a wrong reading reds at its own row.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — it changes no product code, so no installed state moves.
- user docs — N/A — no surface a reader of `help/` meets changes.

## 6. Acceptance criteria

- **AC1** — When `python -c` calls `derive_public_remote` over a scratch repository whose `origin` is
  `ssh://u:tok@example.invalid/g`, and one whose `origin` is `SSH://tok:x@example.invalid/g`, neither value holds `tok`, and each keeps `example.invalid`.
  Red when: a password on an ssh URL ships in a committed receipt, as where the predicate exempts every ssh
  userinfo, or the value is `null` and the host is lost with it, as where the strip is scoped to non-ssh schemes.
- **AC2** — When it runs over `git+ssh://git@example.invalid/g`, the value comes back unchanged.
  Red when: a harmless ssh user is stripped.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · rows of the one table `PUBLIC_REMOTE_PLANTS`, which `check_public_remote` already reads: for AC1 a scheme in capitals, beside the ssh password row of DEPL-dShippedRelease-25 AC5, for S1 a raw `@` in an ssh password, for S2 a password under `git+ssh`, and for AC2 a bare user under `git+ssh`; the failing case of the password rows is the strip scoped to non-ssh schemes, which fails them on a `null` and ships no token, and a token ships, and fails them too, where the predicate exempts every ssh userinfo, or, in the raw `@` row, where the strip stops at the first `@` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 22 (HIGH, item H7) of the round-2 spec audit.
- rev-2 · 2026-12-26 · §2 S1, §4, §6 AC1, §10 · re-grounded on HEAD `04fefcde5c`: TOOL-dSafePassage-38 and -44 landed with the shapes this unit quotes, so they are cited as symbols, and S1 names the landed span anchored at the value's start, which leaves a second userinfo to DEPL-dShippedRelease-99, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-3 · 2026-12-29 · §1, §2 S1 and S2, §3 the surviving-value non-goal and Edges, §4 Evidence, Supersedes and Files touched, §5 error, observability, risks and migration, §6 AC1's red line, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `82e97c4d7d`: 2026-12-29-build-DEPL-dShippedRelease-96-deviation-1124 (units 25 and 63 had landed the strip on every scheme, so the function is unchanged and this unit writes its cases alone: §1, S1, Edges, Evidence, Files touched, §5, §10), 2026-12-29-build-DEPL-dShippedRelease-96-deviation-1125 (nothing is superseded, and a second userinfo that is a credential already reads `null`: S1, the non-goal, Edges, Supersedes, §5) and 2026-12-29-build-DEPL-dShippedRelease-96-deviation-1126 (the cases are rows of the one plant table, and their failing case loses the host: S2, Edges, Files touched, AC1's red line, §7, §10), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-96-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seam reused is TOOL-dSafePassage-38's `test_credential_bearing` with TOOL-dSafePassage-44's exemption, both landed in `tools/govkit/upgrade_steps.py`, called by `derive_public_remote` (unit 25 S4). The scout's
record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names that predicate as the likely reuse, and
at `04fefcde5c` no strip of userinfo had landed, so no existing seam fits for the strip at that base. DEPL-dShippedRelease-25's pass then
landed it inside `tools/govkit/govkit.py#derive_public_remote` and DEPL-dShippedRelease-63's bound its start, so this unit
adds none, and the seam it extends is that unit's table, `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`.
`tools/govkit/govkit.py#resolve_remote` is what unit 25 S4 reads. The recall probe surfaced
unit 63 and report item H7, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "what makes an ssh url with a password credential bearing" --terms "test_credential_bearing SSH_BARE_USER_SCHEMES userinfo ssh password source_remote receipt strip derive_public_remote"`
