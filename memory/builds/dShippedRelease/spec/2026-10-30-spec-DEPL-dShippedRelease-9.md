# DEPL-dShippedRelease-9 — a derived runbook: the operator order for install and update, rendered from the kit descriptors, a hand edit red at render parity

**Status:** CLOSED · rev-7 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 31 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0419@c78ef1a4 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-9-deviation-91.md](../build/2026-10-30-build-DEPL-dShippedRelease-9-deviation-91.md) | deviation | — |
| [2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md](../build/2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md) | research | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 |
| [2026-11-01-build-DEPL-dShippedRelease-9-close-verb-brief.md](../build/2026-11-01-build-DEPL-dShippedRelease-9-close-verb-brief.md) | research | — |
| [2026-11-01-build-DEPL-dShippedRelease-9-close-verb-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-9-close-verb-return.md) | research | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-9-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1276.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1276.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1277.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1277.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1278.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1278.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1279.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1279.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1280.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1280.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1281.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1281.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-9-deviation-1282.md](../build/2026-12-30-build-DEPL-dShippedRelease-9-deviation-1282.md) | deviation | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-30-prompt-DEPL-dShippedRelease-9-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-9-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-9-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-9-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-9-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-9-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-9-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-9-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

`WIRE-INTO-PROJECT.md` is 173,022 bytes of hand-written prose (PINNED, measured at `04fefcde5c`), and the
only check on it, `tools/govkit/check_runbook_parity.py`, asks whether an anchor exists and says in its
docstring that it does not grade prose, so the order an operator installs and updates kits in is stated
nowhere a machine grades (`gap-deploy-08`). This unit renders that order from the kit descriptors into
one region of the runbook, through dOrderedCharter's renderer as a new scope, so a hand edit to the
region is red at render parity, and it lets the rendered rows answer the population check, whose
ratchet of entries with no section, `PROBLEM_PIN`, falls to 0 from the value DEPL-dShippedRelease-10 left, 16
PINNED at `f2c963b4e3`. Units the audit rounds added follow it in build order, so its header advances
DEPL-dShippedRelease-32, which stays open until the last unit in build order.

## 2. Scope (IN)

This unit owns no node. The order it renders is the one `item.kits.install` and `item.kits.update`
(DEPL-dShippedRelease-17) walk, `tools/govkit/govkit.py#derive_install_order`'s, which DEPL-dShippedRelease-67 S2
holds equal to `read_kit_rows`.

Landed at `04fefcde5c`, and called rather than built: PLAY-dOrderedCharter-20's
`tools/playbook/renderers.toml`, `--render-scope`, `--check-render` and the
`instruction render (one renderer of record)` leg; the `region_py` block `tools/playbook/render_playbook.py`
carries, `read_region` and `set_region` (TOOL-dLinkedLibrary-18), whose `set_region` refuses a body line that
begins with either marker (TOOL-dLinkedLibrary-52) and reads no further into the line; and
`tools/lib/needs_graph.py#derive_needs_order` (TOOL-dDeclaredLoop-12).
Build-run preconditions, unbuilt at that commit: units 10, whose `read_schema_file` reads the kit schema, and
21 of this build.
dPlacedRequest, dKeptSession, dFairHearing and dSafePassage reach this unit only through those.

- **S1** — The region. One pair of marker lines, `<!-- gov:runbook-order -->` and
  `<!-- /gov:runbook-order -->`, in `WIRE-INTO-PROJECT.md`, under a new hand-written heading
  `## The operator order — install and update`, placed before `## 0`. Every byte outside the pair stays
  hand-written; the two markers stay byte for byte. The write reads and writes the file as bytes, and each
  line of the region takes the ending of the open marker's line, so a CRLF checkout keeps its own. Observed
  by AC1 and AC2.
- **S2** — The scope. `runbook` joins the scopes of `tools/playbook/render_playbook.py`:
  `--render-scope runbook --target <tree>` writes the region through `set_region`, and
  `--check-render --scope runbook --target <tree>` compares it. `runbook` joins `#RENDER_SCOPES`, `#main`'s
  dispatch and `#run_check_render` there, whose no-scope arm calls each scope by name. A `[[target]]` row of `renderers.toml` claims
  it, `paths = ["WIRE-INTO-PROJECT.md"]`, `renderer = "playbook:runbook"`,
  `region = "gov:runbook-order"`, and `read_runbook_target` reads the path and the marker from that row,
  so neither is typed in the scope. `tools/playbook/instruction_units.py#read_renderers` returns `paths` and
  `renderer` alone and `#check_renderers` there reds a path claiming no instruction file, so the first also
  returns `region`, `playbook:runbook` joins `#RENDERERS`, and a row of that renderer leaves the claims compare,
  S5 grading its path (§8 F9). `region` belongs to that renderer alone: one on a row of any other is red, and
  so is a runbook row with none, so no other row leaves the compare by it. Observed by AC1, AC5 and AC9.
  **Readers:** by name: `tools/playbook/instructions_edit.py`, in `run_render`, which renders every `playbook:` scope
  after an instruction edit and so re-renders the region in gov and prints S5's skip elsewhere ·
  by value: `tools/playbook/render_playbook.py#derive_entry_aliases` and the envelope check of
  `tools/playbook/instruction_units.py`, which keep `playbook:entry-files` rows alone.
- **S3** — The rows. `render_runbook_order(rows)` is pure: it takes `read_kit_rows(root)`
  (DEPL-dShippedRelease-10 S6) and returns the table §4 "The table" states, one row per kit in that
  order, each column read from one descriptor key. Each key is checked against the `[[field]]` rows of
  `kit-schema.toml` through `read_schema_file` before the first row renders, so a renamed field refuses
  rather than blanking a column. A row whose `installable` is `false` stays out of the order: it
  carries `—` for its number, `not installable: <why_not_installable>` as its Install cell, and sorts
  after every numbered row. An argv token
  renders as §4 states; a token the render does not know refuses naming the kit and the token, and
  `{kit}` in an argv of a kit with no folder of its own is one. No cell
  reads a kit version. Observed by AC1, AC4 and AC8.
- **S4** — Render parity, defined here because no record defines it: the bytes between the pair of
  `WIRE-INTO-PROJECT.md`, one trailing carriage return of each line aside, equal `render_runbook_order`'s
  output over the tree's own descriptors.
  `check_runbook_order` makes that compare, and a difference exits 1 with one line naming the file, the
  region, the first differing line and the remedy, the `--render-scope runbook` command. Bytes outside
  the pair are not compared. Observed by AC2 and AC3.
- **S5** — The refusals. Each exits non-zero with the file unchanged and names its cause: no pair, two
  pairs, a body holding either marker anywhere, an empty `read_kit_rows`, a `requires` cycle, a `[[target]]` row
  absent. `build_runbook_region` makes the marker refusal, before `set_region` is called, since a `purpose`
  sits inside a table row and `set_region` reads a line's start alone. A tree holding no
  `WIRE-INTO-PROJECT.md`, every adopter since the file does not ship, prints one `runbook: no target in this tree` line and exits 0 before any descriptor is read, though the
  `renderers.toml` row ships there. That skip is no
  coverage in gov: `tools/govkit/check_runbook_parity.py#main` reds the absent file there. Observed by AC5.
- **S6** — The population check. `tools/govkit/check_runbook_parity.py` reads the region through an
  inline `region_py` block and credits each kit id in a rendered row as that entry's section, beside the
  anchors, with the two-way arm and a missing pair red. `PROBLEM_PIN` moves from the value DEPL-dShippedRelease-10 left to
  0 in the same commit. The arm that asked for a lower pin is deleted with the history of the pin's values, since
  no count stands under 0, and the remedy a problem prints is a render of the order. The docstring's
  "WHAT IT DOES NOT DO" paragraph says where render parity lives. The
  anchors of the hand-written sections stay, and so do the two `runbook_exempt` rows of `registry.toml`, `lib`'s
  and `govkit`'s, which excuse nothing now that each entry has a rendered row. Observed by AC6.
- **S7** — The hand-written sentences. The runbook's opening paragraph gains a sentence
  holding the words "the rendered order", which wins where a section's position disagrees with it, and
  the new heading gains one saying `govkit apply` orders a selection by the same rule and `govkit
  update` walks the receipt's `kits` in the order `apply` wrote them, any kit the default set gained
  after them (`tools/govkit/govkit.py#_cmd_apply`, `#_cmd_update`). The same sentence adds that a path spells a
  kit's folder in gov and that `govkit` installs `<prefix>/workflows/` as `<prefix>/review-harness/`. Observed
  by AC9.
- **S8** — The leg. Render parity runs in the `instruction render (one renderer of record)` leg, and that
  leg must declare no `doc_reads`, as it does not at `04fefcde5c`, or declare `WIRE-INTO-PROJECT.md`, because a
  doc-only push skips a leg that declares `doc_reads` and none of whose paths moved, and the runbook is in
  `GATE_DOC_PATHS` of `.githooks/gate-env.sh`. No new leg. Observed by AC7.
- **S9** — The plants. `python tools/playbook/instruction_units.py fixture --plant <case>`, the seam
  PLAY-dOrderedCharter-20 S10 built, its cases the `PLANTS` table there, gains `runbook-order`, `runbook-hand-edit`, `runbook-stale`,
  `runbook-not-installable`, `runbook-refusals` and `runbook-tokens`, each a throwaway tree of three
  descriptors, a `kit-schema.toml`, a `renderers.toml` and a runbook. Observed by AC1, AC2, AC3, AC4, AC5
  and AC8.
- **S10** — The region writes no lock row (§8 F5). A `[[target]]` row carrying `region` writes no row
  through `tools/playbook/instruction_units.py#write_lock_row`: `write_runbook_order`, the `runbook`
  scope's write, calls none, where `tools/playbook/render_playbook.py#write_charter_lock` and
  `#run_entry_files` record their scopes' rows. So `.governance/instructions.lock` holds no row for
  `WIRE-INTO-PROJECT.md`, `lock --check` (`#check_lock`) never hashes the narrative around the region,
  and the region's parity is S4's alone. A seventh plant, `runbook-lock`, joins S9's. The build run
  closes ask row DEPL-dShippedRelease-39 when this unit lands. Observed by AC10.

## 3. Non-goals (OUT)

- Rendering the rest of the runbook. The per-kit sections, the migrations and the harness-migration
  blocks `tools/govkit/selftest.py#main` cuts out by their markers stay hand-written.
- Rendering the `govkit` verbs: §8 F7.
- `kit-schema.toml`, `read_kit_rows`, `purpose`, `installable` and `why_not_installable`: units 10 and
  21. This unit reads them.
- Retiring `skills/deploy-governance/SKILL.md`. `layer-expansions.md:440` says it retires, and no clause
  of this build carries that (`gap-tool-05` has no spec).
- The `[isolate]` ports and the emitted `up —` line: §8 F8.
- TOOL-aHonedRuleset-15's install-path defects and the runbook's other open asks.
- Regenerating the region at the lander or at an adopter's update: §4 "Alternatives rejected".

### Edges

- **consumes-from** `DEPL-dShippedRelease-10` — `kit-schema.toml`, the `[[field]]` rows each column is checked against, and `read_kit_rows`, the rows and their order; without them there is nothing to render
- **consumes-from** `DEPL-dShippedRelease-21` — `installable`, `why_not_installable` and `purpose`, the fields the not-installable rows and the Purpose column render
- **consumes-from** external — PLAY-dOrderedCharter-20 S4, S5, S8 and S10 (the renderer table, the scopes, the render gate, the fixture verb), TOOL-dLinkedLibrary-18 S2 and TOOL-dLinkedLibrary-52 (the region factory), each landed at `04fefcde5c`
- **hands-off** `DEPL-dShippedRelease-78` — parity's line ending, which that unit finds built (review id 37), and its figure, which the minors batch repairs (review ids 19, 59)

## 4. Design

### The table

The region holds one table and nothing else.

```markdown
<!-- gov:runbook-order -->
| # | Kit | Purpose | Requires | Install | Update | Verify |
|---|---|---|---|---|---|---|
| 1 | `playbook` | <purpose> | — | — | — | — |
| 2 | `memory-tree` | <purpose> | — | `bash <prefix>/memory-tree/adopt-memory-tree.sh --scaffold` | `…` | — |
| 3 | `memory-recall` | <purpose> | `memory-tree` | `…` | `…` | `…` |
| — | `lib` | <purpose> | — | not installable: <why_not_installable> | — | — |
<!-- /gov:runbook-order -->
```

| Column | Descriptor key | Rendered as |
|---|---|---|
| # | `installable` | the row's position among installable rows, `—` when `false` |
| Kit | `id` | backticked |
| Purpose | `purpose` | whitespace squeezed, each pipe escaped |
| Requires | `requires` | each id backticked, comma-joined, `—` when empty |
| Install | `adopt`, `selectable`, `why_not_installable` | the `[adopt]` argv, or that of the entry its `via` names, `conditional` when `selectable` says so and it has none, `—` otherwise |
| Update | `regenerate` | each `[[regenerate]]` argv, joined by ` ; `, `—` when none |
| Verify | `check` | the `[check]` argv, `—` when none |

`{prefix}` renders `<prefix>`, `{kit}` renders `<prefix>/<home>` from the descriptor's `home`,
`{memory_root}` and `{map_root}` render `<memory_root>` and `<map_root>`: the four of
`tools/run-gates/regen.py#TOKENS`. `{preset}`, the operator's answer in the policy kit's `[adopt]` argv, renders
`<preset>`. `{kit}` of a kit with no folder of its own, its `home` `.` or outside the prefix, is a token the render
refuses. At a target `tools/govkit/upgrade_steps.py#target_context` resolves `{kit}` by the entry's id, and
`review-harness` is the one kit rendering `{kit}` whose folder in gov is not its id, so the heading's sentence says
where it lands (S7). The literal prefix never appears, because `tools/check-install-prefix.sh` bans it in this file. The
descriptors' argvs use `{prefix}`, `{kit}` and `{preset}` only, PINNED at `04fefcde5c`.

One region serves both orders because they are one order: `apply` writes `kits` in selection order
(`tools/govkit/govkit.py#_cmd_apply`) and `update` walks that list, appending what the default set
gained (`#_cmd_update`). `read_kit_rows` orders through `derive_needs_order`, which
`#derive_install_order` there calls, so the rendered order and `govkit`'s are one computation.

### The flow

```python
def read_runbook_target(root):          # the `playbook:runbook` row, or a Refusal
def render_runbook_order(rows):         # rows -> the region's body, pure
def write_runbook_order(root):          # set_region over the file's bytes, the region in its open marker's line ending
def check_runbook_order(root):          # read_region against render_runbook_order, one trailing CR of a line aside
```

`--check-render` with no scope reaches the last. Its leg, not `govkit runbook parity`, carries the
byte compare (§8 F2); `check_runbook_parity.py` keeps its population, every
registry entry, and each has a rendered row, `lib` and `govkit` unnumbered. Their two `runbook_exempt` rows stay,
since `registry.toml` is outside the write set. `RENDERED_ROW` is its one new
pattern, anchored at a line opening `| <n> | ` or `| — | ` followed by a backticked id, and read only
inside the pair.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `render_runbook_order`, `read_runbook_target`, `write_runbook_order`, `check_runbook_order` | functions | `py.function`, each OK by `--suggest` at `5d1c82ac` |
| `RENDERED_ROW`, `RUNBOOK_REGION` | constants of `check_runbook_parity.py` | `py.constant` is undeclared, so no cell grades them |
| `runbook`, `playbook:runbook` | a render scope and its renderer id | none |
| `region` | a key of a `[[target]]` row | none |
| `gov:runbook-order` | a marker pair, the `gov:` family of `gov:playbook` | none |
| the six plants of S9 | fixture cases | none |
| `runbook-lock` | the plant of S10, a fixture case | none |

### Migration

None. `WIRE-INTO-PROJECT.md` is no registry entry's file, so no adopter holds it and no upgrade step is
owed. The build pass adds the pair and the heading by hand, then runs the render once.

### Rollout

Live at landing, at order 31, after every unit that moves a descriptor key this table reads. A branch
that changes a descriptor column after this lands owes one re-render, which the leg's remedy line names.

### Files touched (estimate)

- `WIRE-INTO-PROJECT.md`
- `tools/playbook/render_playbook.py`
- `tools/playbook/instruction_units.py`: S2, S9
- `tools/playbook/renderers.toml`: the row, and the head comment's list of renderers
- `tools/govkit/check_runbook_parity.py`
- `tools/govkit/selftest.py`

### Alternatives rejected

- **The whole file rendered.** Rejected by reading it: 2,301 lines, PINNED at `04fefcde5c`, from which `tools/govkit/selftest.py` cuts
  four bash blocks by their markers, and no descriptor holds the derive-or-ask judgement the rest
  carries. A template holding them all would be the same prose in a second file.
- **A `gen:` marker pair.** `GEN_REGION_AWK` strips that family for the memory tree's readers, and this
  file is no memory record; `gov:` is the family of `AGENTS.md`'s region and of TOOL-dWellOiledMachine-21 S4's
  `gov:harness-prompts`.
- **A version column.** `cmd_mint` moves versions at every landing whose shipped bytes moved
  (`tools/govkit/govkit.py#cmd_mint`), after the branch's render, so the region would stale on its own
  landing.
- **A `[[regenerate]]` row.** A row on `tools/playbook/kit.toml` runs at every adopter's update and its
  `writes` is what a rollback restores, for a file no adopter holds. The leg's remedy line
  costs one command on the rare commit that needs it.
- **A byte compare inside `check_runbook_parity.py`.** A second comparator of one render, reached from
  an expansion kit, for a gate PLAY-dOrderedCharter-20 S8 already runs over every scope.
- **`WIRE-INTO-PROJECT.md` in `INSTRUCTION_PATHSPECS`.** §8 F4.

## 5. Production-readiness checklist

- security — no new secret, egress or automation surface; the scope writes one file, between one pair
  of markers the table names, under `build_runbook_region`'s refusal of a body
  holding either marker anywhere, `set_region`'s own reading a line's start alone.
- perf / scale — one descriptor read per run, and the compare costs milliseconds; one row per registry entry.
- error / empty / loading states — every refusal of S5 leaves the file unchanged; an empty population
  refuses, so a table of no rows never reads as parity.
- observability — one line on green naming the row count, one on red naming the file, region, line and
  remedy; the no-target skip prints.
- risks — two branches that each move a descriptor column conflict inside the region, and re-rendering
  resolves it (the class of PLAY-dClosedLoop-35). A file of this exact name in an adopter's own tree
  with no pair would refuse, which no registry row can cause, since none ships it.
- testing — the plants of S9, both ways, and the `govkit selftest` arm of §7.
- migration — none: §4 "Migration".
- user docs — N/A for `help/`: no adopter-facing command or file changes, and the runbook is its own
  reader's page. `tools/playbook/README.md` is untouched, since a scope adds no adopter step.

## 6. Acceptance criteria

- **AC1** — When `python instruction_units.py fixture --plant runbook-order` renders a tree whose kit `a`
  requires `c`, `--check-render --scope runbook` exits 0, the rows read `c`, `a`, `b`, and a second
  render leaves `git hash-object` of the file unchanged; on the tree, the numbered rows of
  `WIRE-INTO-PROJECT.md` keep the relative order of the ids `python kit_factory.py --list` prints.
  Red when: rows sort alphabetically, a second order exists, or a render moves a byte twice.
- **AC2** — When `python instruction_units.py fixture --plant runbook-hand-edit` changes one byte of a
  rendered row, `python tools/playbook/render_playbook.py --check-render --scope runbook --target <tree>`
  exits 1 naming `WIRE-INTO-PROJECT.md`, `gov:runbook-order`, the line and the re-render command, and
  exits 0 once restored; a byte changed outside the pair exits 0.
  Red when: a hand edit to the rendered section passes, or an edit to the narrative reds.
- **AC3** — When `python instruction_units.py fixture --plant runbook-stale` adds a `requires` edge to one
  descriptor with no re-render, the check exits 1, and after `--render-scope runbook` it exits 0 and the
  order has moved.
  Red when: a row survives the descriptor it was read from.
- **AC4** — When `python instruction_units.py fixture --plant runbook-not-installable` holds a descriptor
  carrying `installable = false` and `why_not_installable`, that kit's row carries `—` for its number and
  the reason in Install, and sorts last; with the key absent the row is numbered.
  Red when: a not-installable kit gets a place in the order.
- **AC5** — When `python instruction_units.py fixture --plant runbook-refusals` runs its cases, no pair, two
  pairs, a `purpose` holding the marker, an empty population, a `requires` cycle, no `[[target]]` row and a
  column key absent from `kit-schema.toml` each exit non-zero naming the cause with the file's
  `git hash-object` unchanged; a tree with no runbook prints `runbook: no target in this tree` and exits 0,
  and `--check-render` with no scope names no red for the `renderers.toml` row there.
  Red when: an empty or malformed region reads as parity, or a refused render writes.
- **AC6** — When `python tools/govkit/check_runbook_parity.py` runs on the tree it prints
  `0 problem(s) · pin 0`; in a fixture repository holding a copy of it, a registry of two entries, one
  anchored and one rendered, it exits 0; with the rendered row deleted it exits 1 naming that entry; with a
  row naming no entry it exits 1 naming the row; with the pair gone it exits 1.
  Red when: a section-less entry passes, or the check credits a row outside the pair.
  fixture: a scratch repository under `%TEMP%/<short-name>`; the checker finds its root by `.git`.
  figure: 0 is the pin and any problem reds, the arm for a count under it being deleted; it fell from 16, PINNED
  at `f2c963b4e3`. The tree holds more entries and anchors than the 31 and 14 PINNED at `04fefcde5c`, and every
  entry is rendered, `lib` and `govkit` unnumbered, so their `runbook_exempt` rows excuse nothing.
- **AC7** — When `python -c "import json, sys; print([(l['argv'], l.get('doc_reads')) for l in json.load(open(sys.argv[1], encoding='utf-8')) if l['name'] == 'instruction render (one renderer of record)'])" tools/gate-legs.json`
  runs, it prints one row whose argv runs `--check-render` with no `--scope`, its `doc_reads` `None` or
  naming `WIRE-INTO-PROJECT.md`.
  Red when: a doc-only push of a hand edit to the region skips the compare.
- **AC8** — When `python instruction_units.py fixture --plant runbook-tokens` renders argvs using `{prefix}`,
  `{kit}` and `{preset}`, the rows spell `<prefix>/<home>/…`, `<preset>` and no literal prefix or brace, a pipe in a `purpose`
  stays in one cell, and an argv carrying `{nosuch}` refuses naming the kit and the token.
  Red when: a literal prefix reaches the runbook, or an unknown token renders.
- **AC9** — When `git grep -n -F "playbook:runbook" -- '*renderers.toml'` and `git grep -n -F "the rendered
  order" -- WIRE-INTO-PROJECT.md` run, each prints at least one line, and `python
  tools/playbook/render_playbook.py --check-render --scope runbook --target .` exits 0 on the tree.
  Red when: the row or a sentence is missing, or the landed region is stale.
- **AC10** — When `python instruction_units.py fixture --plant runbook-lock` runs `--render-scope runbook`
  over a tree whose lock holds the charter's row, then changes one byte of `WIRE-INTO-PROJECT.md`
  outside the pair, `.governance/instructions.lock` holds no row naming `WIRE-INTO-PROJECT.md`, the
  charter's row is unchanged, and `python instruction_units.py lock --check` exits 0.
  Red when: the region's render writes a lock row, or a narrative edit reds the lock.

## 7. Gates

`govkit runbook parity` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `playbook render selftest` · `policy fixtures` · `playbook parity` · `install-prefix (shipped surface)` · `dead-path carriers (deleted files still named)` · `python resolver (behaviour + inline parity + idiom ban)` · `spec tokens (a spec's own names resolve)` · `instruction render (one renderer of record)` · `offer selftest`

New arm: tools/playbook/instruction_units.py · covers AC1 AC2 AC3 AC4 AC5 AC8 AC10 · the `runbook-*` fixture cases of S9 and S10, each failing case staged by its plant · none
New arm: tools/govkit/selftest.py · covers AC6 · a scratch repository holding a copy of `check_runbook_parity.py`, its failing case a rendered row deleted · none

The first arm runs under `instruction units selftest`, which declares no guard and so runs on every bar. The list
above, made from the guards the changed files trip, does not name it.

## 8. Open questions

- **F1 — Does the runbook render whole, or by region?** Scout E's F5. Options: (a) the whole file from a
  template; (b) one region. The clause says "a hand edit to a rendered section", and its subject is
  "the operator order", not the runbook.
  RESOLVED (agent, 2026-10-30, delegated): (b), rung 1. widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 `WIRE-INTO-PROJECT.md`, a governance carrier the clause names, gains one rendered region, its heading and two hand-written sentences
- **F2 — What is "render parity"?** Scout E's F6 and disagreement 8: it appears only in v2's chain rows.
  Options: (a) PLAY-dOrderedCharter-20's gate with a new scope; (b) a stronger `govkit runbook parity`
  keeping the leg's name. The clause says "dOrderedCharter's renderer", and that spec's S8 grades every
  scope's bytes, so (b) adds a second comparator. The `govkit runbook parity` leg keeps its name and
  its population, as fates:180 has it stay, and S4 states the definition.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the most feature-rich survivor. widens: none · relaxes: none
- **F3 — How does a core renderer reach the install order, which sits in
  `tools/govkit/govkit.py#derive_install_order`?** Scout E's F4. Options: (a) an `optional` row under
  PLAY-dOrderedCharter-16 S2 with a named fallback; (b) a reader in the core.
  `layer-expansions.md:443` makes the descriptor schema a core point, and DEPL-dShippedRelease-10 S6
  puts `read_kit_rows` in `tools/playbook/kit_factory.py`, carrying `derive_needs_order` inline "so a core
  reader reaches the order with no govkit". The scope calls `read_kit_rows` and imports nothing from
  `tools/govkit/`, so `check_layers.py` finds no edge.
  RESOLVED (agent, 2026-10-30, delegated): (b), rung 1. widens: none · relaxes: none
- **F4 — Does the runbook join `INSTRUCTION_PATHSPECS`?** Scout E's disagreement 8. Options: (a) add it;
  (b) a `[[target]]` row only. PLAY-dOrderedCharter-3 S6 reads that list as the load-bearing population,
  which a 164 KB document no agent loads whole does not belong to, and PLAY-dOrderedCharter-20 S8 would
  grow its shrink-only legacy list by one. TOOL-dWellOiledMachine-21 S4 is the precedent: its
  `messages` scope's row claims paths outside the list.
  RESOLVED (agent, 2026-10-30, delegated): (b), rung 3. widens: none · relaxes: none
- **F5 — PLAY-dOrderedCharter-20 S5 says every write records the target's lock row, and `lock --check`
  (PLAY-dOrderedCharter-12 AC4) reds any byte of the file changing, so a narrative edit here would red
  it.** Options: (a) a row carrying `region` writes no lock row; (b) a lock row hashing the region's
  bytes alone, which moves `lock --check`'s meaning. This region's parity is already
  `check_runbook_order`, and it renders no unit, so the lock would carry nothing else.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the smaller change to a parent's contract. The
  ask for dOrderedCharter, ask row DEPL-dShippedRelease-39, is withdrawn: that build is closed, each
  scope's write records its own lock row (`tools/playbook/render_playbook.py#write_charter_lock`,
  `#run_entry_files`) and `#RENDER_SCOPES` holds no region scope at HEAD `418a4dfed`, so this unit's
  scope writes none itself, S10, its criterion the ask's accept line, AC10. The build run closes ask
  row DEPL-dShippedRelease-39 when this unit lands. widens: none · relaxes: none
- **F6 — Do rendered rows answer the population check, or does its pin stay at 18?** Options: (a) credit
  a rendered row as a section, the pin at 0; (b) leave the check alone, 18 entries still reported
  section-less. The gap names the check as existence-only, and each rendered row states the kit's order,
  purpose, adopter, update and check, which is more than an anchor proves. TOOL-cMendedVintage-18 left
  the eighteen to "a separate build", and this is the build that derives them. The liveness half
  stands, since a row renders from required fields.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the most feature-rich survivor. widens: none · relaxes: none
- **F7 — Do the `govkit` verbs render too?** Options: (a) a new `[[operator_step]]` descriptor table; (b)
  typed in the renderer; (c) the kit table rendered, the verbs left in hand-written prose. The clause
  says "rendered from the kit descriptors", and no descriptor at this base holds a verb, so (b) is a
  typed fact in the renderer and (a) is a second statement of the steps `kits.install` and
  `kits.update` walk (DEPL-dShippedRelease-17), which `[one-fact]` refuses.
  RESOLVED (agent, 2026-10-30, delegated): (c), rung 3, the survivor with fewer open questions. widens: none · relaxes: none
- **F8 — Who carries `gap-deploy-08`'s `[isolate]` ports and `up —` half?** Scout E's F13: no clause
  does, and `layer-expansions.md:125` closes the gap "in part". Options: (a) leave that half open with
  an ask, recorded as a departure; (b) build an allocator and a checker here. (b) fails veto 1: it adds
  a second mechanism to a one-mechanism unit, and it grades an empty population, since
  TOOL-dWellOiledMachine-11 §3 states only an adopter's isolation pack declares services and none
  exists, which `[gate]` refuses as coverage. Deviation 91 records the departure, and
  PLAY-dOrderedCharter-2 S5 takes the credential field. Ask for dWellOiledMachine: the workspace
  allocator takes ports from an isolation pack, and an emitted `up —` line is graded · accept a planted
  pack's services get ports `allocate_workspace` records, and a planted `up —` line naming a port
  outside them is red.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 5, the most capable option failing only the goal bound, the standing ruling ER:240. widens: none · relaxes: none
- **F9 — How does a table row naming a file outside the instruction population pass `check_renderers`?** F2 and
  F4 give the scope a `[[target]]` row, and F4 cites the `messages` scope as a precedent. At `04fefcde5c` that
  scope has no row, its files being derived in code, and `tools/playbook/instruction_units.py#check_renderers`
  reds a path claiming no instruction file, in gov and at every adopter the table ships to. Options: (a) the
  `playbook:runbook` row, which alone carries `region`, is graded apart, its file present with one pair or
  absent with S5's line; (b) no row, the
  path and marker constants of the scope; (c) the runbook in `INSTRUCTION_PATHSPECS`, which F4 refuses. (b)
  fails AC9 and types the fact S2 derives. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 9, `gap-deploy-08`, the spec brief's unit row
  and shared interfaces, scout E's row and its disagreements 8 and 9.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §1 · the header's verb on DEPL-dShippedRelease-32 becomes `advances` and §1 stops calling this the last unit in build order, because the audit rounds put units after it (owner's stop ruling, `memory/builds/dShippedRelease/prompts/2026-11-01-prompt-DEPL-dShippedRelease-1-owner-stop-chain.md`); no scope, design or criterion moved.
- rev-4 · 2026-12-04 · §2 S10 · §4 Inventory · §6 AC10 · §7 · §8 F5 · the ask for a lock exemption is withdrawn and S10 has the region scope write no lock row, observed by AC10; §8 F8's ask stands, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 8.
- rev-5 · 2026-12-26 · §1, §2 opening and preconditions, S2, S3 and S5 to S9, §3, §4, §5, §6 AC5, AC6 and AC8, §7, §8 F9, §10 · re-grounded on HEAD `04fefcde5c`: the renderer table, the scopes, the render leg and the region factory are landed, its writer being `set_region`, the order helper is `derive_needs_order` and the schema reader unit 10's `read_schema_file`, `check_renderers` reds a row outside the instruction population, so a `region` row is graded apart (F9), the policy kit's argv holds `{preset}` and the agent-cap entry adopts by `via`, so the table renders both, the pin reads 17, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-6 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-30 · §1, §2 Landed and S1 to S7, §3's edge to unit 78, §4 The table and The flow, §5 security and perf, §6 AC6, §7, §8 F9 · the built unit's deviation records folded, each checked against the pass commit `fc094af64f`: 2026-10-30-build-DEPL-dShippedRelease-9-deviation-91 (the ports and the emitted `up —` line stay open under an ask, which §3 and §8 F8 state already), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1276 (the pin falls from the value unit 10 left, over a larger population, and the two exempt rows stay), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1277 (`build_runbook_region` refuses a marker anywhere in the body), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1278 (`region` belongs to the runbook's renderer alone), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1279 (the write keeps the file's bytes and the marker's line ending, and the check leaves a carriage return aside), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1280 (the heading's sentence says where the review harness lands), 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1281 (the arm for a lower pin is deleted) and 2026-12-30-build-DEPL-dShippedRelease-9-deviation-1282 (the leg the plants run under); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-9-fold. No status and no criterion's label or number moved.

## 10. Reuse audit

The seams extended are the scope flags of `tools/playbook/render_playbook.py#main`, `#set_region` and
`#read_region` there, `read_kit_rows` and `read_schema_file` (DEPL-dShippedRelease-10 S6, S1), and the
ratchet of `tools/govkit/check_runbook_parity.py`, its `ANCHOR` and `PROBLEM_PIN`. They are the rows of the
scout's record, `2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md`, and each holds at `04fefcde5c`.
The one renderer there taking a region inside a hand-written file is the `messages` scope, over harness
scripts and its own templates, so for descriptor rows rendered into a document no existing seam fits.

Where records and source disagree: the gap register says 163 KB, and the file is 173,022 bytes, PINNED at
`04fefcde5c`. The scout counts 12 anchors over 30 entries, and that tree holds 14 over 31. The scout's fork F4 assumed the order stayed in an
expansion; DEPL-dShippedRelease-10 S6 settles that.

Recall terms used: `python tools/memory-recall/query.py "how is the install runbook derived from kit descriptors and how is a hand edit to a rendered section refused" --terms "runbook render parity kit descriptors operator order install update region WIRE-INTO-PROJECT govkit anchor"`, and `python tools/memory-recall/query.py "what closes the runbook half of gap-deploy-08 and what stays stated only" --terms "gap-deploy-08 isolate ports up line stated only runbook narrative parity allocator checker"`
