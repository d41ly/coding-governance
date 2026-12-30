# DEPL-dShippedRelease-61 — gov's own harnesses declare `install.from`, so the default refuses no suite once a tag exists

**Status:** CLOSED · rev-5 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 19 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-61-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-61-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-61-deviation-1104.md](../build/2026-12-29-build-DEPL-dShippedRelease-61-deviation-1104.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-61-deviation-1105.md](../build/2026-12-29-build-DEPL-dShippedRelease-61-deviation-1105.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-61-deviation-1106.md](../build/2026-12-29-build-DEPL-dShippedRelease-61-deviation-1106.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-61-deviation-1107.md](../build/2026-12-29-build-DEPL-dShippedRelease-61-deviation-1107.md) | deviation | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-61-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-61-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-61-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-61-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-61-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-61-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-61-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-61-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-77 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 DEPL-dShippedRelease-78 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 6 of `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`, HIGH,
item H6. Unit 25 S3 reads `install.from` from the target, scratch targets hold no policy file, and
the default `release-tag` then refuses an `apply` from any untagged commit once one `gov/v*` tag
exists. Every landing's prepared merge is untagged and unit 3 cuts tags weekly, so from the first
cut the bar is red on every landing. The refusal stays for every target; the harnesses say what they
mean.

## 2. Scope (IN)

- **S1** — The override. `read_install_from(target)` in `tools/govkit/govkit.py`, which
  DEPL-dShippedRelease-25 S3 landed with its literal `read_policy_value("install.from", target, rev="HEAD")`
  and its rule for a target with no commit, is extended by the variable `GOVKIT_INSTALL_FROM`. Set to a
  value the row allows, the variable is the answer, and it prints
  `install.from — <value> by GOVKIT_INSTALL_FROM` on every read, so it is never silent. Set to any other
  value it is a refusal, exit 2, naming the variable, the value and the allowed ones, so a harness that
  misspells it is not told to edit its target. Unset or empty, the answer is unit 25's. No call moves:
  `derive_install_source` stays the one caller, and no target, mode or checkout is exempted by name.
  Observed by AC1, AC2; the refused value by S3's case, and the empty one by the arm of §7.
- **S2** — The harnesses. Each module that spawns the deployer's `apply` from a gov checkout assigns
  `GOVKIT_INSTALL_FROM=any-commit` for its own children: `tools/govkit/selftest.py`, in `main` beside
  `GOVKIT_NO_REMOTE_PROBE` and in `STEPS_ENV`, which is copied at import and so holds nothing `main` sets;
  `tools/govkit/matrix.py`, `tools/policy/check_policy.py`, and the four that landed since,
  `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`,
  `tools/govkit/fixtures/retired_edits.py` and `tools/govkit/fixtures/stale_edges.py`;
  `tools/govkit/docs_leg.py`, whose `--run` executes the `apply` two help pages show, the variable set in the
  environment `#run_page_commands` there builds; and `tools/run-gates/adopt-run-gates.test.sh`, whose
  whole-kit arm runs one; and each other
  harness the census of §4 prints at the pass, which is `tools/govkit/codex_targets.py`. A module that
  builds its child's environment from scratch, as `tools/govkit/upgrade_steps.py#build_fixture_env` does,
  or drops every `GOV` name from it, as `tools/govkit/codex_targets.py#run_fixture` does, passes the
  variable there. The disposition is named here because a future `apply` spawn reads the
  refusal, loud and by name. Observed by AC3.
- **S3** — The fixture. `--case tagged-clone` of `receipt_schema_5.py --fixture` tags a scratch
  clone behind its HEAD, unsets the variable, and reads the refusal; with the variable set the same
  `apply` exits 0, and with it set to a value the row does not allow it reads S1's refusal. Observed by
  AC1, AC2.

## 3. Non-goals (OUT)

- Where the refusal sits: DEPL-dShippedRelease-62.
- A planted `.governance/policy.toml` in every harness target: §8 F1.

### Edges

- **consumes-from** `DEPL-dShippedRelease-25` — S3's read of `install.from`, the `read_install_from` S1 extends, and the `--fixture` cases, without which there is no refusal to declare around
- **hands-off** `DEPL-dShippedRelease-62` — `read_install_from`, the read that unit's pre-write check calls
- **hands-off** `DEPL-dShippedRelease-102` — AC3's census and §4's regex, which that unit supersedes with a leg (review id 70)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 12, 34, 62, 101)
- **hands-off** `DEPL-dShippedRelease-119` — S2's harness rule, which the census enforces (round-3 id 5)
- **hands-off** `DEPL-dShippedRelease-121` — S1's override and S2's assignment (round-3 id 39)

## 4. Design

### Evidence

- `tools/govkit/selftest.py#run` spawns the real GOVKIT, and report id 6 counted 85 `run("apply"` or `gov("apply"` sites, PINNED at the audit; `tools/govkit/matrix.py#run` and `#run_in_gov` there and
  `tools/policy/check_policy.py#run_govkit` spawn it too. Other helpers of the suite spawn it from a copy of the process environment, so an assignment in `run` alone would leave them refused.
- Landed since: `tools/govkit/upgrade_steps.py#run_fixture_govkit`, the `run_govkit` of the two modules under `tools/govkit/fixtures/`, and the release-0 `apply` of `tools/govkit/upgrade_walk.py`, whose clone is made `--no-tags`, so its assignment is for the rule and not for a red.
- `help/tasks/change-a-gov-rule.md` and `help/tutorial/adopt-gov.md` each show `govkit.py" apply --target .` in a block that `docs_leg.py --run` runs in a scratch adopter, `GOV` this checkout, and `adopt-run-gates.test.sh` spawns `apply` through a path it resolves, `"$GK"`; the census below sees neither.
- `tools/policy/policy.py#read_policy_text` reads the policy file from a commit and never opens the working tree, so a planted file needs a commit in every scratch target.
- `GOVKIT_NO_REMOTE_PROBE` and `GOVKIT_RERENDER` are this module's existing environment seams (unit 16 S1, S4).
- The census: `git grep -lE '(govkit\.py|GOVKIT)[" ,]+(apply|adopt|install)\b' -- tools .githooks`, re-run at the pass. At `04fefcde5c` it prints `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/govkit/upgrade_walk.py` and `tools/policy/README.md`, so it misses seven of the nine harnesses S2 names from that base, PINNED there, and names two files that are none. At the pass commit `eebf8edfa3` it prints `tools/govkit/codex_targets.py` too, a fixture which DEPL-dShippedRelease-27 landed after that base and which spawns `apply` and `update`. DEPL-dShippedRelease-102 supersedes it with a leg; until then S2's names are the list, and AC3 reads them.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `GOVKIT_INSTALL_FROM` | environment variable | none |

`read_install_from` is not minted here: DEPL-dShippedRelease-25 built it, and S1 extends it.

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1
- `tools/govkit/selftest.py`, `tools/govkit/matrix.py`, `tools/policy/check_policy.py`,
  `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`,
  `tools/govkit/fixtures/retired_edits.py`, `tools/govkit/fixtures/stale_edges.py`,
  `tools/govkit/docs_leg.py`, `tools/run-gates/adopt-run-gates.test.sh`,
  `tools/govkit/codex_targets.py`: S2
- `tools/govkit/steps/receipt_schema_5.py`: S3
- `help/upgrade-steps.md`: the variable
- `tools/policy/README.md`: what the reader-coverage arm reads, which the ask DEPL-dShippedRelease-170 changed
- `memory/map/generated/symbols.json`: the symbol map, regenerated

## 5. Production-readiness checklist

- security — the variable selects a value the row already allows; an operator able to set it can
  already commit the same value, and every use prints.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — AC1 names the refusal of an untagged commit; a value the row does not
  allow is refused and an empty one reads as unset, by S1.
- observability — each state prints the line §2 names, on green and red.
- risks — a suite the census misses reds with the refusal's own line after the first tag, which is
  loud and names the variable.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — `help/upgrade-steps.md` names the variable and says it is for harnesses.

## 6. Acceptance criteria

- **AC1** — When `python receipt_schema_5.py --fixture --case tagged-clone` runs with
  `GOVKIT_INSTALL_FROM` unset, `apply` at the untagged HEAD exits 2 naming the tag.
  Red when: the override hides the refusal when no one set it.
- **AC2** — When the same case runs with `GOVKIT_INSTALL_FROM=any-commit`, `apply` exits 0, prints
  `by GOVKIT_INSTALL_FROM`, and the receipt holds `install_from` `any-commit`.
  Red when: a harness cannot install from a prepared merge once a tag exists.
- **AC3** — When `git grep -c GOVKIT_INSTALL_FROM` runs over the harnesses S2 names and each other
  harness the census of §4 prints at the pass, each file prints at least 1.
  Red when: a harness that spawns `apply` carries no declaration, so it reds on the first tag.

## 7. Gates

`recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · S3's case, one annotated `gov/v*` tag behind HEAD in a scratch clone, run by `check_receipt_source`, and `check_install_override`, which asks `read_install_from` under each environment the suite spawns with; its failing case either assignment of S2 cut, the one in `main` or the one in `STEPS_ENV` · none

## 8. Open questions

- **F1 — How does a harness say `any-commit`?** Options: (a) one environment variable read at one
  site; (b) a committed `.governance/policy.toml` planted in each target. (b) needs a commit in
  every scratch target, and arms that read the target's tree or its log would each move. (a) is a
  seam of the same kind as `GOVKIT_NO_REMOTE_PROBE`, and it prints on every use. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review id 6 (HIGH, item H6) of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 102, 106); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 119, 121); no scope, design or criterion moved.
- rev-4 · 2026-12-26 · §2 S1 and S2, §4, §6 AC3, §10 · re-grounded on HEAD `04fefcde5c`: four more modules spawn the deployer's `apply`, so S2 and Files touched name them, the census is re-run and shown to miss harnesses, so AC3 reads S2's names beside it, S1 reads the key at the target's HEAD as DEPL-dShippedRelease-25 S3 now does, and line citations and the retired reuse lookup give way to names and the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S2, §4: two more harnesses run the deployer's `apply`, the docs leg's page run and the run-gates adopter suite.
- rev-5 · 2026-12-29 · §2 S1, S2 and S3, §3 Edges, §4 Evidence, Inventory and Files touched, §5 error states, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `eebf8edfa3`: 2026-12-29-build-DEPL-dShippedRelease-61-deviation-1104 (unit 25 had landed `read_install_from`, so S1 extends it: S1, Edges, Inventory, §10), 2026-12-29-build-DEPL-dShippedRelease-61-deviation-1105 (the deployer suite assigns in `main` and in `STEPS_ENV`: S2, Evidence, §7), 2026-12-29-build-DEPL-dShippedRelease-61-deviation-1106 (the harness the census adds, the policy README and the symbol map, whose guard adds the leg `recall floor`: S2, Evidence, Files touched, §7) and 2026-12-29-build-DEPL-dShippedRelease-61-deviation-1107 (a value the row does not allow is refused, an empty one reads as unset: S1, S3, §5), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-61-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seam extended is DEPL-dShippedRelease-25's S3 read, which that unit's pass landed as
`tools/govkit/govkit.py#read_install_from`, at the pass `_cmd_apply` already hoists
refusals to (`tools/govkit/govkit.py#_cmd_apply`, where it calls `validate_gate_runner`). The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, and a read of `tools/govkit/govkit.py` found no
other pre-write refusal seam, and the comment below that call names the rule. For the override itself
no existing seam fits; `GOVKIT_NO_REMOTE_PROBE` is the pattern. The recall probe surfaced report items H6
and H7, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "where does an install refusal sit so that no file is written first" --terms "install.from release-tag refusal pre-write containment apply update receipt tag untagged harness"`
