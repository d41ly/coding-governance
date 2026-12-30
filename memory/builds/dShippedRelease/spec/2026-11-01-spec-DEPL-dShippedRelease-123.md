# DEPL-dShippedRelease-123 — `handover-epoch` is no settable field, and the term asks the lease chain for it

**Status:** CLOSED · rev-6 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 13 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-108-round3-disposal-return.md) | research | DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-123-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-123-deviation-956.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-deviation-956.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-123-deviation-957.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-deviation-957.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-123-deviation-958.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-deviation-958.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-123-widen-37.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-widen-37.md) | widen | — |
| [2026-12-28-build-DEPL-dShippedRelease-123-widen-38.md](../build/2026-12-28-build-DEPL-dShippedRelease-123-widen-38.md) | widen | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-28-prompt-DEPL-dShippedRelease-123-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-123-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-123-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-123-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-123-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-123-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-123-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-123-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-124 DEPL-dShippedRelease-119 DEPL-dShippedRelease-121 DEPL-dShippedRelease-120 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 59 of `reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md`, HIGH, item H9. Unit 95 makes
`handover-epoch` settable, and its S3 passes any non-`-` value at or below the lease's epoch, reading no
unit lease or mail ref. `unattended.sh --deploy field <sha> handover-epoch 0` on a carry-forward landing
makes `check_unleased` pass with leases live, the hole units 73 and 83 to 90 exist to close. This unit
refuses the field at the door and has the term read the chain.

## 2. Scope (IN)

- **S1** — The door. `--deploy field` refuses `handover-epoch` and `record-epoch`, exit 2, naming the key as
  not settable, so unit 1 S6's list stays at five. `run_unlease` and `--deploy record` write through
  `set_landing_field` directly, and the settable test sits at the verb. Observed by AC1.
- **S2** — The bound. `LANDING_FIELDS` gains `record-epoch`, after `handover-epoch`. `--deploy record` writes
  `derive_record_epoch(slug, sha, root)`, the epoch at which this landing held the build lease, in the first
  write, so a later session cannot move it. That is the epoch of this landing's own hand-over where the
  lease's history holds one (S4), else the lease's epoch now, by `read_lease_epoch(slug, root)`, else `-`
  where the remote holds no lease. The hand-over comes first because `run_unlease` can hand over before the
  landing has a record, and names `--deploy record` as the repair: the next run may hold the lease one epoch
  on by then, and that epoch as the bound would read the true hand-over as forged for good. A dead read, a
  malformed epoch among them (DEPL-dShippedRelease-95 S2), exits 2 and writes nothing. The `landing` row of
  `tools/memory-tree/record-kinds.toml` gains the field in the same pass, as unit 95 S1 gives it its own.
  Observed by AC2.
- **S3** — The value. `run_unlease` writes a decimal integer, and the term reads anything else as forged.
  Observed by AC1.
- **S4** — The history read. `tools/loop/deploy_items.py#read_handovers` is the one reader of the hand-overs on
  a lease's history. It answers each record that carries DEPL-dShippedRelease-95 S1's line
  `handover: <landed sha>`, newest first, as that landing and the epoch, or no epoch where the record is no
  release at one. `read_handover_epoch` asks it by landing, for S2 and S5.
  `unattended.sh --lease released build <slug> <n>` is a thin act over the same reader, by the verb
  `deploy_items.py handover-landing --slug <slug> --epoch <n>`: a new read-only act of TOOL-dPlacedRequest-1's
  landed `--lease` verb, dispatched beside `status` and `show` and ahead of
  `tools/unattended/unattended.sh#run_lease_verb`, which refuses an act it does not write with exit 2. It
  exits 0 naming the landing handed over at epoch `<n>`, 1 where none was, and 2 where the lease does not
  read, or where none was found and a record naming a landing is no release. A lease released by hand names
  no landing, so it is no hand-over at any epoch. Observed by AC3, and the act by a check in the same case
  and by its rows in `tools/unattended/unattended.test.sh`.
- **S5** — The term. `check_unleased` on a true `test_carry_forward_landing` with a field that is not `-`
  passes when the field is a positive integer at or above `record-epoch`, `read_lease_epoch` is at or above
  it, and the record of the lease's history that names this landing is a release at that epoch, by S4's
  `read_handover_epoch`. A `record-epoch` of `-` compares nothing, so the lease and its history decide. A
  release by hand, or another landing's hand-over at the same epoch, bears nothing out. A failed compare
  prints `held · check_unleased · forged · handover-epoch` and why, and a lease or a history that does not
  read prints `dead probe`. A field of `-` stands as unit 95 S3 says. Observed by AC2, AC3, AC4.

## 3. Non-goals (OUT)

- The witness written after a kill, and the field's row in `record-kinds.toml`: round-3 ids 60, 8 and 32, in
  the minors batch.
- The lease read: DEPL-dShippedRelease-95 S2 runs the landed `--lease status` and refuses a malformed epoch, round-3 id 31.
- A signature: unit 73 §8 F1 stands.

### Edges

- **consumes-from** `DEPL-dShippedRelease-95` — S1 and S3, which this unit supersedes, `read_lease_epoch`, and S1's line `handover: <landed sha>`, which S4 reads
- **consumes-from** `DEPL-dShippedRelease-1` — `LANDING_FIELDS`, S2's writer and S6's settable set
- **consumes-from** `DEPL-dShippedRelease-69` — S2's hand-over, the record S4 reads
- **consumes-from** `DEPL-dShippedRelease-4` — `check_unleased` and `run_unlease`
- **hands-off** `DEPL-dShippedRelease-125` — `record-epoch`, the bound and S4's act, which that unit's witness repair and field row read (round-3 ids 8, 31, 32, 60)
- **hands-off** `DEPL-dShippedRelease-129` — S4's act and S5's three compares, which those plants reach (round-4 id 2)
- **hands-off** `DEPL-dShippedRelease-138` — S2, S4 and S5, which the batch repairs (round-4 ids 7, 20, 48, 63)

## 4. Design

### Evidence

- TOOL-dPlacedRequest-1 S3: a take writes the read epoch plus one, and "every other write keeps it", so a `--lease release` writes the holder's own epoch.
- TOOL-dPlacedRequest-16 S1: a `released` record is taken "at its epoch plus one", so a next run's epoch is above the hand-over's, and an earlier landing's hand-over sits below this landing's lease epoch.
- DEPL-dShippedRelease-95 S1 ends the release that hands a lease over on `handover: <landed sha>`, so a hand-over is told from a release by hand, and one landing's from another's.
- Unit 1 S6 lists five settable fields, and unit 95's Supersedes adds a sixth.
- The lease rules above have landed, in `tools/unattended/unattended.sh#check_claim_writable`, `#write_claim` and `#read_claims`. No landed act of `--lease` answers S4's question: `read_claims` walks a row while the epoch is its tip's and stops, and `#write_fence_beat`'s `--after` tests one tip at the holder's own epoch. Unit 95's `read_handover_epoch` answers it for one landing, so S4 draws the read of the history out of it, and the term and the act share one reader.
- With `RUN_CLAIMS` off every read act of `--lease` prints `lease — off · <tail>` and exits 0, `--lease released` among them, so its 0 is an answer only with the line that names the landing. S5 does not call that act: it asks the reader once `read_lease_epoch` has fetched the lease, and that function takes the off line as a dead read.

### The honest path

| Step | Epoch |
|---|---|
| The spec run holds the lease | E |
| `--deploy record` writes `record-epoch` | E |
| `run_unlease` releases, and writes `handover-epoch` | E |
| The build run acquires | E+1 |
| `check_unleased`: E ≥ E, the tip's E+1 ≥ E, the release that names this landing at E | passes |

An earlier landing's hand-over sits at an epoch below E, so it fails the first compare. With the
bound moved down to it by a raw write, the history refuses it, since that release names the other landing.

Where `run_unlease` released before the landing had a record, `--deploy record` runs after the release, with
the build run perhaps at E+1. S2 writes E all the same, off the hand-over's own record, and the row above passes.

### Supersedes

- Unit 95 S1's "settable by `set_landing_field`", and its Supersedes' "S6's settable list gains the key".
- Unit 95 S3's pass on any non-`-` value at or below the lease's epoch.
- Unit 95 §4's rejected alternative "Walking the lease ref's chain for a bare `released` record", in its last words alone, "and the close asks the field": the close asks the field and the history. A bare `released` record still answers nothing, here as in unit 95 §3's non-goal, since S4 reads only the line that names a landing.
- Unit 95 §5's security line: §5 here.
- Unit 1 §4 "Data model" gains one line, `record-epoch: <n>`, or `-` for a build with no lease, after `handover-epoch`.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `record-epoch` | landing record field | none |
| `--lease released` | an act of the `--lease` verb | none |
| `handover-landing` | a verb of `tools/loop/deploy_items.py`, which that act asks | none |
| `read_handovers`, `print_handover_landing`, `derive_record_epoch`, `render_forged_epoch` | functions, `tools/loop/deploy_items.py` | `py.function`, each OK by `--suggest` at `f14b19b256` |
| `print_lease_released` | a shell function, `tools/unattended/unattended.sh` | `sh.function`, OK by `--suggest` at `f14b19b256` |

### Migration

None. The record is new in this build, so no landed record lacks the field.

### Files touched (estimate)

- `tools/loop/deploy_items.py`: S2, S3, S4, S5
- `tools/unattended/unattended.sh`: S1, S4
- `tools/unattended/unattended.test.sh`: a row for each new exit of the driver
- `tools/memory-tree/record-kinds.toml`: S2's field on the `landing` row
- `tools/loop/deploy_fixture.py`: the cases of §6
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: the act
- `help/loop.md`: the act, beside `--lease status` and `--lease show`
- `help/deploy.md`: the field, the door and the forged answer
- `tools/loop/README.md`: the same three, and the reader
- `memory/map/generated/symbols.json`: the symbol index, rendered again

### Alternatives rejected

- **The field alone, with an integer check.** A typed `0` is an integer, and passes the lease compare.
- **Reading each unit lease and mail ref again.** They are the next run's, unit 95's reason, which stands.

## 5. Production-readiness checklist

- security — a landing field a close term trusts is refused at `--deploy field`, and the term reads the lease's own history, which no field sets. A session writing `refs/gov/landing/<sha>` by hand can move both fields, in the open on the remote, the exposure units 83 to 90 §5 state; it still needs a release on the chain that names the landing, which a push grant can write too, as openly.
- perf / scale — one read of the lease's first-parent history per close on a carry-forward landing, and one per landing record written, each bounded by the lease's length.
- error / empty / loading states — S5 names `-`, a forged value and a dead probe, and §6 plants each.
- observability — the term prints `check_unleased — carried · epoch <n> ≥ <hand-over>` on a pass, as unit 95 §5 states.
- risks — a run that never released has no `released` record, and reads `-`, unit 4 S11's terms.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the record is new in this build, so no landed record lacks the field.
- user docs — `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`, states the `--lease released` act, and `help/loop.md`, the page anchored to the `--lease` verb, states it too; the act adds no flag, so that anchor's fingerprint stands. `help/deploy.md` states the field, that `--deploy field` refuses both epochs, and what `forged · handover-epoch` means and how to repair it; `tools/loop/README.md` states the same for the kit.

## 6. Acceptance criteria

- **AC1** — When `unattended.sh --deploy field <sha> handover-epoch 0` runs, it exits 2 naming the key as not
  settable, and `read-landing` prints `handover-epoch<TAB>-`; the same for `record-epoch`.
  Red when: a typed value skips every unit lease and mail ref.
- **AC2** — When `python deploy_fixture.py --case engine-handover-forged` plants `handover-epoch: 0` beneath
  `record-epoch: 3` through a raw ref write, and again `handover-epoch: x`, `--deploy close` exits 3
  printing `forged · handover-epoch`, with `read-landing` printing `record-epoch<TAB>3`.
  Red when: a value past the door closes a spec run with leases live.
- **AC3** — When the case plants an earlier landing's real `released` record at an epoch below `record-epoch`,
  `--deploy close` exits 3 printing `forged`, and with the remote killed it exits 3 printing `dead probe`.
  Red when: an earlier landing's hand-over answers for this one, or a fault reads as a forgery.
- **AC4** — When `python deploy_fixture.py --case engine-two-runs-late-close` runs, unit 95 AC1 stands: the
  close records row T3 with the build run live, the field equal to `record-epoch`.
  Red when: the bound refuses the honest hand-over.

## 7. Gates

`unattended kit gate` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `integrations release`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC4 · `engine-handover-forged`, its failing case S4's history read cut out · none
New arm: tools/unattended/unattended.test.sh · covers AC1 · a row for each new exit of the driver, the door's two refusals and the act's, its failing case a crash of the reader taken for an epoch with no hand-over · none

## 8. Open questions

- **F1 — Above, or at or above, this landing's lease epoch?** Report item H9's corrected fix reads "above".
  A release keeps the holder's epoch (TOOL-dPlacedRequest-1 S3), so the honest `handover-epoch` equals
  `record-epoch`, and "above" refuses the case the unit exists to pass. Options: (a) at or above; (b) above.
  (b) fails AC4. An earlier landing's hand-over sits strictly below, because the next take raised the
  epoch (TOOL-dPlacedRequest-16 S1), so (a) keeps what "above" was for. RESOLVED (agent, 2026-11-01,
  delegated): (a), rung 1, a criterion already written. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 59 (HIGH, item H9) of the round-3 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 129, 138); no scope, design or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §2 S2 and S4, §4, §5, §6 AC4, §10 · re-grounded on HEAD `04fefcde5c`: the lease rules and the `--lease` verb are cited as landed, S4 names where the act dispatches and why no landed act answers it, S2's field joins the record-kind row its gate compares, the help page of the verb joins Files touched, and the close move is row T3, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S2, §3: the epoch read it rests on refuses a malformed record, and that refusal is DEPL-dShippedRelease-95's.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-28 · §2 S2, S4 and S5, §3 Edges, §4 Evidence, The honest path, Supersedes, Inventory and Files touched, §5, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `f14b19b256`: 2026-12-28-build-DEPL-dShippedRelease-123-deviation-956 (the hand-over stands on the release that names the landing, by one reader the term and `--lease released` share, and not on any release at its epoch), 2026-12-28-build-DEPL-dShippedRelease-123-deviation-957 (`record-epoch` is the epoch of this landing's own hand-over where one is on the lease's history, else the lease's, else `-`, which bounds nothing) and 2026-12-28-build-DEPL-dShippedRelease-123-deviation-958 (the suite rows, `help/deploy.md`, the loop kit's README and the symbol index join Files touched). No status, and no criterion's label or text, moved.

## 10. Reuse audit

The seams extended are `check_unleased` (unit 4 S11, unit 95 S3), the landed `--lease` verb (TOOL-dPlacedRequest-1) and
`tools/loop/deploy_items.py#read_handover_epoch` (DEPL-dShippedRelease-95 S1), whose read of the lease's history S4
draws out as `read_handovers`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no lease history reader, and §4
says why no existing seam fits S4's question among the driver's acts. The recall probe surfaced units 94 and 95,
which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how can a close term trust a landing field" --terms "handover-epoch landing field set_landing_field settable lease epoch released forged door check_unleased"`
