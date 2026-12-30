# DEPL-dShippedRelease-119 — the census states its predicate for a list argv, so a subprocess spawn is read and a non-spawn is not

**Status:** CLOSED · rev-5 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 21 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md) | research | DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-119-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-119-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-119-deviation-1156.md](../build/2026-12-29-build-DEPL-dShippedRelease-119-deviation-1156.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-119-deviation-1157.md](../build/2026-12-29-build-DEPL-dShippedRelease-119-deviation-1157.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-119-deviation-1158.md](../build/2026-12-29-build-DEPL-dShippedRelease-119-deviation-1158.md) | deviation | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-3-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-3-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-4-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-4-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-fold.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief.md) | journal | — |
| [2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-123 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-124 DEPL-dShippedRelease-121 DEPL-dShippedRelease-120 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 5 of `reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md`, HIGH, item H5. Unit 102 S1's
"a call whose string arguments include the literal" does not cover a list argv. Direct arguments alone
reproduce the pinned files and miss `subprocess.run([sys.executable, gov, 'update', ...])`, the natural
spelling of unit 16's offer spawn, so that harness lands undeclared and reds on the first tag. A nested
reading adds calls that are no spawn, and unit 106 AC4 cannot pass. This unit states the predicate
exactly, as DEPL-dShippedRelease-102 landed it, and adds the plants that grade it and the pin that holds its output.

## 2. Scope (IN)

- **S1** — The direct arm, landed by DEPL-dShippedRelease-102 with the constants, and stated here. A `.py`
  call counts when a positional argument is a string literal in `CENSUS_VERBS` and the callee's last name
  is not in `CENSUS_NOT_A_SPAWN`, so a helper such as `run_in_gov` is read. Observed by AC1, AC2.
- **S2** — The argv arm, landed by the same unit. A `.py` call counts when the callee's last name is in
  `CENSUS_SPAWN_CALLS` (`run`, `Popen`, `check_output`, `check_call` and `call`), its first positional
  argument is a list literal, a tuple literal or a sum of them holding a string literal in `CENSUS_VERBS`,
  and the first element is not `git`.
  Observed by AC1, AC3.
- **S3** — The non-spawns. `append`, `write_fixture` and a `frozenset` constant fall outside S2 by its
  callee test, so `CENSUS_NOT_A_SPAWN` needs no row for them. It keeps the names unit 102 landed, `get`,
  `run_git` and `run_fixture_git`, the last because `tools/improve/selftest.py` runs git's own `apply`
  through it, and a plant of S4 holds each. Observed by AC1.
- **S4** — The plants. `CENSUS_PLANTS` holds one planted file per spelling: a helper string, a
  `subprocess.run` list, a `Popen` tuple, a `git` argv, an `append`, a `write_fixture`, and a call of each
  name `CENSUS_NOT_A_SPAWN` excuses. Each reads as §4's table says. A run with no argument, which is the
  leg `install-from census`, grades them ahead of the census, and `--selftest` grades them alone.
  Observed by AC1.
- **S5** — The pin. §4 re-pins the file list from this predicate, the list unit 106 §4 "The census at
  base" compares. `CENSUS_PINNED` holds those files in the module, and a run with no argument fails where
  the census does not list one of them. A harness that joins later needs no row there. Observed by AC2.

## 3. Non-goals (OUT)

- `*.sh`: review id 63, in the minors batch, states the shell half; at `04fefcde5c` one shell file spawns the deployer, `tools/run-gates/adopt-run-gates.test.sh`, through its variable `GK`. Unit 102 reads the shell files for `apply`, and no plant here covers that reading.
- A list built in a variable and passed by name: unit 102 §5 prices it, and it reds the refusal's own line after the first tag.
- The verbs `adopt` and `update`: unit 106 S8 widens `CENSUS_VERBS`, which unit 102 landed as `apply` alone and this unit leaves so.

### Edges

- **consumes-from** `DEPL-dShippedRelease-102` — S1, whose predicate, both arms and constants landed there and are restated here, and §4's evidence
- **consumes-from** `DEPL-dShippedRelease-61` — S2's harness rule, which the census enforces
- **hands-off** `DEPL-dShippedRelease-106` — `CENSUS_VERBS`, which S8 widens, and the predicate AC4 reads
- **hands-off** `DEPL-dShippedRelease-125` — the predicate, whose shell half and leg that unit states (round-3 ids 37, 62, 63)
- **hands-off** `DEPL-dShippedRelease-138` — the text and code the batch repairs (round-4 ids 19, 38, 67, 68)

## 4. Design

### Evidence

Measured by an `ast` walk over the 339 tracked `.py` files under `tools/` but `tools/govkit/govkit.py`, PINNED at `04fefcde5c`:

- Direct string arguments of `apply`, by file and callee: `tools/govkit/matrix.py` (`run`, `run_in_gov`), `tools/govkit/selftest.py` (`run`, `run_in_gov`, `run_gk`, `run_gov`, `run_gov13`, `run_gov17`, `run_govkit`, `run_pv_govkit`, `gov_run`, `fork_gov`), `tools/policy/check_policy.py`, `tools/govkit/fixtures/retired_edits.py` and `tools/govkit/fixtures/stale_edges.py` (`run_govkit`), and `tools/govkit/upgrade_steps.py` (`run_fixture_govkit`).
- A list or tuple first argument holding it: `tools/govkit/selftest.py` and `tools/govkit/upgrade_walk.py` (`run`), `tools/policy/check_policy.py` (`append`), and `tools/memory-tree/gotchas.py` (`run`, a `git` argv). So `upgrade_walk.py` is read by S2 alone.
- With `adopt` and `update` beside it, DEPL-dShippedRelease-106 S8's set, the direct arm also reads three callees that spawn no deployer, `check_case` and `write_disposition` in `tools/loop/placement.py` and `run_tool` in `tools/memory-tree/adopt_program.py` and `tools/playbook/adopt_instructions.py`, beside the names `CENSUS_NOT_A_SPAWN` excuses already, so that unit's set owes them to `CENSUS_NOT_A_SPAWN`.
- Report id 5 also read `write_fixture` in `tools/run-gates/check-receipt.py` and a `frozenset` in `tools/codebase-map/map_extractors.py`; id 63 did not reproduce the second, and neither is a first-argument list in a call S2 names.

### The planted spellings

| Plant | Arm | Listed |
|---|---|---|
| `run_in_gov("apply", ...)` | S1 | yes |
| `subprocess.run([py, gov, "apply"])` | S2 | yes |
| `Popen((py, gov, "apply"))` | S2 | yes |
| `subprocess.run(["git", "apply", p])` | S2, its `git` test | no |
| `rows.append(["apply", 1])` | S2, its callee test | no |
| `write_fixture(["apply"])` | S2, its callee test | no |
| `conf.get("apply")` | S1, `CENSUS_NOT_A_SPAWN` | no |
| `run_git(repo, "apply", patch)` | S1, `CENSUS_NOT_A_SPAWN` | no |
| `run_fixture_git(repo, "apply", patch)` | S1, `CENSUS_NOT_A_SPAWN` | no |

### The census at base, from this predicate

`tools/govkit/matrix.py`, `tools/govkit/selftest.py`, `tools/govkit/upgrade_steps.py`,
`tools/govkit/upgrade_walk.py`, `tools/govkit/fixtures/retired_edits.py`, `tools/govkit/fixtures/stale_edges.py` and
`tools/policy/check_policy.py`, PINNED at `04fefcde5c`, beside the page runner DEPL-dShippedRelease-102 F2 lists by
name. `CENSUS_PINNED` holds this list. It holds neither that page runner, `tools/govkit/docs_leg.py`, nor the shell suite
`tools/run-gates/adopt-run-gates.test.sh`, which unit 102's shell reading finds: both stand outside this predicate.

### Supersedes

- Unit 102 S1's "a call whose string arguments include the literal `apply`".
- Unit 102 §4's second Evidence bullet: the pin above stands in its place.
- Unit 106 S10's list of helpers reads as this predicate's output, and §4 "The census at base" compares this pin.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `CENSUS_PLANTS`, `CENSUS_PINNED` | module constants, `tools/govkit/harness_census.py` | none |
| `check_census_plants` | function, `tools/govkit/harness_census.py` | `py.function` |

### Files touched (estimate)

- `tools/govkit/harness_census.py`: S4 and S5, since DEPL-dShippedRelease-102 landed S1 to S3

### Alternatives rejected

- **Every nested string in a call.** It reads a list passed to `append` and to `write_fixture`, so unit 106 AC4's file list cannot be stated, as report id 63 measured.

## 5. Production-readiness checklist

- security — N/A — no new write path, stored-content class, outbound call or automation surface.
- perf / scale — N/A — the plants are read in memory, ahead of a walk over tracked files that unit 102 landed.
- error / empty / loading states — unit 102 §5 stands for an unparseable file and an empty census. A plant that does not read as its row says is a finding, and so is a pinned file the census does not list.
- observability — a count of the plants, then one line per listed file, as unit 102 §5 states; `--selftest` prints one line per plant.
- risks — a spawn helper outside `CENSUS_SPAWN_CALLS` taking a list reads only by the direct arm, and reds the refusal's own line after the first tag; S4's plants name what is read.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — N/A — no surface a reader of `help/` meets changes.

## 6. Acceptance criteria

- **AC1** — When `python harness_census.py --selftest` runs, each row of §4's table reads as listed, and a
  plant cut from the arm reds naming it.
  Red when: a subprocess spawn lands undeclared, or a non-spawn is demanded a declaration.
- **AC2** — When `python harness_census.py` runs at the pass, its file lines hold each file §4 "The census at base" lists, and every
  other line names a harness a unit of this build added, or an older file outside the pin that reads `declared`: the page
  runner `tools/govkit/docs_leg.py`, listed by name, and the shell suite `tools/run-gates/adopt-run-gates.test.sh`, found
  by unit 102's shell reading.
  Red when: the stated predicate and the pinned list disagree, as they did at unit 102.
  fixture: `offer.py` lands at order 20, so the pass reads it too.
- **AC3** — When a scratch copy gains a file spawning `subprocess.run([sys.executable, gov, "apply"])`
  with no assignment, the module exits 1 naming that file.
  Red when: the natural spelling of unit 16's spawn passes the census.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `offer selftest`

New arm: tools/govkit/harness_census.py · covers AC1 AC3 · one planted file per spelling and per excused name, graded by the leg `install-from census` ahead of the census, its failing case the argv arm cut out · none

## 8. Open questions

- **F1 — Which calls read a list?** Options: (a) spawn names only; (b) a first-argument list in any call,
  with non-spawns listed in `CENSUS_NOT_A_SPAWN`; (c) every nested string. (c) cannot state unit 106 AC4's
  list, and (b) grows an exemption per non-spawn. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3,
  the report's stated predicate. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 5 (HIGH, item H5) of the round-3 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 138); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §3, §4, §6 AC2, §10 · re-grounded on HEAD `04fefcde5c`: the predicate re-run at HEAD prints four more harnesses, landed since, one of them by the argv arm alone, and one shell suite, so the evidence, the pin and AC2's count of files are re-derived, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-5 · 2026-12-29 · §1, §2 S1 to S5, §3 first and third bullets and first edge, §4 Evidence, The planted spellings, The census at base, Inventory and Files touched, §5 perf, error states and observability, §6 AC2, §7 · the built unit's deviation records folded, each checked against the pass commit `9f17beb920`: 2026-12-29-build-DEPL-dShippedRelease-119-deviation-1156 (unit 102 landed both arms and the constants, and `run_fixture_git` stays excused, with a plant for each excused name), 2026-12-29-build-DEPL-dShippedRelease-119-deviation-1157 (`CENSUS_PINNED` holds the pin, and the leg grades the plants ahead of the census) and 2026-12-29-build-DEPL-dShippedRelease-119-deviation-1158 (the page runner and the shell suite are listed outside the pin), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seam extended is `derive_deployer_spawns` (unit 102 S1). The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names the selftest's spawn census, which reads which
function spawns and never which verb, and `tools/govkit/upgrade_steps.py#read_step_spawn_sites`, landed since, reads
a step row's phase, so no existing seam fits outside the parent's own module. The recall
probe surfaced unit 102 and TOOL-dPolishedVitrine-7, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does the install-from census find a harness" --terms "census GOVKIT_INSTALL_FROM spawn subprocess Popen argv harness declaration apply adopt update"`
