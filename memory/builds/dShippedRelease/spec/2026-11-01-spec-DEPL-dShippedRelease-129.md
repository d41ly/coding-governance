# DEPL-dShippedRelease-129 — a planted `handover-epoch` reaches the chain read, so unit 123 S4's exit 1 is observed

**Status:** CLOSED · rev-4 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 14 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md) | research | DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-129-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-129-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-129-deviation-1025.md](../build/2026-12-28-build-DEPL-dShippedRelease-129-deviation-1025.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-129-deviation-1026.md](../build/2026-12-28-build-DEPL-dShippedRelease-129-deviation-1026.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-129-deviation-1027.md](../build/2026-12-28-build-DEPL-dShippedRelease-129-deviation-1027.md) | deviation | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-28-prompt-DEPL-dShippedRelease-129-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-129-3-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-3-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-129-4-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-4-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-129-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-129-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-129-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-130 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-134 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-131 DEPL-dShippedRelease-138 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 2 of `reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md`, HIGH, item H1. That round
found that every forged value unit 123 plants fails the first compare of its S5: AC2's `0` and `x`, and AC3's
earlier-landing epoch. So the failing case its §7 states, the read of the lease's history cut out, stayed
green, and a raw ref write of `handover-epoch` equal to `record-epoch` passed the term with leases live.
This unit plants the value only the lease's history can refuse, and the one only the epoch at its tip can.

## 2. Scope (IN)

- **S1** — The history plant. `--case engine-handover-no-release` writes `handover-epoch` equal to
  `record-epoch` by a raw ref write, with the lease still held at that epoch and no `released` record. Every
  compare of `tools/loop/deploy_items.py#check_handed_over` but the last passes, and the last, which asks
  `read_handover_epoch` for this landing's hand-over, refuses. The close exits 3 printing
  `forged · handover-epoch`. Observed by AC1.
- **S2** — The act alone. The same case runs `unattended.sh --lease released build <slug> <n>` directly: exit 1
  before the hand-over, and exit 0 at the same epoch after a real `run_unlease`. Observed by AC2.
- **S3** — The tip plant. The case writes one raw record atop the lease chain with an epoch below the field,
  after a real hand-over. The history still names this landing at the field's epoch, so only the compare of
  `read_lease_epoch`, the one ahead of the last, refuses. The close exits 3 printing
  `forged · handover-epoch`. For an epoch to stand below that hand-over, `check_late_beside` gives the spec
  run its lease at epoch 2, and the raw record says epoch 1. Observed by AC3.
- **S4** — The failing case. With the compare of the lease's history cut out of `check_handed_over` AC1 goes
  red, the staged break unit 123 §7 names, and with the compare of the lease's epoch cut out AC3 does.
  Observed by AC1, AC3.

## 3. Non-goals (OUT)

- The compares and the act: DEPL-dShippedRelease-123.
- A slug with no lease ref, and the `-` bound: review ids 7, 48 and 63, in the minors batch.
- A spec-token check that each §7 failing case reaches its cut code: the audit's left-shift item.

### Edges

- **consumes-from** `DEPL-dShippedRelease-123` — S4's act, which S2 here asks, and S5's three compares, which the plants of S1 and S3 reach
- **hands-off** `DEPL-dShippedRelease-144` — AC2's spawn, which the batch resolves (round-5 id 17)

## 4. Design

### Which plant reaches which compare

Unit 123 S5's compares run in this order in `check_handed_over`. Each row passes every compare above its own
and fails that one, and the plants of S1 and S3 fail no other.

| Compare | Reached by | Fails on |
|---|---|---|
| an integer at or above `record-epoch` | unit 123 AC2, AC3 | `0`, `x`, an earlier landing's epoch |
| `read_lease_epoch` at or above it | S3 | a tip below the field |
| `read_handover_epoch` names this landing at it | S1 | no hand-over in the lease's history |

### Where the case stands

- `CASE_NAMES` maps `engine-handover-no-release` to `engine-two-runs-late-close`, so the plants stand in the world of `check_late_beside` and no case joins the leg.
- Both plants are read by the `close` verb of `tools/loop/deploy_items.py` in the case's own process, the program the driver's `--deploy close` runs. The fixture asks an item the driver passes whole through the driver once in a case, and in this world unit 123 AC2's check does so over a forged field.
- The lease of the spec run starts one epoch on, so the epochs that the checks of units 95 and 123 name in this world each move up by one.

### Evidence

- Unit 123 §4 "The honest path": `run_unlease` releases at E, and writes E.
- Unit 123 S4 and S5: the term and the act `--lease released` share one reader of the lease's history, and the close never spawns the act, so a stub of the act moves neither plant.
- A first holder hands over at epoch 1. An epoch below that is no positive integer, which `read_lease_epoch` answers as a dead probe and never as `forged`, so S3's lease starts one epoch on.
- Unit 95 S2: `read_lease_epoch` reads the sixth field of `--lease status build <slug>`, the tip record's `epoch` (`tools/unattended/unattended.sh#print_lease_status`), so a raw record at the tip moves it.
- Unit 123 AC3's killed remote can answer `dead probe` from the lease read, ahead of S4, by unit 95 S3 (report id 2).

### Supersedes

- Unit 123 §7's New arm: its failing case stands, observed by AC1 here.

### Files touched (estimate)

- `tools/loop/deploy_fixture.py`: S1 to S4

## 5. Production-readiness checklist

- security — N/A — fixture code only.
- perf / scale — no case and no walk through the driver's `--deploy` joins the leg, by §4 "Where the case stands".
- error / empty / loading states — §4's table names the state each plant reaches.
- observability — each plant prints the term's line, which names the compare that refused it.
- risks — a raw record the lease verb would refuse could trip `read_claims` first; AC3 asserts the `forged` line, so that reds here.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — fixture code.
- user docs — N/A — no surface a reader of `help/` meets changes.

## 6. Acceptance criteria

- **AC1** — When `python deploy_fixture.py --case engine-handover-no-release` plants `handover-epoch` equal to
  `record-epoch` by a raw ref write with the lease held and no `released` record, the `close` verb of
  `deploy_items.py`, asked in the case's process, exits 3 printing `forged · handover-epoch`.
  Red when: the compare of the lease's history is cut out of `check_handed_over`, and a raw write passes the
  term with leases live.
- **AC2** — When the case runs `unattended.sh --lease released build <slug> <n>` before the hand-over it exits
  1, and after `run_unlease` at the same epoch it exits 0.
  Red when: the act answers by anything but the chain.
- **AC3** — When the same case writes a raw record below the field atop the chain after a real hand-over, the
  `close` verb of `deploy_items.py`, asked in the case's process, exits 3 printing `forged · handover-epoch`.
  Red when: the compare of the lease's epoch is cut out of `check_handed_over`, so a rewound tip passes.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 · `engine-handover-no-release`, its failing case the compare of the lease's history cut out of `check_handed_over`, which reds AC1, and the compare of the lease's epoch cut out, which reds AC3 · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 2 (HIGH, item H1) of the round-4 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 144); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §4, §10 · re-grounded on HEAD `04fefcde5c`: unit 95's `read_lease_epoch` now calls the landed `--lease status`, which prints the tip's epoch, so S3's raw record still moves it, and the retired reuse lookup gives way to the scout's record; no scope or criterion moved, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-28 · §1, §2 S1, S3 and S4, §3 Edges, §4 the compare table, Where the case stands and Evidence, §5, §6 AC1 and AC3, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `b43a535785`: 2026-12-28-build-DEPL-dShippedRelease-129-deviation-1025 (the close asks the lease's history and never the act, so the failing case cuts that compare, the last, and S3's plant meets the one ahead of it), 2026-12-28-build-DEPL-dShippedRelease-129-deviation-1026 (the spec run of that world holds its lease at epoch 2, so a record can stand below its hand-over) and 2026-12-28-build-DEPL-dShippedRelease-129-deviation-1027 (the case is another name of `engine-two-runs-late-close`, and both plants are read by the `close` verb of `deploy_items.py` in its process). No status, and no criterion's label or number, moved.

## 10. Reuse audit

The seam extended is `tools/loop/deploy_fixture.py#check_late_beside`, the world of
`engine-two-runs-late-close`, which unit 123's `engine-handover-forged` names too. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no plant of a chain,
and at `04fefcde5c` `deploy_fixture.py` does not stand in `tools/loop/`, so no existing seam fits outside
that fixture. The recall probe surfaced unit 123 and this round's report, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how do fixtures reach one compare of a chain" --terms "staged break plant compare chain handover-epoch released record lease fixture cut failing case"`
