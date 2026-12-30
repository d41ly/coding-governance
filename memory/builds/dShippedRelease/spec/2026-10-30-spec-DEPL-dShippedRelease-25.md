# DEPL-dShippedRelease-25 — the receipt's schema 5: `release`, `source_remote` and the step that raises it

**Status:** CLOSED · rev-8 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 18 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0435@e8f82801 whole
**Carries:** node:record-kind.receipt
**Carries:** node:policy-key.install.from
**Carries:** node:policy-key.install.steps

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-25-deviation-251.md](../build/2026-10-30-build-DEPL-dShippedRelease-25-deviation-251.md) | deviation | — |
| [2026-10-30-build-DEPL-dShippedRelease-25-deviation-252.md](../build/2026-10-30-build-DEPL-dShippedRelease-25-deviation-252.md) | deviation | — |
| [2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md](../build/2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md) | research | DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-25-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1094.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1094.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1095.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1095.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1096.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1096.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1097.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1097.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1098.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1098.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1099.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1099.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-25-deviation-1100.md](../build/2026-12-29-build-DEPL-dShippedRelease-25-deviation-1100.md) | deviation | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-28-prompt-DEPL-dShippedRelease-25-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-25-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-25-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-25-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-25-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-25-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-25-fix-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-25-fix-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-25-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-25-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

A receipt records gov's source as a local path, so an adopter cannot say where its install came from or how
far behind it sits. Schema 5 records the tag and gov's remote beside dSafePassage's `steps`, gains the
supersession fields, and ships as an upgrade step whose down restores schema 4, closing `gap-deploy-12`.

## 2. Scope (IN)

**Build-run preconditions.** Landed at `04fefcde5c`, in `tools/govkit/upgrade_steps.py` but where named: schema 4,
`steps`, `read_step_states` and the rule that only a step raises a receipt (TOOL-dSafePassage-3, its
`tools/govkit/govkit.py#derive_receipt_schema`); `steps.toml` and the step reader (TOOL-dSafePassage-1);
`run_step_isolated` and `derive_step_mode` (TOOL-dSafePassage-7); `tools/govkit/shims.py#read_shim_rows`
(TOOL-dSafePassage-6); and gov's source-mode receipt (TOOL-dSafePassage-8), written by
`tools/govkit/govkit.py#_cmd_update` and checked by `#check_gov_first`, which S14 extends. The floor's reader,
`tools/lib/python_floor.py#read_floor`, is landed there too. Specced and unbuilt, ordered before this unit:
`read_release_tags` (DEPL-dShippedRelease-3).

- **S1** — The constant. `tools/govkit/govkit.py#RECEIPT_SCHEMA`, 4 at HEAD `04fefcde5c`, becomes
  `RECEIPT_SCHEMA = 5`, its comment saying readers accept 1 to 5 and that schema 5 is reached by the step `govkit/receipt-schema-5` or by a fresh `apply` or
  `adopt`. `update`'s re-stamp stays `max(<the receipt's schema>, 3)`. The integrity message
  TOOL-dSafePassage-3 S4 already spells 3, so the comment is the one sentence left of "its messages and the
  constant's comment updated". Each arm of `tools/govkit/selftest.py` and `tools/govkit/upgrade_steps.py` that
  pins 4 for a first install or a fresh source receipt reads the constant instead. Observed by AC1, AC2.
- **S2** — The fields, seven, written by `derive_receipt_fields(root, target, prior, came_from)`, `came_from`
  being S3's answer, at both envelope writers, `tools/govkit/govkit.py#_cmd_apply` and `#_cmd_adopt`, where
  `derive_receipt_schema` answers 5 or above, and by `update` on a receipt at schema 5 or above. A re-run over a schema-4 receipt carries schema 4,
  so it writes schema 4's shape, `gov_source` in it, and only the step moves it. The new keys go ahead of
  `steps`, which stays the receipt's last key:

  | Field | Holds |
  |---|---|
  | `release` | the tag this install came from, or `null` |
  | `install_from` | `release-tag`, `any-commit` or `source`, the marker S6 grades |
  | `source_remote` | gov's remote, S4, or `null` |
  | `superseded` | one `{id, successor}` per claim carried through a succession row, kept by every later run |
  | `deprecations` | one `{id, from, to}` per open `[[shim]]` row whose `from` this receipt lists |
  | `prior_commit` | the `gov_commit` the last `update` that moved it moved from, `null` on a fresh install |
  | `python_floor` | the `<major>.<minor>` text of `tools/lib/python-floor.txt`, or `null` with a printed reason where it does not read |

  A carry is recorded where the claims move, on a receipt already at schema 5, so a killed run keeps it and a run
  that raises a receipt to schema 5 leaves its own out. A run that does not move `gov_commit` keeps
  `prior_commit`. `read_floor_text(root)` reads the floor through `tools/lib/python_floor.py#read_floor`, not
  the playbook kit's wrapper of it, whose module loads the whole layer checker.

  `steps` stays dSafePassage's. `install_from` and `python_floor` are two fields the clause's list lacks: S6
  needs the first, and cl-dClosedLoop-0436 says the floor is recorded in the receipt, so both join here,
  deviation 251, superseded by 252, which keeps both. Observed by AC1, AC3.
- **S3** — `install.from`, default `install.from: release-tag`, answered by
  `derive_install_source(root, target, commit)`. `apply`, `adopt --write` and `update --write` each ask it before
  their first write, whatever schema the receipt is at, source mode (S9) aside, so a refusal leaves nothing
  written, and `derive_receipt_fields` takes its answer and refuses nothing. A tag at the installed commit is
  `read_release_tags`' row, and it gives `release` and `install_from = "release-tag"` under either value. While no
  `gov/v*` tag exists the answer is `any-commit`, and it prints `install.from — no release cut yet`, so the first
  release is not a precondition of every install (§8 F2). The policy is read only where a tag exists and none is
  at the commit, by a literal `read_policy_value("install.from", target, rev="HEAD")`, whose first element is the
  value, so a gov with no release and no policy kit beside it installs. A target with no commit holds no policy
  and reads the catalogue's default, printed (§8 F8); any other refused read refuses the run. There, `any-commit`
  gives `release: null`, `install_from = "any-commit"`, and `release-tag` refuses, naming the newest tag. A
  rollback is never refused, or a target could not leave a release: it reads no policy and records the tag at the
  commit it returns to, else `any-commit`. Observed by AC4.
- **S4** — `source_remote`, `derive_public_remote(root)`: the remote the ladder resolves
  (`tools/govkit/govkit.py#resolve_remote`), `GOV_REMOTE` set aside for the read as
  `#resolve_measurer_currency` there sets it aside, since it names the target's remote, read by
  `git remote get-url`, kept only as `https://` or `ssh://` or
  scp-shaped. `tools/govkit/upgrade_steps.py#test_credential_bearing` decides whether it bears a credential, and
  the whole userinfo goes with one, so a bare token in an `https` address goes too. A filesystem path, no remote,
  or an address that still reads as bearing a credential writes `null` and prints why, naming no
  value. It is a value that ships into an adopter's tree, so no credential may survive it. Observed by AC5.
- **S5** — `gov_source` leaves the receipt. Both envelope writers stop writing the key at schema 5 or above,
  `source_remote` standing in its place. `deploy.toml`'s same-named key, which `tools/govkit/govkit.py#cmd_intake`
  writes and the token table of `tools/lib/render-doc.sh` and its copies reads, is a different fact and stays. `run_fresh_target` compares
  `gov_commit` with the snapshot's HEAD in place of its path compare, since the commit is what proves which
  checkout installed the target. Observed by AC6.
  **Readers:** by name: `tools/govkit/govkit.py`, `tools/policy/check_policy.py`,
  `tools/check-install-prefix.test.sh`, `tools/govkit/fixtures/make_adopter_receipt.py`,
  `tools/govkit/fixtures/adopter-ic-2cff5855.receipt.json`, `tools/govkit/selftest.py`, whose envelope arm
  lists the key among those a later verb reads and loses it · by value:
  `run_fresh_target` in `tools/policy/check_policy.py`, which compares it with the snapshot root, the one
  value reader; the fixtures hold older receipts, and an older receipt keeps the key.
- **S6** — Receipt integrity. `check_release_field(receipt)` in the new `tools/run-gates/receipt_fields.py`
  returns the reason a schema-5 receipt fails: `install_from` outside the three, `release-tag` with no
  `release`, `release` set with any other value, or a `source_remote` that is a path or holds a password.
  `tools/run-gates/check-receipt.py` runs it and prints `FAIL`, exit 1, and `govkit check` counts it a
  problem. Below schema 5 it prints that the arm did not grade, never a pass. Observed by AC7.
- **S7** — The one reader. `read_receipt_release(receipt)` in `receipt_fields.py` returns
  `(release, source_remote, install_from)`, `(None, None, "any-commit")` below schema 5. `kits.currency`
  reads it, `kits.adopters` through `resolve_tool_path`, and `tools/run-gates/check_currency.py` beside it
  in the same kit. Observed by AC8.
- **S8** — The step `govkit/receipt-schema-5`, a row of `tools/govkit/steps.toml`, `needs-target = false`,
  `surfaces = []`, `resume = "atomic"`, program `tools/govkit/steps/receipt_schema_5.py`, on the pattern of its
  sibling `tools/govkit/steps/receipt_schema_4.py`, with no before-image (§8 F7). Its up takes a schema-4 receipt
  to schema 5 in one `write_atomic`, the fields of §4 "The
  step"; its witness exits 0 at schema 5 or above with `install_from` valid; its down takes the seven fields out,
  puts `gov_source` back in its place, the path of the gov checkout running it or `.` on a source receipt, and
  writes schema 4, byte-identical to the up's input where that checkout wrote it, exiting 1 while `steps` holds
  an `applied` row after its own. A receipt below schema 4 reaches it through the walk, after
  `govkit/receipt-schema-4`. The walk must hand these keys on: `tools/govkit/upgrade_steps.py#run_step_reread`
  re-reads `schema` and `steps` alone after a spawn, and the walk's next record writes its own copy over the
  file, so what the up wrote would be lost. It re-reads `STEP_RECEIPT_KEYS` instead, those two, S2's seven and
  `gov_source`, a key gone from disk dropped and `steps` kept last.
  The row can be walked because `tools/govkit/upgrade_steps.py#read_steps` gives an entry marked
  `installable = false`, `govkit` and `lib` among them, no step id (the ask DEPL-dShippedRelease-166): its steps
  stay in `steps.toml` with no entry, and every target owes them. A step row in such an entry's own descriptor, a
  `needs-kit` naming it and a kit retired to it are each refused by name.
  `python receipt_schema_5.py --fixture --case <name>` builds a scratch gov and target for this unit's other
  cases, each planted input its own case. Observed by AC9, AC10, AC16.
  **Readers:** by name: `run_step_walk` and `run_reverse_walk`, the callers of `run_step_reread` · by value:
  the walk, rollback and update fixtures of `tools/govkit/upgrade_steps.py`, whose steps write none of the added
  keys, and `tools/govkit/upgrade_walk.py`, which walks release-0 through every step and back.
- **S9** — A source receipt. In source mode (TOOL-dSafePassage-8) the receipt writes
  `install_from = "source"`, `release: null` and `source_remote: "."`, and `gov_source` leaves it too. So
  gov's own receipt reads "source, 0 behind" without a key every other receipt has lost (§8 F4). Observed by
  AC11.
- **S10** — `install.steps`, read by a literal `read_policy_value("install.steps", target, rev="HEAD")` in
  `derive_step_modes(rows, target)` in `tools/govkit/upgrade_steps.py`. A row whose `derive_step_mode` is
  `attended` stays `attended` under every value, the owner's NP-22. Otherwise `offer` runs it unattended,
  and `attended` holds it for the adopter's own run. `kits.offer` reads this answer; the step's spawn stays
  `run_step_isolated`, the ninth kind's one site, and its `OFFER_MODE` row is DEPL-dShippedRelease-16's.
  Observed by AC12.
- **S11** — The readers by value, §4 "Inventory": each row disposed in this unit, re-derived at the build
  run's base by `git grep -n -E "RECEIPT_SCHEMA|get\(.schema.[,)]" -- tools/govkit tools/run-gates tools/policy skills .githooks`,
  the kits that read a receipt, since a record-kind row, a work order and a harness file hold a `schema` of
  their own under the other kits. `tools/govkit/matrix.py#build_role_pair` takes this unit's fields out of a receipt it forces below schema 5, as it
  does for `steps`. Observed by AC13.
- **S12** — The keys. The rows `install.from` and `install.steps` of `tools/policy/catalogue.toml` gain
  `summary` and `usage`, each name drained from `tools/policy/unsummarised-keys.txt` by
  `policy.py lists --write`, no second row added, allowed values and defaults verbatim. `help/reference/policy.md`
  re-renders with each key's anchor, so both `policy:` rows leave `memory/project/docs-undocumented.txt`, which
  `tools/govkit/docs_leg.py` reds while they stay. Observed by AC14.
- **S13** — `help/upgrade-steps.md` gains the receipt's schema-5 fields and what `install.from` does before
  a first release. NOT OBSERVED by a criterion: prose, read by the memory hygiene leg at the close.
- **S14** — Gov's own source receipt at schema 5 (§8 F4). The source-mode receipt dict of
  `tools/govkit/govkit.py#_cmd_update`, rebuilt on every run, writes S9's three values, `install_from =
  "source"`, `release: null` and `source_remote: "."`, and no `gov_source`, once the schema
  `derive_receipt_schema` carries is 5 or above, so a later run keeps what the step wrote. S8's up,
  over a receipt whose `mode` is `source`, writes the same three and never `derive_public_remote`'s
  answer, so its witness, which `check_gov_first` re-runs on gov's tree after the walk, holds there.
  Observed by AC15.

## 3. Non-goals (OUT)

- No `kits.currency` and no adopter register: DEPL-dShippedRelease-7 reads this reader, and reads `steps`
  pending and shim calls itself. Shim calls reach gov's reading as `unread`, deviation 252.
- No mode and no `OFFER_MODE` row: DEPL-dShippedRelease-16's.
- No tag: DEPL-dShippedRelease-3's.
- No per-kit floor: one declaration, `tools/lib/python-floor.txt`.
- No change to `deploy.toml`, whose `gov_source` is answered at `intake` and read by the renderers.
- No rewrite of an old receipt fixture: a receipt below schema 5 keeps what it has, which is what they test.
- No new policy key: the marker `install_from` is a receipt field, since an adopter's check reads no policy.

### Edges

- **consumes-from** `DEPL-dShippedRelease-3` — `read_release_tags`, the tag a release-tag install names
- **consumes-from** `DEPL-dShippedRelease-10` — the value of its `read_python_floor`, which `python_floor` records from the `read_floor` that reader wraps
- **hands-off** `DEPL-dShippedRelease-7` — `read_receipt_release`, the receipt's `release`, `source_remote` and `install_from`
- **hands-off** `DEPL-dShippedRelease-16` — `install.steps`, which says which pending steps its mode runs
- **hands-off** `DEPL-dShippedRelease-26` — `python_floor`, the receipt's record of the floor
- **consumes-from** external — TOOL-dSafePassage-1, -2, -3, -6 and -7, each landed at `04fefcde5c`, -2's `run_step_reread` widened by S8
- **consumes-from** external — TOOL-dSafePassage-8's source mode, `tools/govkit/govkit.py#_cmd_update` and `tools/govkit/upgrade_steps.py#check_gov_first`, landed at HEAD `04fefcde5c`, which S14 extends
- **hands-off** `DEPL-dShippedRelease-61` — S3's read of `install.from`, which that unit makes a harness able to declare (review id 6)
- **hands-off** `DEPL-dShippedRelease-62` — S3's refusal, which `derive_install_source` already gives ahead of each writer's first write (review id 91)
- **hands-off** `DEPL-dShippedRelease-63` — `derive_public_remote`, whose strip already takes the whole userinfo (review id 46)
- **hands-off** `DEPL-dShippedRelease-64` — `check_release_field`, whose read that unit tightens (review id 92)
- **hands-off** `DEPL-dShippedRelease-78` — the empty tag list, which the minors batch repairs (review ids 93)
- **hands-off** `DEPL-dShippedRelease-96` — S4's strip, which the predicate already decides on every scheme (review id 22)
- **hands-off** `DEPL-dShippedRelease-97` — S6's password test, which that unit's block keeps whole (review id 33)
- **hands-off** `DEPL-dShippedRelease-99` — S4's `null` path, which a credential that survives the strip already reaches (review id 93)
- **hands-off** `DEPL-dShippedRelease-104` — S2's two envelope writers, which that unit's enumeration reads (review id 94)
- **hands-off** `DEPL-dShippedRelease-121` — the `--fixture` cases, whose child this unit states (round-3 id 39)
- **hands-off** `DEPL-dShippedRelease-138` — the text and code the batch repairs (round-4 ids 9, 44)

## 4. Design

### Evidence

- `RECEIPT_SCHEMA = 4` in `tools/govkit/govkit.py`; both envelopes write `gov_source: str(root)`, and
  `#derive_receipt_schema` there keeps a prior receipt's schema, so only a step raises one.
- `run_step_walk` records a step `applied` by writing its in-memory receipt whole
  (`tools/govkit/upgrade_steps.py#write_step_record`), so a before-image of the receipt never matches its after-hash
  again and `#write_from_before_image` refuses the down; §8 F7.
- Scout D found no reader of the receipt's `gov_source`. There is one: `run_fresh_target` of
  `tools/policy/check_policy.py` reads it and reds on a mismatch (TOOL-dGroundRules-34 S29). Without S5's
  change the policy kit's fresh-install fixture reds on this unit's first commit.
- `check-receipt.py` reads no policy (`tools/run-gates/check-receipt.py#read_receipt`, `#main`), and no `gov/*`
  tag exists, only three `archive/*`, so a "release-tag receipt" needs a marker the receipt itself carries:
  `install_from`.
- TOOL-dSafePassage-3 S7 reads every reader that lists `files`, `kits` or `gov_commit`, and none compares
  the key set, so an added key reaches none of them.
- This repository's `origin` is an `https://` URL with no userinfo (`git remote -v`, 2026-10-30, PINNED). A
  remote naming a token is the class S4 exists for.

### The step

| Field | Up writes |
|---|---|
| `release` | the `read_release_tags` tag at `gov_commit`, else `null` |
| `install_from` | `release-tag` where a tag was found, else `any-commit` |
| `source_remote` | `derive_public_remote` at gov's checkout |
| `superseded`, `deprecations` | `[]`, since no record of an earlier carry exists |
| `prior_commit` | `null` |
| `python_floor` | `read_floor_text` at gov's checkout |

The up runs from gov's checkout, the step row's contract, so `{gov}` answers the tags and the remote, and
the receipt alone is written. `gov_source` leaves in the same write. The receipt's serialization is govkit's
`json.dumps(receipt, indent=2) + "\n"`. With no release cut, every commit-vintage receipt reads
`any-commit`, so `kits.currency` counts tags dated after the install, which is `any-commit`'s definition.
The up reads `gov_commit` as the receipt holds it, the base an `update` moves from; the same run's stamp then
writes S2's fields for the commit it moved to, `superseded` staying as the up left it.

### Inventory

Minted: `derive_receipt_fields`, `derive_install_source`, `derive_public_remote`, `read_floor_text`,
`derive_superseded`, `read_deprecations`
(`tools/govkit/govkit.py`); `read_receipt_release`, `check_release_field`
(`tools/run-gates/receipt_fields.py`); `derive_step_modes` (`tools/govkit/upgrade_steps.py`); `cmd_up`,
`cmd_down`, `cmd_witness`, `main` (`receipt_schema_5.py`); the constant `STEP_RECEIPT_KEYS`
(`tools/govkit/upgrade_steps.py`); the step id `govkit/receipt-schema-5`; the
receipt keys of S2; the fixture cases `gov-first` (S14) and `walk-fields` (S8) of `receipt_schema_5.py`. Each `py.function`, OK from
`lexicon.py --suggest` or put to it in the build pass. `tools/run-gates/kit.toml` is unchanged, since its
whole-directory rule ships `receipt_fields.py`.

The receipt's readers by value, at `04fefcde5c`:

| Reader | What it does with the value | Disposition |
|---|---|---|
| `tools/govkit/govkit.py#RECEIPT_SCHEMA` | the constant | 5, comment re-worded (S1) |
| `#_cmd_apply`, `#_cmd_adopt` there | write `schema` and `gov_source`, print the schema | S2, S5 |
| `#derive_receipt_schema` | a first install's schema, and a prior's kept from 4 up | unchanged, its docstring naming both steps |
| `#_cmd_update`, the source-mode dict | writes `RECEIPT_SCHEMA` or the prior's, and `gov_source: "."` | S14 |
| `#_cmd_update`, its load, its `gov_oid` back-fill below 3, its printed lines | read `schema` | unchanged |
| `#_cmd_update`, the re-stamp | `max(<schema>, 3)`, or the downs' schema under `--rollback` | unchanged (TOOL-dSafePassage-3) |
| `tools/govkit/upgrade_steps.py#read_step_states`, `#test_steps_recordable`, `#set_step_state` | test 4 or above | unchanged |
| the walk, update and rollback fixtures of `tools/govkit/upgrade_steps.py` | assert 3 or 4 after a walk | an arm whose receipt a first install wrote reads the constant (S1); the rest unchanged |
| `tools/govkit/steps/receipt_schema_4.py` | a landed step's program, frozen; its witness holds from 4 up | unchanged |
| `tools/govkit/upgrade_walk.py` | prints the pin's schema, asserts 3 at a kill before the first step, and reads each step alone over a copy of release-0, at schema 3 | `check_step_isolation` runs the up of `govkit/receipt-schema-4` over the copy it hands to this step, whose up refuses schema 3; the rest unchanged |
| `tools/govkit/matrix.py#build_role_pair` | forces a schema | S11 |
| `tools/run-gates/check-receipt.py` | writes a schema-3 fixture, prints the value | unchanged; S6 adds an arm |
| `tools/policy/check_policy.py#run_fresh_target` | compares `gov_source` | S5 |
| the window-edge case of `tools/policy/check_policy.py` | writes a schema-4 source receipt | unchanged |
| `tools/govkit/census.py`, `tools/govkit/census.test.sh` | read `gov_commit` | unchanged |
| `tools/check-install-prefix.test.sh` | writes schema-2 and schema-3 fixtures | unchanged |
| `tools/govkit/fixtures/make_adopter_receipt.py` | writes a schema-3 fixture | unchanged |
| the schema assertions of `tools/govkit/selftest.py` | write fixtures, and assert a first install's schema, its last key and the adopt envelope's keys | S1's pins read the constant, S2's keys join the envelope arm and `gov_source` leaves it; the fixtures are unchanged |

### Migration

The step of S8. An adopter on schema 3 walks `govkit/receipt-schema-4`, then this step. A receipt whose walk
stops between them reads schema 4 and every reader of S7 answers `any-commit`.

### Rollout

Live at landing. From the first tag on, `apply`, `adopt --write` and `update --write` refuse an untagged commit
under `release-tag`.

### Files touched (estimate)

- `tools/govkit/govkit.py`, `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`,
  `tools/govkit/matrix.py`, `tools/govkit/selftest.py`, `tools/govkit/usage.toml`
- `tools/govkit/steps.toml`, `tools/govkit/steps/receipt_schema_5.py` (new)
- `tools/run-gates/receipt_fields.py` (new), `tools/run-gates/check-receipt.py`, `tools/run-gates/README.md`
- `tools/policy/check_policy.py`, `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`
- `help/upgrade-steps.md`, `help/deploy.md`, `help/reference/policy.md`, `memory/project/docs-undocumented.txt`,
  `memory/project/landed-steps.txt`, `memory/map/generated/symbols.json`

### Alternatives rejected

- **`release-tag` refusing every install while no tag exists.** Tested by S3's first case: no `gov/v*` tag
  exists at this base, so the default would refuse every `apply` and every fixture that runs one until the
  first cut, and the first cut needs a landing record first.
- **`gov_source` kept beside `source_remote`.** The clause says "in place of", and two fields for one fact
  is `[one-fact]`. The test is a remote and a local path disagreeing in one receipt, which only the second
  reader could notice.
- **A policy read in `check-receipt.py`.** It ships with no policy reader and runs at an adopter's bar, and
  a receipt's own marker is true at install even if the key moves later.
- **The reader inline in `tools/lib/`.** It has one kit's two readers and gov's one, so `resolve_tool_path`
  serves it, and a third consumer in another shipped kit is where it would move.

## 5. Production-readiness checklist

- security: `derive_public_remote` runs at the write boundary, and S6 grades the field again at the read, so
  a credential in a URL neither lands nor passes.
- perf / scale: one `git remote get-url` and one tag list per write.
- error / empty / loading states: no remote, a path remote, an address whose credential could not be
  taken out and a floor that does not read each write `null` with a printed line; a
  below-schema receipt prints that the arm did not grade.
- observability: `receipt:` line of `check-receipt.py`, and `install.from —` lines.
- risks: a tag-less gov installs `any-commit`, so `kits.currency` counts by date until the first cut;
  `release-tag` then starts refusing untagged installs, which is the key's stated meaning and is a change an
  operator notices on the next `apply`, `adopt --write` or `update --write`.
- testing: a scratch gov with and without a tag, each value planted.
- migration: S8, its up and down each observed, TOOL-dSafePassage-1's frozen-row rule applying once landed. A
  rollback run from another gov checkout than the one that installed names that checkout in `gov_source`.
- user docs: S13.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/govkit.py apply --target <scratch>` runs from a fixture gov, the
  receipt reads `schema` 5 and holds all seven fields of S2 and no `gov_source`.
  Red when: a field is missing, or `gov_source` is still written.
- **AC2** — When a schema-4 receipt runs through `update` with no step applied, it stays at schema 4, and
  the constant's comment names `govkit/receipt-schema-5`.
  Red when: the re-stamp raises a receipt past what a step did.
- **AC3** — When `python receipt_schema_5.py --fixture --case update-fields` updates a schema-5 receipt from
  commit A to B through a planted `[[retired]]` row and an open `[[shim]]` row, `prior_commit` reads A,
  `superseded` names the row, and `deprecations` names the shim.
  Red when: `prior_commit` is the new commit, or either list stays empty.
- **AC4** — When `--case install-from` runs with a planted `.governance/policy.toml` reading
  `install.from = "release-tag"`: at a tagged commit the receipt holds `release`; at an untagged commit with
  a tag elsewhere `apply` exits 2 naming that tag; with no tag at all it writes `any-commit` and prints
  `no release cut yet`. With `install.from = "any-commit"` an untagged commit writes `release: null`.
  Red when: an untagged install under `release-tag` lands with a tag to name, or the default refuses before
  any release exists.
- **AC5** — When `python -c` calls `derive_public_remote` over a remote
  `https://user:tok@example.invalid/g`, the value holds no `tok`; over a filesystem path and over no remote
  it returns `None` and prints the line.
  Red when: a password survives, or a local path is recorded.
- **AC6** — When `python check_policy.py --fixture adopter-fresh-target` runs, the case passes on `gov_commit`
  equal to the snapshot's HEAD, and fails on a planted different commit;
  `grep -n gov_source tools/lib/render-doc.sh` still prints the `{{SPEC_TOKEN_CHECKER}}` line.
  Red when: the deploy file's key is removed with the receipt's.
- **AC7** — When `python tools/run-gates/check-receipt.py <scratch>` reads a planted receipt
  `install_from = "release-tag"` with no `release`, it prints `FAIL` and exits 1; with the tag restored it
  exits 0; a schema-3 receipt prints that the arm did not grade; a `source_remote` holding a path exits 1.
  Red when: the planted release-tag receipt passes.
- **AC8** — When `python -c` calls `read_receipt_release` over a schema-5 receipt and a schema-3 one, it
  returns the three values and `(None, None, 'any-commit')`.
  Red when: a below-schema receipt raises, or reads a release it does not hold.
- **AC9** — When `python receipt_schema_5.py up <scratch>` then `witness <scratch>` run on a schema-4
  receipt, the witness exits 0 at schema 5, a second `up` changes no byte, and `gov_source` is gone.
  Red when: `up` is not idempotent, or the witness passes at schema 4.
- **AC10** — When `python receipt_schema_5.py down <scratch>` runs after AC9 from the checkout that wrote the
  receipt, the receipt equals its schema-4 bytes under `cmp`; with a later step's `applied` row planted it exits 1.
  Red when: the down leaves schema 5's fields, or discards a later step.
- **AC11** — When `--case source-receipt` writes gov's source-mode receipt, `install_from` reads `source`,
  `source_remote` reads `.`, and `check_release_field` passes it.
  Red when: a source receipt reads `release-tag`, or reds at integrity.
- **AC12** — When `--case step-modes` runs `derive_step_modes` over a `needs-target` row and a plain row,
  under `install.steps = "offer"` the plain row is `offer` and under `install.steps = "attended"` it is
  `attended`; the `needs-target` row is `attended` under both.
  Red when: a step needing target code runs unattended.
- **AC13** — When S11's `git grep` runs, each line of it that reads an install receipt
  is in §4's table, and `python receipt_schema_5.py --fixture --case role-pair` shows a receipt
  `build_role_pair` forces to schema 4 holding no `release` key.
  Red when: a reader of the value goes undisposed.
- **AC14** — When `python policy.py get install.from` and `python policy.py get install.steps` run with no
  file value they print `release-tag` and `offer`, and
  `grep -c -E 'install.(from|steps)' tools/policy/unsummarised-keys.txt` prints 0, the reader-coverage arm
  counting both literal calls.
  Red when: a row has no `summary`, or no literal reader.
- **AC15** — When `python receipt_schema_5.py --fixture --case gov-first` runs source-mode
  `govkit.py update --write` over a scratch gov whose own receipt is a schema-4 source receipt, the walk
  applies `govkit/receipt-schema-5`, no `gov first:` line is printed, and the receipt reads schema 5,
  `install_from` `source`, `source_remote` `.` and no `gov_source`; a second `update --write` leaves the
  receipt's bytes unchanged.
  Red when: gov's own receipt reads `release-tag` or a remote URL, loses the fields on the next run, or the
  gov-first check names the step.
- **AC16** — When `python receipt_schema_5.py --fixture --case walk-fields` runs `govkit.py update --write` over
  a scratch adopter at schema 4, the walk applies the step and the receipt on disk after the run holds S2's seven
  fields, no `gov_source`, and `steps` as its last key; `update --rollback --write` to the commit before the
  step's row then leaves schema 4, `gov_source` back and none of the seven.
  Red when: the walk's record writes the fields away, or the rollback stops at the step's down.

## 7. Gates

`policy fixtures` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `recall floor` · `receipt sync (installed files match the receipt)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 AC4 AC5 AC11 AC12 · scratch gov and target, its failing case an untagged install under `release-tag` with a tag elsewhere · none
New arm: tools/run-gates/check-receipt.py · covers AC7 AC8 · `--selftest`, a planted release-tag receipt with no `release` · none
New arm: tools/govkit/steps/receipt_schema_5.py · covers AC9 AC10 · a fixture schema-4 receipt, its failing case a down that leaves `release` · none
New arm: tools/govkit/steps/receipt_schema_5.py · covers AC16 · `--case walk-fields`, its failing case a `run_step_reread` that re-reads `schema` and `steps` alone · none
New arm: tools/govkit/steps/receipt_schema_5.py · covers AC15 · `--case gov-first`, its failing case the up writing `derive_public_remote`'s answer over a source receipt · none

## 8. Open questions

- **F1 — A "release-tag receipt" has no marker.** The clause names no field for `install.from`, and
  `check-receipt.py` reads no policy. Options: (a) a new field `install_from`; (b) read the policy at the
  check; (c) infer it from `release`, which makes the red unreachable. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3, the only option leaving the clause's red observable. widens: none · relaxes: none
- **F2 — What `release-tag` does while no tag exists.** Options: (a) write `any-commit` and say so; (b)
  refuse every install until the first cut; (c) a placeholder tag. (b) fails every fresh install, and (c) is
  a tag no cut made. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, scout D fork 4.
  widens: none · relaxes: none
- **F3 — The floor has no field in the clause's list.** Scout C disagreement 11. Options: (a) `python_floor`
  in schema 5; (b) a sixth schema for it. cl-dClosedLoop-0436 requires the record, and
  DEPL-dShippedRelease-26 reads it. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3; the departure is
  deviation 251. widens: none · relaxes: none
- **F4 — What a source receipt's `source_remote` holds.** TOOL-dSafePassage-8 writes `gov_source: "."`.
  Options: (a) `"."`, the source is here; (b) the remote URL, which reads as an install of itself. RESOLVED
  (agent, 2026-10-30, delegated): (a), rung 3. The ask for dSafePassage is withdrawn, and this unit builds
  the deliverable as S14: at HEAD `418a4dfed` the source-mode dict of `tools/govkit/govkit.py#_cmd_update`
  writes `gov_source: "."`, `RECEIPT_SCHEMA` is 4, and no file under `tools/` names `source_remote` or
  `install_from`. The accept line's `upgrade_steps.py gov-first` names no verb at HEAD: the gov-first check is
  `tools/govkit/upgrade_steps.py#check_gov_first`, which source-mode `update` runs, so AC15 observes it there.
  The build run closes the filed ask row DEPL-dShippedRelease-48 when this unit lands.
  widens: none · relaxes: none
- **F5 — `kits.currency` and the register "reading … shim calls".** The journal lies under the git
  directory, so a remote read never sees it (scout D disagreement 4). Options: (a) the adopter's own reading
  counts it, and gov's reads `unread`; (b) commit the journal. (b) was rejected by TOOL-dSafePassage-6 §8
  and would dirty every tree. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, DEPL-dShippedRelease-7
  S6 builds it; the departure is deviation 252. widens: none · relaxes: none
- **F6 — A `source_remote` with a credential.** Options: (a) take the credential out at the write, S4, and grade
  the field at the read; (b) refuse the install. (b) stops an operator whose remote URL embeds a token from
  installing at all. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F7 — What does the down restore the receipt from?** S8 named TOOL-dSafePassage-1's before-image, and at
  `04fefcde5c` the walk rewrites the receipt after every step to record its row, so the image's after-hash never
  matches and the down would refuse every time. Options: (a) no image: the down undoes the up's own edit, as
  `receipt_schema_4.py` does, `gov_source` being the running checkout's path; (b) an image rule of its own for the
  receipt; (c) the leaving value kept in a side file under `.governance/`. (b) changes a guard every other step
  rests on, and (c) adds a file for a value no reader is left to use. RESOLVED (agent, 2026-12-26, delegated):
  (a), rung 3, the landed sibling's pattern, AC10 standing. widens: none · relaxes: none
- **F8 — What `install.from` reads in a target with no commit.** The reader takes a committed revision and
  refuses a repository holding none, which would refuse a first install into a new repository. Options: (a) the
  catalogue default, printed, and the target's `HEAD` otherwise, as `resolve_skill_home` of
  `tools/govkit/upgrade_steps.py` reads its key; (b) refuse. RESOLVED (agent, 2026-12-26, delegated): (a), rung
  3, the read the deployer already makes of a target. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, the spec run.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 61, 62, 63, 64, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 96, 97, 99, 104); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 121); no scope, design or criterion moved.
- rev-5 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 138); no scope, design or criterion moved.
- rev-6 · 2026-12-04 · §2, §3, §4, §6, §7, §8 · F4's ask withdrawn, and S14, AC15, the `gov-first` case and its arm added, so this unit writes gov's own source receipt at schema 5 and keeps `check_gov_first` green over it, the preconditions and Edges re-cite TOOL-dSafePassage-8 to the landed `_cmd_update`, and S1 re-cites `RECEIPT_SCHEMA` to its value 4 at HEAD, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-21-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 14.
- rev-7 · 2026-12-26 · §2 preconditions, S1 to S5, S8, S10 to S12, §3, §4, §5, §6 AC6, AC10, AC13 and new AC16, §7, §8 F7 and F8, §10 · re-grounded on HEAD `04fefcde5c`: schema 4, its step and the walk are landed, the walk rewrites the receipt after each step, so the down takes no before-image (F7) and `run_step_reread` hands S2's keys on, a schema-4 receipt keeps its shape until the step, `install.from` reads the target's HEAD (F8), the reader table is re-derived by symbol over the kits that read a receipt, the documented keys leave the docs ledger, the leg line gains `recall floor`, and line citations and the retired reuse lookup give way to names and the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-8 · 2026-12-29 · §2 preconditions, S2, S3, S4 and S8, §3 Edges, §4 The step, Inventory, Rollout and Files touched, §5, §8 F6, §10 · the built unit's deviation records folded, each checked against the pass commit `bb7da1b35c`: 2026-10-30-build-DEPL-dShippedRelease-25-deviation-251 and 2026-10-30-build-DEPL-dShippedRelease-25-deviation-252 (written with the spec, which already states both; S2 gains the supersession), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1094 (S8), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1095 (preconditions, S2, Edges, The step, §5, §10), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1096 (S2, S3, Edges, Inventory, Rollout, §5), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1097 (S4, Edges, §5, F6, §10), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1098 (S2, The step), 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1099 (Inventory) and 2026-12-29-build-DEPL-dShippedRelease-25-deviation-1100 (Inventory, Files touched), by the brief 2026-12-29-prompt-DEPL-dShippedRelease-25-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seams extended: `tools/govkit/govkit.py#RECEIPT_SCHEMA` and its two writers `#_cmd_apply` and `#_cmd_adopt`,
the step pattern of `govkit/receipt-schema-4` (`tools/govkit/steps/receipt_schema_4.py`),
`tools/govkit/upgrade_steps.py#run_step_reread`, `tools/run-gates/check-receipt.py`, `#resolve_remote`,
`tools/govkit/upgrade_steps.py#test_credential_bearing` for S4 and `tools/lib/python_floor.py#read_floor` for S2. The
seams come from the scout's record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, verified at
source. It disagrees with source once: it found no reader of the receipt's `gov_source`, and
`run_fresh_target` of `tools/policy/check_policy.py` is one, §4 "Evidence". For S6's and S7's receipt fields
no existing seam fits: at `04fefcde5c` no file under `tools/` names `install_from` or `source_remote`. Its disagreements 4, 6, 7, 8 and 9 are each acted
on here, at S7, S5, S11, S1 and S6. The recall hit on DEPL-dRetiredFork-2 predates schema 4, and its schema
statement is stale.

Recall terms used: receipt schema RECEIPT_SCHEMA upgrade-step gov_source source_remote install.from
release-tag steps superseded
