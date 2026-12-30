# DEPL-dShippedRelease-126 — `mint` classifies a regenerate exit in the context that resolved its argv

**Status:** CLOSED · rev-9 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 31 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md) | research | DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 |
| [2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md) | research | DEPL-dShippedRelease-133 DEPL-dShippedRelease-128 DEPL-dShippedRelease-127 DEPL-dShippedRelease-138 DEPL-dShippedRelease-106 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-126-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-126-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-126-deviation-1267.md](../build/2026-12-30-build-DEPL-dShippedRelease-126-deviation-1267.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-126-deviation-1268.md](../build/2026-12-30-build-DEPL-dShippedRelease-126-deviation-1268.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-126-deviation-1269.md](../build/2026-12-30-build-DEPL-dShippedRelease-126-deviation-1269.md) | deviation | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-3-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-4-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-fold.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-126-spec-legs-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-126-spec-legs-brief.md) | journal | — |
| [2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-134 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-131 DEPL-dShippedRelease-138 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 1 of `reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md`, BLOCKER, which shares item B1 with
ids 21 and 54 (DEPL-dShippedRelease-127, -128). Unit 122 S2, as that audit read it, built `ctx` with `target_context` over gov's
own `.governance/deploy.toml`. That function's `[answers]` loop refused the em dash of that file's
`stream_ownership`, so at the audit every kit in gov's root raised, and the route that exists to accept the integrations kit's exit 3
ends in the reset it was written to prevent. TOOL-dSafePassage-8 S3 has since narrowed that loop to an answer
the entry's own descriptor names, so at `04fefcde5c` no kit raises there and the outage is latent: over that context a
descriptor naming one of those answers brings it back, and `target_context` still reads another `{kit}` than
the argv it classifies. `ctx` comes from the one resolution `mint` already runs its argvs by. DEPL-dShippedRelease-122
built it so in its own pass, and this unit adds the case that holds it.

## 2. Scope (IN)

- **S1** — The one context, landed. `tools/govkit/govkit.py#derive_home_ctx`, `(root, eid, desc)`, returns
  `{**canonical_ctx(eid), "kit": (desc.get("home") or "").rstrip("/") or derive_tool_root(root)}`, and
  `#derive_regenerate_argvs` calls it, so this item writes nothing and mints no second name. Observed by AC1.
- **S2** — `mint` reads it. DEPL-dShippedRelease-122 built this item in its own pass, so this unit leaves
  `tools/govkit/govkit.py` as it was: `ctx` is S1's return, and `cmd_mint` calls neither `load_deploy` nor
  `target_context`. What this unit writes is the case that holds it. Observed by AC2, AC3.
- **S3** — What `{kit}` reads. In `mint`, the integrations row's `{kit}/ci/ci_emit.py` resolves to
  `tools/integrations/ci/ci_emit.py` through the descriptor's `home`, which
  `tools/govkit/govkit.py#resolve_descriptor_paths` joined to the tool root at load. Observed by AC1.

## 3. Non-goals (OUT)

- The proof on a clone of gov's own root: DEPL-dShippedRelease-127.
- The regenerate population and its token set: DEPL-dShippedRelease-128.
- Respelling gov's answer or widening `ANSWER_VALUE_RE`: §8 F1.
- A checklist item that a spec reusing a function on a new root cites a run of it there: the audit's
  left-shift item, a gate of its own.

### Edges

- **consumes-from** `DEPL-dShippedRelease-122` — S1's route and S2's `ctx`, which this unit finds built by `derive_home_ctx` and holds by a case
- **hands-off** `DEPL-dShippedRelease-127` — `derive_home_ctx` in `cmd_mint`, which that unit's proof runs, and §8 F2's plant
- **hands-off** `DEPL-dShippedRelease-128` — `derive_home_ctx`, whose tokens that unit grades
- **hands-off** `DEPL-dShippedRelease-138` — S2's dropped `deploy` read, on which ids 45 and 46 rest
- **hands-off** `DEPL-dShippedRelease-140` — AC3's `mint-answer-dash` and §7's arm, which that unit finds built in `MINT_CASES` of `tools/govkit/matrix.py`, so this unit leaves it no case to move out of the emitter (round-5 id 23)
- **hands-off** `DEPL-dShippedRelease-145` — `derive_home_ctx`, which that unit places ahead of the loop, and §8 F2's plant (round-5 id 3)
- **hands-off** `DEPL-dShippedRelease-144` — the fixture and §1, which the batch reads (round-5 ids 15, 24, 32)

## 4. Design

### Evidence

- `tools/govkit/upgrade_steps.py#target_context` holds the `[answers]` loop, calling `demand_safe_token(..., prose=True)` for each answer some string of the entry's descriptor names as `{<key>}`, and no other.
- The `stream_ownership` answer of `.governance/deploy.toml` holds an em dash, and that file is tracked.
- A read-only probe called `target_context` for each entry with a `[[regenerate]]` row: 0 ok, 11 refused, PINNED at `e8ced8ac`; 12 ok, 0 refused, PINNED at `04fefcde5c`.
- At that commit `target_context` reads `{kit}` as `tools/playbook-render` and `tools/review-harness`, two paths the tree lacks, where `derive_home_ctx` reads `tools/playbook` and `tools/workflows`.
- `tools/govkit/govkit.py#main` turns a `Refusal` into exit 2, `tools/push-main.sh#run_minter` turns any non-zero into a refused minter, and `#write_prepared_merge` there resets the merge.
- `derive_regenerate_argvs`' docstring promises one resolution, so a probe and the argv it classifies read one `{kit}`.
- `tools/integrations/ci/ci_emit.py` ships and an adopter has no `mint`, so the case lives in `tools/govkit/matrix.py`, which travels nowhere.

### Supersedes

- Nothing that stands: unit 122 S2 states the `ctx` it built, with no `deploy` read.
- Unit 122 §4's Evidence stands. `.governance/deploy.toml` still decides that `render` exits 3 there.

### Inventory

`check_answer_dash`, a function of `tools/govkit/matrix.py`, and `mint-answer-dash`, its key in `MINT_CASES` there.
`derive_home_ctx` is landed, and so is the plant of §8 F2, `MINT_PLANT` of that file, a fixture's own table.

### Files touched (estimate)

- `tools/govkit/matrix.py`: the case of AC3, `#check_answer_dash`, in `MINT_CASES`
- `tools/loop/loop.toml`, `tools/loop/guard.py`, `tools/loop/README.md`: the repair of a red DEPL-dShippedRelease-22 left, a shipped `[[selects]]` row that spelled a kit folder and now holds `kit` and `anchor`, as an adapter row does
- `tools/integrations/README.md`: its line on that row follows, and no open unit holds the file
- `tools/run-gates/selftest-budgets.txt`: the repair of a second red of that unit, the row `loop guard fixtures`, whose count of plants was behind

Neither the engine, `govkit.py`, nor the emitter, `ci_emit.py`, is changed.

### Alternatives rejected

- **`target_context` with `answers` dropped.** It still reads a `.governance/deploy.toml` the `check_mint_verb` fixture does not hold, and reads `{kit}` as `<prefix>/<entry id>`, which is `tools/playbook-render` for a kit homed at `tools/playbook`.
- **A seeded-tokens split of `target_context`.** The same `{kit}`, in a second function, for one caller.

## 5. Production-readiness checklist

- security — N/A — the context carries gov's own derived tokens, and no target's answer reaches `mint`.
- perf / scale — N/A — no engine line changes, and the case builds one small scratch repository and calls `mint` in its own process.
- error / empty / loading states — a probe token this context cannot resolve fails its term, so the block does not match, and DEPL-dShippedRelease-128 grades that population.
- observability — unit 122 S2's line prints on an accepted stop, and the `FAILED` line on a refusal.
- risks — `canonical_ctx` carries `opt_in_all`, which no probe string reads, and `skill_home`, read under the default `runtime.harnesses`, where gov's own tree sits; DEPL-dShippedRelease-128's token walk shows both.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — the row field the first repair replaces landed in this same build, so no installed state moves.
- user docs — N/A — `help/tracker-mirror.md` quotes no line of the refusal the first repair rewords, so no word of it changes.

## 6. Acceptance criteria

- **AC1** — When `python -c` imports `tools/govkit/govkit.py` and calls `derive_home_ctx` for
  `integrations` and for `playbook-render`, `kit` reads `tools/integrations` and `tools/playbook`, and
  `derive_regenerate_argvs` resolves its argvs from that value.
  Red when: a probe and the argv it classifies resolve `{kit}` from two contexts.
- **AC2** — When `python -c` walks `cmd_mint` by `ast`, it finds no call of `load_deploy` or `target_context`.
  Red when: a target's answers reach the lander again.
- **AC3** — When `python tools/govkit/matrix.py --case mint-answer-dash` calls `cmd_mint` in its own process over
  a scratch gov whose `.governance/deploy.toml` holds `stream_ownership = "a — b"`, whose moved kit's descriptor
  names `{stream_ownership}` by §8 F2's table, whose moved kit has a home that is not its id, and whose regenerate
  stub exits 3 on a satisfied `ok = true` row, `mint` returns 0 printing `regenerate stopped`, and the case exits 0.
  Its first row asserts that a target's context refuses the planted answer for this kit at all.
  Red when: `target_context` restored, `mint` ends on a Refusal, which the case reads as the exit 2 `main` gives it,
  and the case exits 1 quoting `answers.stream_ownership`. A context with the answers left out misses too, since it
  reads `{kit}` by the kit's id.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `integrations adapters` · `integrations release` · `offer selftest` · `playbook render selftest` · `emitted ci self-test` · `run-gates adopter e2e`

New arm: tools/govkit/matrix.py · covers AC3 · `mint-answer-dash`, its failing case `target_context` restored in `cmd_mint` · none

## 8. Open questions

- **F1 — Which context closes the refusal?** Options: (a) the regenerate context, `{**canonical_ctx(eid), "kit": home}`;
  (b) `target_context` with `answers` dropped; (c) a seeded-tokens split of `target_context`; (d) widening
  `ANSWER_VALUE_RE`. (d) widens a guard on values interpolated into argv, veto 3. (b) and (c) read `{kit}` by
  entry id, and (b) reads a file the mint fixture lacks. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3,
  reuse of a seam, the report's first fix. widens: none · relaxes: none
- **F2 — What reds a restored `target_context`, now that it grades an answer only where the entry's descriptor
  names it?** At `04fefcde5c` no shipped descriptor names one that refuses, so on gov's own files the restored
  call passes and every arm staged on it is green over its own break. Options: (a) the fixture or the clone
  gives the kit's descriptor one more table, `[mint-plant]` with `answer = "{stream_ownership}"`, which `mint`
  resolves nowhere and `target_context` reads; (b) the arms compare `{kit}` for the two kits whose home is not
  their id; (c) the arms go. (c) drops a criterion, veto 1, and (b) never enters `mint`, since both kits
  declare no `[[outcome]]` row to misread. Observed on a scratch clone with that table on all 12 entries: `mint`
  exits 0, and with the call restored it exits 2 naming `answers.stream_ownership`. RESOLVED (agent,
  2026-12-26, delegated): (a), rung 3. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 1 (BLOCKER, item B1) of the round-4 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 140, 145, 144); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §1, §2 S1 and S3, §3, §4, §5, §6 AC1 and AC3, §8 F2, §10 · re-grounded on HEAD `04fefcde5c`: `derive_home_ctx` has landed, so S1 is served and no second name is minted, `target_context` grades an answer only where the entry's descriptor names it, so the refusal is latent and AC3's fixture names one (F2), and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-5 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §7 · the leg line gains playbook render selftest, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-30 · §1, §2 S2, §3's edges to units 122 and 140, §4 Evidence, Supersedes, Inventory and Files touched, §5's perf, migration and user docs lines, §6 AC3, §7's arm, §10 · the built unit's deviation records folded, each checked against the pass commit `0547343294`: 2026-12-30-build-DEPL-dShippedRelease-126-deviation-1267 (the case lives in the deployer's matrix and calls the mint in its own process) and 2026-12-30-build-DEPL-dShippedRelease-126-deviation-1268 (DEPL-dShippedRelease-122 built S2, so the engine and the emitter are not changed, and the files are those of the case and of two repairs); 2026-12-30-build-DEPL-dShippedRelease-126-deviation-1269 departs from S9 of DEPL-dShippedRelease-22 and is left to that spec; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-126-fold. No status and no criterion's label or number moved.

## 10. Reuse audit

The seam extended is `tools/govkit/govkit.py#derive_home_ctx`, the context `#derive_regenerate_argvs` there already reads, landed since this spec was written.
The case of AC3 extends `MINT_CASES` of `tools/govkit/matrix.py`, on `tools/govkit/fixture_target.py#build_target`.
The scout's record, `2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md`, names
`cmd_mint` as a seam and not that function, which source shows, as the since-retired `reuse_lookup` probe missed it. The recall probe surfaced
this round's report and unit 122, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "which context resolves a regenerate argv at gov's own root" --terms "regenerate canonical_ctx target_context derive_regenerate_argvs home kit token mint answers demand_safe_token"`
