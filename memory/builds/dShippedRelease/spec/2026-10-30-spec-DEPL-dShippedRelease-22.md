# DEPL-dShippedRelease-22 — the ask tracker's one-way mirror, the adapter `integrations.tracker: mirror-out` selects

**Status:** CLOSED · rev-11 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 30 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0432@e42728b4 whole
**Carries:** node:policy-key.integrations.tracker

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md](../build/2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md) | research | DEPL-dShippedRelease-3 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-15 DEPL-dShippedRelease-19 DEPL-dShippedRelease-26 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-22-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1259.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1259.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1260.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1260.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1261.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1261.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1262.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1262.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1263.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1263.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1264.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1264.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1265.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1265.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1266.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1266.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1444.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1444.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1445.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1445.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1446.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1446.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-deviation-1447.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-deviation-1447.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-fix-round1.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-fix-round1.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-22-widen-88.md](../build/2026-12-30-build-DEPL-dShippedRelease-22-widen-88.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-fix-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-fix-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-fold-2.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-fold-2.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-22-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-22-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md) | diff-review | DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-78 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |

<!-- /gen:spec-records -->

## 1. Goal

The ask backlog is the tracker, and an owner who also watches a tracker service has no way to see it
there. This unit adds the one-way mirror that `integrations.tracker: mirror-out` selects: an abstract
adapter row with a declared target, which projects every ask outward and reads nothing back. No service
is named and no external dependency arrives.

## 2. Scope (IN)

Landed at `04fefcde5c`, and called rather than built: TOOL-dWellOiledMachine-20's
`tools/runtime/points.toml`, TOOL-dWellOiledMachine-17's grant check, TOOL-dWellOiledMachine-59's
`point.cadence-items`, TOOL-dDeclaredLoop-2's `[[selects]]` rows, `gen_build_index.py --asks --json` and
`policy.py get`. Unbuilt there, and landed before this unit's pass: DEPL-dShippedRelease-15's kit and header check,
and the fill of a cadence row's argv through `tools/runtime/supervise.py#render_adapter_argv`, that unit's too.

- **S1** — The key's row. `integrations.tracker` gains `summary` and `usage` on its one row of
  `tools/policy/catalogue.toml`, its name leaves `tools/policy/unsummarised-keys.txt` by
  `policy.py lists --write`, `help/reference/policy.md` re-renders with its anchor, and its
  `policy:integrations.tracker` row leaves `memory/project/docs-undocumented.txt`, which the `docs` leg reds
  while it stays. Allowed values `none` and `mirror-out` and the default `none` stay the row's.
  Observed by AC6.
- **S2** — The reader. `derive_ask_mirror(root)` in `tools/integrations/tracker_mirror.py` runs
  `gen_build_index.py --asks --all --json --at <the sha of HEAD>`, the kit found through the inline
  `resolve_kit_dir`, so the asks and their fold come from `tools/memory-tree/backlog.py` and no journal is read.
  The asks are those of the commit the file's `sha` names, and an edit nobody committed is not among them, since
  two worktrees share the file. The index prints one object,
  `asks`, `examined` and `mode`, and each `asks` row keeps `id`, `home`,
  `status`, `sev`, `filed`, `summary`, the index's excerpt, and `pointer`, sorted by `id`. A non-zero exit, or no ask read from a
  commit holding a `BACKLOG.md`, is a dead probe and refuses. So is an answer that is not that object's shape, and
  a `mode` of `shards`, by a line of its own: that layout keeps the asks where the index does not read them, so it
  answers an empty list at exit 0. Observed by AC2 and AC4, and the last two by the first arm of §7.
- **S3** — The program. `python tracker_mirror.py sync` asks `read_policy_value("integrations.tracker", root)`, imported
  from the loop kit's `tools/loop/deploy_items.py`, as the release program reads its own keys, which answers from the
  landed revision. Under
  `none` it prints `tracker mirror — none, nothing mirrored`, writes nothing and exits 0. Under `mirror-out`
  it writes the row's declared target and prints one line with the count and the HEAD SHA. The same commit
  writes the same bytes. `python tracker_mirror.py probe` prints the target and whether the spool's SHA
  is HEAD. Both verbs read the row through `check_adapter_header`, so a target S4 does not list is refused by each,
  and `sync` under `none` reads no row. Observed by AC1, AC2, AC3 and AC5.
- **S4** — The adapter row. One `[[adapter]]` row at a new point `point.memory.ask-mirror`, whose `[[point]]` row
  with its `purpose` and `contract` this unit adds, in
  `tools/runtime/points.toml`, `name = "mirror-out"`, made by `adapters.py new`, carrying the header
  `check_adapter_header` grades: `kind = "tracker"`, `kit = "integrations"`, `anchor = "tracker_mirror.py"`,
  `run = ["{python}", "{tool}", "sync"]`,
  `grant = { service = "local", scopes = [], secret = "anonymous" }`,
  `witness-source`, `probe = ["{python}", "{tool}", "probe"]`, and `fallback = "the ask backlog"`, the `tenancy = "local"`,
  `retention = "forever"` and `region = "local"` that `tools/runtime/points.py#check_points` demands of every
  adapter row, and one field of its own, `target = "spool"`. `tracker` joins `ADAPTER_KINDS` in `tools/integrations/adapters.py`, whose list
  DEPL-dShippedRelease-15 S2 leaves to each later kind. `check_adapter_header` grades a `tracker` row's `target`
  against `TRACKER_TARGETS` of the same file, and `adapters.py new` takes `--target`, so one check answers the leg
  `integrations adapters`, the factory, `sync` and `probe`. `spool` is the one value and writes
  `<git-common-dir>/tracker-mirror/asks.json`. A later service adapter reads that file. Observed by AC5.
- **S5** — The selection. One `[[selects]]` row in `tools/loop/loop.toml`, key `integrations.tracker`, value
  `mirror-out`, point `point.memory.ask-mirror`, and that word in the `declares` of `layer.memory` and
  the `uses` of `layer.integrations` in `tools/playbook/layers.toml`. Observed by AC7.
- **S6** — The cadence. One `[[adapter]]` row at `point.cadence-items`, `host-key = "kits.host"`, `period =
  "daily"`, S4's `kit`, `anchor` and `run`, `events = []`, and S4's `grant`, `tenancy`, `retention` and `region`.
  The tick fills `{tool}` through `render_adapter_argv` from the installed place of the kit, so a kit an adopter
  homed elsewhere still resolves, and a row whose kit is absent prints `not installed` and runs nothing. One node of
  those sharing the remote runs a period. Observed by AC8.
- **S7** — One-way. The module opens no network and writes nothing under the memory root. Observed by AC9.
- **S8** — The docs. `help/tracker-mirror.md`, with its row in `help/README.md`, states what a value does,
  where the file lands and that nothing returns from a tracker, and each `tracker_mirror.py` verb it shows has a
  `script:` row in `tools/govkit/usage.toml`. Observed by AC10.
- **S9** — The refusal on a tree without the kit (§8 F3). A `[[selects]]` row gains two optional fields,
  spelled as an adapter row spells them: `kit`, the home of the kit whose adapter row fills its point for that
  value, and `anchor`, one file of that kit. S5's row carries `kit = "integrations"` and
  `anchor = "tracker_mirror.py"`. This unit landed the two as one string, a path of a kit in a shipped file, which
  `tools/check-install-prefix.sh` refuses, and DEPL-dShippedRelease-126 split it. `check_expansion_value`
  (`tools/loop/guard.py#check_expansion_value`, landed) also takes the refusal branch
  for a hit whose point a core row declares but whose `kit` and `anchor` the inline `resolve_kit_dir`
  (`tools/loop/guard.py#read_core_points` calls it the same way) does not resolve: the same
  `policy-file.on-missing-expansion` read, a `LoopError` naming the key, the value, the point, the
  `anchor` and the `kit` under `refuse`, the catalogue default and one line under `fallback-reported`. A row
  with neither field is graded as today, so the `[[selects]]` rows already in `tools/loop/loop.toml`
  do not move. One field without the other, a `kit` that is no kit home, or an `anchor` that is no plain file name, is a
  `LoopError`, as a missing `key` is: it would resolve to no kit in any tree, and the refusal would blame the
  install. Observed by AC11, and the malformed row by the second arm of §7.

## 3. Non-goals (OUT)

- Any named service, or a connector that pushes the spool to one. The owner was never shown a service, and
  `mirror-out` names none (scout C disagreement 9).
- Two-way sync, or an ask raised from an issue. Research rejected it: it breaks the one-door `record` rule,
  and an issue is not consent (`research-integrations-a.md:149`, `research-integrations-b.md:239`).
- A journal reader. The journal holds `driver`, `gates`, `pushes`, `runtime` and `health`, so asks are not in it (§8 F1).
- The tracker adapter kind beyond this one row, and `kits.host`'s host rows, which DEPL-dShippedRelease-3
  registers and this unit only names.

### Edges

- **consumes-from** `DEPL-dShippedRelease-15` — `check_adapter_header`, which grades S4's row; without it the row has no header check
- **consumes-from** external — `tools/runtime/points.toml`, `point.cadence-items` and `[[selects]]`, each landed at `04fefcde5c` by dWellOiledMachine and dDeclaredLoop
- **hands-off** `DEPL-dShippedRelease-78` — the cadence row and its adapter, which the minors batch repairs, and the leg `tracker mirror selftest`, which S12 of that unit finds standing (review ids 13, 53, 55, 66)

## 4. Design

### The flow

```text
kits.host tick → tracker_mirror.py sync → read_policy_value("integrations.tracker", root)
  none        → one line, nothing written
  mirror-out  → the row, its header and target graded → gen_build_index.py --asks --all --json --at <HEAD> → its asks, sorted → the spool
```

The spool holds `{"sha": "<HEAD>", "asks": [ ... ]}`. It sits under the git common dir because a mirror is
machine state, so it dirties no tree, reaches no commit and passes no publishing boundary. It carries no
timestamp, which is what makes a re-run byte-identical. A write goes through a temporary file and a rename.

### Why an abstract row

The clause asks for "the adapter", and the records name no service. An HTTP call to a declared URL would add
an outbound surface that M3's veto 3 prices and that no reader of this repository could name a target for.
So `target` is a closed field, listed in `TRACKER_TARGETS`, whose one value is a local file. A service adapter, when one is chosen, is a new
`target` value or a row at another point that reads the spool. The row changes nothing in this module. A new value does:
`run_sync` writes the spool and `run_probe` reads it whatever `target` says, so the value needs its word in
`TRACKER_TARGETS` and code in both that knows the place it names.

### The missing-expansion case

`check_expansion_value` asks whether a core row of `tools/playbook/layers.toml` declares the point
(TOOL-dDeclaredLoop-2 S8), and this point must be core-declared because EX-1 reds an expansion using another
expansion's point, while integrations declares none. So `mirror-out` on a tree without the integrations kit
is not refused by that row at HEAD: the core declares the word whether or not a kit fills it. S9 closes the
gap here, keyed on the row's `kit` and `anchor` rather than on `tools/runtime/points.toml`, whose `[[adapter]]` rows
need not name a kit (TOOL-dWellOiledMachine-20 S4), and rather than on every `[[selects]]` row, which would refuse
the rows that fill no adapter today.

### The cadence

A daily row keeps the file near the backlog without any hook on a landing, in one clone. The period's lease is on
the remote and one node of those sharing it takes the period (`tools/runtime/cadence.py#run_cadence_period`), while
the file is in a clone, so it is fresh in that node's clone alone. Another node makes its own copy with `sync`. The
page and the row's comment say so. At the default `kits.host`
`session-start`, the host row DEPL-dShippedRelease-3 registers runs it. No criterion rests on that row's host:
AC8 reads the row, and every other criterion calls the verb.

### Inventory

| Minted | Kind | Home |
|---|---|---|
| `tracker_mirror.py`, `sync`, `probe` | module and verbs | `tools/integrations/` |
| `derive_ask_mirror`, `write_replace` | functions | `tracker_mirror.py` |
| `point.memory.ask-mirror` | point | `tools/runtime/points.toml`, `tools/playbook/layers.toml` |
| `mirror-out` | adapter row | `tools/runtime/points.toml` |
| `tracker-mirror` | cadence row | `tools/runtime/points.toml` |
| `target = "spool"`, `TRACKER_TARGETS` | adapter field and its list | the row, `tools/integrations/adapters.py` |
| `tracker mirror selftest` | gate leg | `tools/integrations/kit.toml` |
| `kit`, `anchor` | `[[selects]]` row fields | `tools/loop/loop.toml`, read by `check_expansion_value` |
| `tracker-mirror/asks.json` | spool file | the git common dir |

`lexicon.py --suggest derive_ask_mirror --as py.function` printed
OK on 2026-10-30, and `write_replace` is `tools/run-gates/held_halves.py#write_replace`'s existing spelling.

### Migration

Additive. The default `none` writes nothing, so no tree moves.

### Rollout

Dark behind the default. `mirror-out` is set by the owner in `.governance/policy.toml`.

### Files touched (estimate)

- `tools/integrations/tracker_mirror.py`
- `tools/integrations/adapters.py`
- `tools/integrations/kit.toml`: the leg `tracker mirror selftest`, which runs the module's cases, held as the kit's others are
- `tools/gate-legs.json`: rendered from that leg's row
- `tools/integrations/README.md`, `tools/loop/README.md`: the mirror and its `target`, and the `kit` and `anchor` of S9
- `tools/runtime/points.toml`
- `tools/loop/loop.toml`
- `tools/loop/guard.py`: S9
- `tools/playbook/layers.toml`
- `tools/policy/catalogue.toml`
- `tools/policy/unsummarised-keys.txt`
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S1
- `tools/govkit/usage.toml`: S8
- `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt`: the leg's pin and its budget
- `memory/map/features/integrations.md`: the feature dossier
- `memory/guides/SESSION-KICKOFF.md`: the manifest's audit stamp alone
- `help/tracker-mirror.md`
- `help/README.md`

### Alternatives rejected

- **A journal reader, as `layer-expansions.md:321` says.** The test: `read_journal`'s
  `tools/runlog/runlog_lib.py#PRODUCER_FILES` lists its producers and asks are none of them, and
  TOOL-dWellOiledMachine-16 S7 limits a reader to it (§8 F1).
- **Calling `parse_file` from this kit.** The test: `parse_file` returns rows with no status, and the status
  fold is `derive_statuses`. `--asks --json` already publishes the fold, so a second caller of the fold would
  add a kit import for nothing.
- **A tracked export file.** The test: a landing would then carry a mirror's bytes, a generated file with no
  reader in the tree, and the first status change would dirty every node.

## 5. Production-readiness checklist

- security: no network, no secret, no write under the memory root. Ask summaries reach a file under the git
  common dir, readable by that node's user and never pushed. A connector that sends the file on is outside
  this unit and answers for its own grant.
- perf / scale: one run of S2's command per day, and one file write. Without `--at` it took 42 s over 1666 asks, PINNED at `04fefcde5c`.
- error / empty / loading states: a refused index run, an answer of another shape, the shards layout, a zero read and
  an unwritable target each exit 1 by name, leaving the previous spool in place through the rename. A refused policy
  read and a refused adapter row, its `target` included, exit 2.
- observability: the one line per run, with the count and the SHA, and `probe`, which prints the target and
  whether the last spool's SHA is HEAD.
- risks: the spool is stale between runs, and in every clone whose node did not run the period, and a reader outside gov may take it as current, so the file carries
  its SHA. On a tree without the kit the value is refused, or read as its default with a line (S9).
- testing: the probes of §6 and the module's in-file arms, which the leg `tracker mirror selftest` runs (§7).
- migration: §4 "### Migration".
- user docs: `help/tracker-mirror.md`, S8.

## 6. Acceptance criteria

- **AC1** — When `python tracker_mirror.py sync` runs in a fixture whose landed `.governance/policy.toml` sets
  `tracker = "none"` under `[integrations]`, it prints `nothing mirrored`, exits 0, and no spool exists. With the
  key unset it does the same.
  Red when: the default writes anything.
  fixture: a scratch repository under `%TEMP%` with one `BACKLOG.md`, its policy file committed.
- **AC2** — When `python tracker_mirror.py sync` runs with `tracker = "mirror-out"` planted, the spool holds one
  row per ask of the fixture's backlog, each with `id`, `status` and `summary`, and its `sha` is HEAD.
  Red when: a row is dropped, or a status differs from `gen_build_index.py --asks --json`'s.
- **AC3** — When `python tracker_mirror.py sync` runs twice on one tree, the spool's bytes are equal, and after a
  disposition row closes one ask, only that row and `sha` change.
  Red when: a timestamp or an unstable order makes every run a change.
- **AC4** — When `python tracker_mirror.py sync` runs with a stub `gen_build_index.py` exiting 1, and again with
  every ask row removed from a tree still holding the `BACKLOG.md`, each exits 1 naming the dead probe, and a
  previous spool keeps its bytes.
  Red when: a failed read writes an empty mirror, which an outside reader takes as no open asks.
- **AC5** — When `python adapters.py --check` runs on the tree, the `mirror-out` row passes `check_adapter_header`.
  With its `target` planted as `http://x`, `python tracker_mirror.py probe` exits 2 naming the field.
  Red when: an unknown target is written to, or read as a place to send.
- **AC6** — When `grep -cx 'integrations.tracker' tools/policy/unsummarised-keys.txt` runs it prints `0`,
  `python tools/policy/policy.py lists --check` exits 0, and a grep of `tracker_mirror.py` for
  `read_policy_value("integrations.tracker"` prints the literal call.
  Red when: the key has no literal reader, which the policy kit's reader-coverage arm reds once this build is
  terminal.
- **AC7** — When `python -c` calls `check_expansion_value("integrations.tracker", "mirror-out",
  read_core_points())` on the tree, it answers with no refusal, and with the point's `declares` word removed
  from a scratch copy and `policy-file.on-missing-expansion` at its default `refuse` it raises `LoopError` naming
  the key, the value and the point.
  Red when: the `[[selects]]` row is absent or names another point.
- **AC8** — When `python cadence.py --check` runs on the tree, it counts the `tracker-mirror` row and refuses nothing.
  Red when: the row's `host-key` has no catalogue row, or its `run` is empty.
- **AC9** — When `grep -cE 'urllib|http\.|socket|requests' tracker_mirror.py` runs, it prints `0`, and after a
  `sync` under `mirror-out`, `git status --porcelain` prints nothing.
  Red when: the module grows a network path, or the mirror touches the tree.
- **AC10** — When `grep -n 'tracker-mirror.md' help/README.md` runs, it prints the page's row.
  Red when: the value has no page.
- **AC11** — When `python -c` calls `check_expansion_value("integrations.tracker", "mirror-out",
  read_core_points())` in a scratch copy of the tree with the integrations kit's directory removed and
  `policy-file.on-missing-expansion` planted at `refuse`, it raises naming the key, the value, the point,
  and the `anchor` and `kit` of S5's row; with the directory present it returns `mirror-out`; and a
  `[[selects]]` row with neither field answers as it did before S9.
  Red when: `mirror-out` passes on a tree with no integrations kit, or a row with neither field starts
  refusing.

## 7. Gates

`policy fixtures` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `govkit acceptance matrix` · `playbook render selftest` · `loop guard fixtures` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `integrations adapters` · `integrations release` · `compose-systemd engine fixtures` · `offer selftest` · `run-gates adopter e2e` · `emitted ci self-test` · `tracker mirror selftest` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest`

New arm: tools/integrations/tracker_mirror.py · covers AC1 AC2 AC3 AC4 AC5 · a fixture backlog under each value of the key, a failing index run, an answer of another shape, an emptied backlog, the shards layout and a planted target · none
New arm: tools/loop/guard.py · covers AC11 · the plant `filled-by-kit`: a scratch tree with no integrations kit under `refuse`, its failing case `mirror-out` returned there, and rows of a wrong shape, a `kit` that is no string, a `kit` with no `anchor` and an `anchor` that is a path · none

The first arm's cases run as the leg `tracker mirror selftest`, held on an automatic bar as the kit's other suites are.

What these do not check: that any outside reader consumes the spool, that a summary is free of a secret, or that a
row's `kit` and `anchor` name the kit whose adapter row truly fills the point: S9 reads that the file resolves, not
what it does.

## 8. Open questions

- **F1 — What does the mirror read, given `layer-expansions.md:321` says it registers as a journal reader?** Options:
  (a) a journal reader, which cannot see an ask; (b) a reader of the ask record, as research-integrations-a's option (b)
  put it, through the index's fold. The clause says only "the adapter". RESOLVED (agent, 2026-10-30, delegated): (b),
  rung 1. The design line is not the clause, and the journal holds no asks. widens: none · relaxes: none
- **F2 — What is the mirror's target, with no service named (scout C F8)?** Options: (a) a local spool; (b) an HTTPS POST to
  a declared URL; (c) a `command` argv. (b) adds an outbound surface with no named receiver (veto 3), and (c) runs a
  configured program under a cadence. The owner's pick was "argue away, mirror later". RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3, an abstract row with a declared target and no external dependency.
  widens: none · relaxes: none
- **F3 — How does `mirror-out` refuse on a tree without the integrations kit?** Options: (a) a core-declared point and the
  `[[selects]]` row as specified, which cannot red there; (b) the point declared by an expansion row, which EX-1 reds; (c)
  an ask of dDeclaredLoop. RESOLVED (agent, 2026-10-30, delegated): (a) with (c), rung 3: the row stands and the gap is
  stated. The ask for dDeclaredLoop is withdrawn, and this unit builds the deliverable as S9: at HEAD `418a4dfed`
  `tools/loop/guard.py#check_expansion_value` returns the value whenever the hit's point is core-declared, with no
  installed-kit test, and dDeclaredLoop is DEFERRED. Its accept line is AC11. The build run closes the filed ask row
  DEPL-dShippedRelease-43 when this unit lands. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 78); no scope, design or criterion moved.
- rev-3 · 2026-12-04 · §2, §4, §5, §6, §7, §8 · F3's ask withdrawn, and S9, AC11, the `filled-by` field, `tools/loop/guard.py`, the `loop guard fixtures` leg and its arm added, so this unit makes `check_expansion_value` refuse `mirror-out` on a tree with no integrations kit, and AC7's call carries the `points` argument the function takes at HEAD, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-21-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 12.
- rev-4 · 2026-12-26 · §2 preconditions, S1 to S4, S6, S8 and S9, §3, §4, §5, §6 AC1 and AC6 to AC8, §10 · re-grounded on HEAD `04fefcde5c`: the points table, the cadence point and the `[[selects]]` rows are landed, every adapter row owes `tenancy`, `retention` and `region` and a new point its own row, a cadence argv carries tokens unit 3 fills, the ask export is one object with an excerpted summary, the kit's policy read is `read_policy_value`, a documented key drains the docs ledger and a shown verb owes a usage row, `check_expansion_value` raises rather than exits, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-26 widened it, as the spec-token checker named it at 86d666a40e, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-87-spec-legs-brief; nothing else moved.
- rev-10 · 2026-12-30 · §2 preconditions, S2, S3, S4, S6 and S9, §3's edge to unit 78, §4 The flow, Why an abstract row, The cadence, Inventory and Files touched, §5's perf, error, risks and testing lines, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `e3585c4f3e`: 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1259 (both rows name their kit and anchor, and `{tool}` in their argv), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1260 (the asks are read at the commit the mirror names), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1261 (the shards layout and an answer of another shape are dead probes), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1262 (`target` is graded with the header), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1263 (the policy read is the loop kit's), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1264 (a `filled-by` of the wrong shape is refused), 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1265 (one node a period holds a fresh file) and 2026-12-30-build-DEPL-dShippedRelease-22-deviation-1266 (the leg `tracker mirror selftest`, and the files beside those listed); the leg line gains that leg and the three whose guards the leg manifest trips; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-22-fold. No status and no criterion's text, label or number moved.
- rev-11 · 2026-12-30 · §2 S9, §4 Why an abstract row, The missing-expansion case, Inventory and Files touched, §6 AC11, §7's second arm line and what these do not check · the record 2026-12-30-build-DEPL-dShippedRelease-126-deviation-1269 folded: a `[[selects]]` row names the kit that fills its value in `kit` and `anchor`, not in one string; and a second `target` needs code in the module, since `run_sync` writes the spool whatever `target` reads; each read against `tools/loop/guard.py#check_expansion_value`, `tools/loop/loop.toml` and `tools/integrations/tracker_mirror.py` at e5c9f664b3, by the brief 2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief. No status, label or number moved.

## 10. Reuse audit

The seam extended is the published fold of `tools/memory-tree/backlog.py`, read as `gen_build_index.py --asks --all
--json --at <the sha of HEAD>`, whose rows carry `id`, `home`, `status`, `sev`, `filed`, `summary` and `pointer` (run without `--at` at `04fefcde5c`:
1666 asks over 199 builds, PINNED there). The policy read is the loop kit's `tools/loop/deploy_items.py#read_policy_value`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md`, named `tools/memory-tree/backlog.py#parse_file`, which reads
true, and this spec takes one step up from it, for the status fold, through
`tools/memory-tree/gen_build_index.py#cmd_asks`. For the outward spool no existing seam fits. The recall probe found scout C's row and the clause, and research-integrations-a:149
and research-integrations-b:239 fix the shape. Candidates rejected and their tests are under §4 "### Alternatives
rejected". `write_replace` is the run-gates kit's atomic write, and each kit carries its own, no sibling import.

Recall terms used: `python tools/memory-recall/query.py "what is the one-way tracker mirror for asks" --terms "integrations.tracker mirror-out ask backlog journal reader adapter tracker issues one-way outbound"`
