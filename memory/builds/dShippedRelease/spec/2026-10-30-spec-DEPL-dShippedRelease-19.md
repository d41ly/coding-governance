# DEPL-dShippedRelease-19 — the integrations `import` of an adopter's CI jobs as legs: only a job ruled `import`, test jobs only, each through an adapter row

**Status:** CLOSED · rev-9 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 29 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0429@78bd7623 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md](../build/2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md) | research | DEPL-dShippedRelease-3 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-15 DEPL-dShippedRelease-22 DEPL-dShippedRelease-26 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-19-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1241.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1241.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1242.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1242.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1243.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1243.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1244.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1244.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1245.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1245.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1246.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1246.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1247.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1247.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1248.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1248.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-19-deviation-1249.md](../build/2026-12-30-build-DEPL-dShippedRelease-19-deviation-1249.md) | deviation | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-30-prompt-DEPL-dShippedRelease-19-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-19-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-19-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-19-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-19-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-19-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-19-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-19-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

An adopter's own CI jobs are a practice the owner rules on, and nothing turns a ruling into a leg. This
unit imports a job as a leg only when its ruling record says `import`, only when it is a test job, and
only through an adapter row carrying its grant and secret reference. A job that deploys, publishes or
pushes is refused, and a registration check keeps all of that true after the import. It owns no node.
It reads `record-kind.census`, `record-kind.ruling` and `point.flow.leg-pack`.

## 2. Scope (IN)

Landed at `04fefcde5c`, and called rather than built: `tools/memory-tree/adopt_program.py`, with the `ci-job`
census class, `#read_ci_jobs` and the `CI_REFUSE_PATTERNS` it reads, and the `census` and `ruling` kinds
(TOOL-dLinkedLibrary-8, -51 and -63); `tools/run-gates/remote_verdict.py#read_remote_verdict` and `#read_api`
(TOOL-dWitnessedBar-6); `leg_factory.py` (TOOL-dWitnessedBar-11);
`tools/runtime/grants.py#check_adapter_grant` and `tools/runtime/secret_scan.py#read_secret_ref`
(TOOL-dWellOiledMachine-17); and `tools/playbook/instructions_edit.py#write_guarded`. Two are not landed:
the overlay's door for a row of a kind, DEPL-dShippedRelease-28 S4's `write_overlay_row`, ordered before this
unit; and `kind.gate-leg`'s `schema`, TOOL-dWitnessedBar-28's, DEFERRED, without which `import` holds (§8 F5).

- **S1** — The ruling read. `read_job_ruling(root, job)` in `tools/integrations/ci_import.py` returns the
  `Ruling` value of the `ruling` records whose `Subject` is the file stem of any `census` record of that job
  of class `ci-job`, or `None`. A census at another commit files a second record of the same job, so it reads
  over every one of them, and where two builds ruled the job differently the ruling that is not `import`
  stands. The census names a job `<workflow path>#<job>` in `Practice`. It reads records
  through `adopt_program.py#read_build_records`, once per build folder, never by parsing their prose here.
  Observed by AC1 and AC2.
- **S2** — The plan. `python ci_import.py plan` prints one line per CI job of the census, by its newest `ci-job`
  record and in that record's rank order, `import` or `skipped · <why>`, and writes nothing. A job is `import`
  only when all five hold, tested by `derive_skip` in this order: `read_ci_jobs` over its file at HEAD gives it
  no refusing reason, and its newest census `State` is `importable`; its ruling is `import`; its file is a
  GitHub workflow; `check_test_job(lines)` holds; and its name is no expression. The first is wider than the
  patterns: that reader also refuses a write grant, a secret other than the job's own token, and a job whose
  workflow states no `permissions:`, and its reason is the `<why>` printed. The host stands before the test
  table because the text of a GitLab or Azure job is no block of a GitHub workflow, so `read_job_lines` gives
  it no line and it would read `not a test job`. The last holds because GitHub's answer names a job by its
  shown name and never by its id: a job whose `name:` holds a `${{ }}` expression reads `skipped · its name is
  an expression, so no run of it can be found`. Observed by AC1, AC2, AC3, AC4, AC9 and AC10; no criterion of
  §6 names the last test or the second census record, which the module's case `plan` observes.
- **S3** — The test-job predicate. `check_test_job(lines)` holds when at least one line of the job's `run`
  steps matches `CI_TEST_PATTERNS`, a closed table of test runners in this module. `read_job_lines(text, job)`
  returns those lines, one GitHub job's block under `jobs:` read by indentation, since `read_ci_jobs` returns
  a job's reason and not its text.
  A job it cannot place is `skipped · not a test job`, so the rule denies by default. Observed by AC4.
- **S4** — The adapter row. Each imported job is one `[[adapter]]` row of `.governance/ci-imports.toml`,
  `point = "point.flow.ci-imports"`, with the header `check_adapter_header` grades: `kind = "ci-job"`, its
  `grant` with the `secret` reference and, because its `scopes` are not empty, the scope `probe`
  `check_adapter_grant` demands nested in it, `witness-source`, the header's own `run`, `probe` and `fallback`,
  `kit` and `anchor`, and two fields of its own, `workflow` and `job`. `run` and `probe` name the program
  `{tool}`, which the runtime kit fills from `kit` and `anchor`, so the row holds where a project moved the
  kit; the scope probe nested in `grant` is the repository's own path, as written. The row's `name` is
  `derive_import_name(job)`: the job's id in lower case, each run of other characters one hyphen, since an id
  may hold capitals and underscores, which neither a tag segment nor an adapter's name may.
  `ci-job` joins `ADAPTER_KINDS` in `tools/integrations/adapters.py`, whose list DEPL-dShippedRelease-15 S2 leaves to each later kind. The `[[point]]` row, its `purpose` one
  line of at most 120 bytes, PINNED there, as `tools/runtime/points.py#check_points` demands, goes in
  `tools/runtime/points.toml`, and the word joins `declares` of `layer.flow` and `uses` of
  `layer.integrations` in `tools/playbook/layers.toml`. An adopter's rows stay in the adopter's file
  because `update` overwrites `points.toml` and shipped files name no adopter. Observed by AC5.
- **S5** — The import. `python ci_import.py import <job>` refuses unless the plan reads `import`. `<job>` is
  the job's id, and an id that several workflows hold is asked for whole, as `<workflow path>#<id>`. It writes
  S4's row, runs `check_adapter_header` and `check_adapter_grant` on it, and writes the leg as an overlay
  `[[gate-leg]]` row with `pack = "adopter"`, tag `leg.adopter.ci-<name>` and argv `python
  {prefix}/integrations/ci_import.py leg <name>`, `<name>` being S4's folded name, which for an id that is a
  tag segment already, as AC5's is, is the id itself. Two jobs that fold to one name are refused at the second
  import, which names the first. The leg goes through `write_overlay_row` (DEPL-dShippedRelease-28 S4), the
  playbook kit found by `resolve_kit_dir`. A refused row leaves neither file changed. While the kinds register
  gives `kind.gate-leg` no `schema` it writes nothing and exits 2, printing `held: kind.gate-leg registers no
  schema`. Observed by AC5 and AC12.
- **S6** — The leg. `python ci_import.py leg <name>` reads the job's remote conclusion through
  `read_job_conclusion(row, sha, host)`, `host` being what it asks, over `remote_verdict.py#read_api`, at HEAD
  and then at each first-parent ancestor up to `JOB_WALK`, stopping at the first SHA where the job itself ran.
  The job is found by the name it shows in the workflow at that SHA. A run counts only where its event is one
  of `RUN_EVENTS`, which run the file of that very commit: a pull request's run judges a merge commit, and a
  skipped job judged nothing, so either is no run and the walk goes on. It maps the read to `GREEN`, `RED`,
  `NONE` or `DEAD PROBE`: a matrix is green where each of its jobs is, any conclusion but `success` is `RED`,
  and a job that has not ended is `NONE`, as is a walk that finds no run. The secret is
  resolved into this process alone by `read_secret_ref`. The leg exits 0 only on `GREEN`, naming the SHA and
  how far behind it sits. It runs nothing of the job's. `--rows <dir>` reads saved responses in place of the
  network, the directory `read_api` already takes as `responses`. Observed by AC7.
- **S7** — The registration check, `python ci_import.py check`, the leg `ci import registration` of
  `tools/integrations/kit.toml`. The plan is the one reader of what may be imported, so the check keeps no
  list of its own. It reds, both ways: each row whose job the plan no longer reads `import`, for any of S2's
  reasons, a planted deploy job among them; each row whose header is refused, one with no grant among them;
  each fault `tools/runtime/points.py#check_points` finds in the rows; each imported leg with no row; and each
  row whose leg is missing or runs another argv. Observed by AC6 and AC8.
- **S8** — The docs. `help/ci-import.md`, with its row in `help/README.md`, states the order: census, ruling,
  `plan`, `import`, and what a leg reads. Observed by AC11.

## 3. Non-goals (OUT)

- The census, its `ci-job` class, the ruling verbs and the refusal at `adopt practices --rule`:
  TOOL-dLinkedLibrary-8's. This unit reads them and re-checks at HEAD, because a job can gain a step.
- Running a job's steps on a node (§8 F2).
- `translate`, `alongside` and every other ruling. Each reads `skipped`, and `test.seed` owns what a ruling
  other than `import` does.
- CI systems other than GitHub Actions (§8 F4), though the census lists them.
- Emitting CI: DEPL-dShippedRelease-8's.

### Edges

- **consumes-from** `DEPL-dShippedRelease-15` — `check_adapter_header`, which grades S4's row; without it no import can register
- **consumes-from** `DEPL-dShippedRelease-28` — `write_overlay_row`, the one door that writes a row of a kind into an overlay; without it `import` has nowhere to write a leg
- **consumes-from** external — TOOL-dLinkedLibrary-8's records and `read_ci_jobs`, TOOL-dWitnessedBar-6's `read_api` and TOOL-dWellOiledMachine-17's grant check, each landed at `04fefcde5c`
- **consumes-from** external — TOOL-dWitnessedBar-28's `kind.gate-leg` schema, DEFERRED at `04fefcde5c`; without it `plan` and `check` run and `import` holds, so no job becomes a leg
- **hands-off** `DEPL-dShippedRelease-78` — the job reader and its leg, which the minors batch repairs (review ids 13, 51, 62, 63, 107)

## 4. Design

### One job's path

```text
adopt.census → census record, State importable | refused: <why>
adopt.practices (owner) → ruling record: import | translate | alongside | ...
ci_import.py plan → import | skipped · <why>
ci_import.py import <job> → .governance/ci-imports.toml row + overlay [[gate-leg]] row
the bar → ci_import.py leg <name> → the job's remote conclusion
ci_import.py check → the two files, the rulings and HEAD's steps agree, both ways
```

### Why a remote conclusion

A leg reads the conclusion the job already reached on the host. `read_held_runs` and `read_remote_verdict`
are the shape: a bounded GET, keyed by SHA, whose failed read is a dead probe and never green. The grant
and the secret reference exist for exactly this read, and the header's `witness-source` and `probe` have
no meaning on a local re-run. The cost is timing: a prepared merge has no run yet, so the leg walks back to
the nearest SHA where the job ran and names how far. A job red on the default branch therefore holds a landing,
and a job's verdict on the SHA being landed arrives after it, as `deploy.core` reads a post-landing verdict.

`read_api` sends no credential, which its module's docstring states (TOOL-dWitnessedBar-6). The build adds a
`token=None` keyword to it and amends that sentence, used by this reader alone, so the one bounded GET stays
one and its other callers keep their bytes. `read_remote_verdict` is not called whole: it demands a named bar
step and the pin of gov's own workflow, neither of which an adopter's job has, so DEPL-dShippedRelease-78 S40
gives it the two switches and this unit the reads under it.

### Data model

```toml
# .governance/ci-imports.toml
[[adapter]]
point = "point.flow.ci-imports"
name = "unit-tests"
kind = "ci-job"
kit = "integrations"
anchor = "ci_import.py"
tenancy = "project"
retention = "none"
region = "local"
grant = { service = "github", scopes = ["actions:read"], secret = "ci-read", probe = ["python", "tools/integrations/ci_import.py", "probe", "unit-tests"] }
witness-source = "github-actions run by head_sha, the workflow and job below"
run = ["{python}", "{tool}", "leg", "unit-tests"]
probe = ["{python}", "{tool}", "probe", "unit-tests"]
fallback = "the job stays in CI, alongside"
workflow = ".github/workflows/test.yml"
job = "unit-tests"
```

`tools/runtime/grants.py#run_scope_probe` fills `{kit}` alone, with the registry file's directory, so
`render_import_row` writes `grant.probe` with the target's own prefix resolved, here `tools`. The row's own `run`
and `probe` are filled by `tools/runtime/supervise.py#render_adapter_argv`, `{tool}` from `kit` and `anchor`.
`check_adapter_header` refuses a row with no `run`, since DEPL-dShippedRelease-15 landed. The `probe` verb
makes the first read the leg makes and prints `actions:read` when the host answers it, one scope per line, the
form that function reads; it exits 1 on any other answer, a dead probe there.

### The test table

`CI_TEST_PATTERNS` is a closed tuple of command prefixes, seeded with `pytest`, `python -m pytest`,
`python -m unittest`, `npm test`, `npm run test`, `pnpm test`, `yarn test`, `go test`, `cargo test`, `dotnet
test`, `mvn test`, `gradle test` and `bundle exec rspec`. A runner it lacks reads `skipped`, and its remedy
is one row here, or `translate`. This is the same shape as `CI_REFUSE_PATTERNS`, and it deliberately sits
beside the import that uses it rather than in the census, which classes practices and not tests.

### Inventory

| Minted | Kind | Home |
|---|---|---|
| `ci_import.py`, `plan`, `import`, `leg`, `probe`, `check`, `--fixture` | module, verbs and its cases | `tools/integrations/` |
| `read_job_ruling`, `read_job_lines`, `check_test_job`, `read_job_conclusion`, `check_import_registration`, `render_import_row` | functions | `ci_import.py` |
| `derive_skip`, `derive_import_name` | functions | `ci_import.py` |
| `CI_TEST_PATTERNS`, `JOB_WALK`, `RUN_EVENTS` | constants | `ci_import.py` |
| `.governance/ci-imports.toml` | adopter-owned file | an adopter's tree |
| `point.flow.ci-imports`, kind `ci-job` | point and adapter kind | `tools/runtime/points.toml`, `ci_import.py` |
| `ci import registration` | gate leg, on every bar | `tools/integrations/kit.toml` |
| `ci import fixtures` | gate leg, held as the kit's other suites are | `tools/integrations/kit.toml` |

`ci import fixtures` runs the module's cases, which no leg would grade after the close otherwise. It carries an
`unguarded_why` in place of a guard: the runner's own reader of guards asks for every kit the module reaches, and
a guard that wide would be named by most specs. Its budget is its row of `tools/run-gates/selftest-budgets.txt`.

`lexicon.py --suggest <name> --as py.function` printed OK at `04fefcde5c` for the functions of the row that starts
with `read_job_ruling`, and at rev-9 for `derive_skip` and `derive_import_name`. `JOB_WALK` is 32 commits, PINNED here as a design choice.

### Migration

Additive. No file exists until an owner's ruling and an `import`.

### Rollout

Dark: gov's tree holds no adoption build, so `plan` prints `0 ci-job census records` and the leg reads the
empty file as `searched-empty`. Every adopter stays there until its owner rules, and `import` holds until
TOOL-dWitnessedBar-28's schema lands.

### Files touched (estimate)

- `tools/integrations/ci_import.py`
- `tools/integrations/adapters.py`, the kind `ci-job`, and the declared points as an argument of
  `write_adapter_row`: the project's file holds adapter rows alone, so a row's point is read from the registry
- `tools/integrations/kit.toml`
- `tools/integrations/README.md`
- `tools/runtime/points.toml`
- `tools/playbook/layers.toml`
- `tools/run-gates/remote_verdict.py`, the `token` keyword of `read_api`
- `tools/govkit/usage.toml`, a `script:` usage row per verb the page shows
- `tools/gate-legs.json`, rendered from the kit's `[[gate_leg]]` rows by `leg_factory.py --write`
- `help/ci-import.md`
- `help/README.md`
- `tools/govkit/subject-pins.tsv`, the pin each of the two legs owes
- `tools/run-gates/selftest-budgets.txt`, the budget of `ci import fixtures`
- `memory/map/features/integrations.md`, the dossier's claim of the two legs, with the map rendered from it
- `memory/guides/SESSION-KICKOFF.md`, the manifest's stamp, which a changed leg manifest owes

### Alternatives rejected

- **Re-running a job's `run` lines at the bar.** The test: a workflow's `uses:` steps and `${{ }}` expressions
  have no local meaning, and a resolved secret would reach adopter step text on a node. That widens a
  surface (veto 3) and fails the header's `witness-source` (§8 F2).
- **Deciding "test job" by the job's name.** The test: a job named `test-and-publish` passes a name test, and
  the census's own class is by steps, so the predicate reads steps.
- **Adapter rows in `tools/runtime/points.toml`.** The test: the brief's pin C11 states that update
  overwrites that file, and arm 10 of `tools/govkit/govkit.py#selfcheck` refuses an adopter's name in a
  shipped file.

## 5. Production-readiness checklist

- security: denied by default at each test of S2, re-checked at HEAD by a leg. The secret is a reference, resolved
  into one process, sent only to the fixed API host under `read_api`'s no-redirect GET, and never logged. The
  grant is read-only. An import writes one adopter file and one overlay row through its door.
- perf / scale: per imported leg per bar, at most `JOB_WALK` SHAs walked, each one bounded GET for its runs and one
  more for the jobs of each run that counts, up to the one where the job ran.
- error / empty / loading states: no census is `0 ci-job census records` and no leg. A failed read is `DEAD
  PROBE`, a red leg, never green. A walk finding no run is `NONE` and red, naming the walk, and so is a run that
  has not ended, naming the run.
- observability: `plan`'s one line per job with its reason, and the leg's line naming the state, SHA and distance.
- risks: an imported leg depends on a host being up, so an outage reds the adopter's bar until it clears. That
  is the owner's trade at the ruling, stated on the help page. The leg's verdict lags the SHA being landed.
- testing: the probes of §6 and the module's in-file arms (§7).
- migration: §4 "### Migration".
- user docs: `help/ci-import.md`, S8.

## 6. Acceptance criteria

- **AC1** — When `python ci_import.py plan --root <fixture>` runs on planted `census` and `ruling` records and a
  workflow, a job ruled `import` whose step runs `pytest` prints `import`.
  Red when: no path reaches `import`, which would make every other criterion pass by refusing all.
  fixture: a scratch repository under `%TEMP%` with the two records and a workflow whose top level holds
  `permissions:` with `contents: read`, without which the landed census refuses its every job.
- **AC2** — When `python ci_import.py plan --root <fixture>` runs with one job ruled `alongside` and one
  unruled, each prints `skipped` with its reason, and the fixture holds no `ci-imports.toml`.
  Red when: a job is imported on anything but an `import` ruling.
- **AC3** — When `python ci_import.py plan --root <fixture>` runs with a job ruled `import` whose workflow then
  gained a `docker push` step, it prints `skipped · refused`, and `python ci_import.py import <job>` exits 1.
  Red when: the census's old `State` is trusted over the steps at HEAD.
- **AC4** — When `python ci_import.py plan --root <fixture>` runs with a job ruled `import` whose only step runs
  `eslint .`, it prints `skipped · not a test job`.
  Red when: a lint or build job imports, the clause's "test jobs only".
- **AC5** — When `python ci_import.py import <job>` runs on AC1's job, the row passes `check_adapter_header` and
  the overlay holds a `[[gate-leg]]` row whose tag is `leg.adopter.ci-<job>`. With the row's `secret` planted as
  a credential-shaped value rather than a reference, it exits 1 and neither file changes.
  Red when: a secret value reaches a tracked file, or a half-written import survives a refusal.
  fixture: the scratch's kinds register names a planted `kind.gate-leg` schema, as TOOL-dWitnessedBar-28 S1 will.
- **AC6** — When `python ci_import.py check --root <fixture>` runs on AC5's result with a `git push` step planted
  in the job, it exits 1 naming the job and the pattern.
  Red when: a registration check passes a planted deploy job, the clause's seen-red case.
- **AC7** — When `python ci_import.py leg <job> --rows <dir>` runs on planted responses, a `success` conclusion exits 0
  naming the SHA; `failure` exits 1; a dead read exits 1 printing `DEAD PROBE`; and no run within `JOB_WALK`
  exits 1 printing `NONE`. A run one commit behind HEAD exits 0 and prints `1 behind`.
  Red when: a dead probe or an absent run reads green, or the walk stops at HEAD.
- **AC8** — When `python ci_import.py check --root <fixture>` runs with the leg row kept and the adapter row
  deleted, then the reverse, then with the ruling record's value changed, each exits 1 naming the job.
  Red when: an imported leg with no grant row passes, retrofit's stated case.
- **AC9** — When `python ci_import.py plan --root <fixture>` runs on a job of `.gitlab-ci.yml` ruled `import`, it
  prints `skipped · host not registered`.
  Red when: a job on a host with no reader imports and then reads a dead probe forever.
- **AC10** — When a grep of `ci_import.py` for `read_ci_jobs` and `CI_REFUSE_PATTERNS` runs after the build, it
  prints the call reached through `adopt_program.py`, and no line spells a pattern.
  Red when: the refusal list is copied, so a widening by TOOL-dLinkedLibrary-51 misses the import.
  fixture: the tree after the build.
- **AC11** — When `grep -n 'ci-import.md' help/README.md` runs, it prints the page's row.
  Red when: an owner has no page for the order.
- **AC12** — When `python ci_import.py import <job>` runs on AC1's job in a scratch whose kinds register gives
  `kind.gate-leg` no `schema`, as at `04fefcde5c`, it exits 2 printing `held: kind.gate-leg registers no
  schema`, and neither the overlay nor `ci-imports.toml` changes.
  Red when: a `[[gate-leg]]` table reaches an overlay whose reader refuses the whole file over it.

## 7. Gates

`measure-legs selftest` · `govkit selftest` · `govkit refusal join` · `recall floor arms` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `govkit acceptance matrix` · `playbook render selftest` · `integrations adapters` · `integrations release` · `compose-systemd engine fixtures` · `offer selftest` · `run-gates adopter e2e` · `emitted ci self-test` · `recall floor`

New arm: tools/integrations/ci_import.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC12 · planted census and ruling records, a workflow with each kind of job, a deleted row, saved conclusions of each state; the leg `ci import fixtures` runs them · none

The legs `ci import registration` and `ci import fixtures` are new, and are named here rather than on the leg line
above, which reads names the manifest held before the unit. The second is held and carries no guard, so it runs
when the self-tests are asked for and on no ordinary bar. What these do not check: that a test runner's name in a
step means it tests anything, that a job's verdict covers the SHA being landed, or any host but GitHub.

## 8. Open questions

- **F1 — How is "test job" decided (scout C F7)?** The census classes only `refused`, so a lint or build job can be
  ruled `import` (TOOL-dLinkedLibrary-8 §4). Options: (a) a closed table of test commands over the job's steps; (b) the
  job's name; (c) the owner's ruling alone. (b) passes `test-and-publish`, and (c) fails the clause's "test jobs
  only", which it states apart from the ruling. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, denied by
  default, as the retrofit record states CI jobs are. widens: none · relaxes: none
- **F2 — Does a leg re-run the job or read its remote conclusion (scout C F6)?** Options: (a) a local re-run of its
  `run` lines; (b) the conclusion by SHA through the adapter row. (a) runs step text with a resolved secret on a node
  (veto 3), and `uses:` steps have no local meaning. RESOLVED (agent, 2026-10-30, delegated): (b), rung 3, with the
  walk of S6 because a prepared merge has no run. widens: none · relaxes: none
- **F3 — Where do an adopter's adapter rows live?** Options: (a) `tools/runtime/points.toml`, which `update` overwrites;
  (b) `.governance/ci-imports.toml`; (c) overlay rows, whose composition knows no `[[adapter]]` table. RESOLVED
  (agent, 2026-10-30, delegated): (b), rung 3. widens: none · relaxes: none
- **F4 — Which hosts?** The census reads three, and the validator states GitHub Actions is the only grammar ever
  measured (`tools/govkit/govkit.py#validate_gate_runner`). RESOLVED (agent, 2026-10-30, delegated): GitHub Actions, the others read
  `skipped · host not registered`, rung 3. widens: none · relaxes: none
- **F5 — Where does an imported leg go while `kind.gate-leg` registers no schema?**
  `tools/playbook/overlay_rows.py#read_overlay_rows` refuses a whole overlay over a table of a kind with no
  `schema`, and the unit that registers it, TOOL-dWitnessedBar-28, is DEFERRED. Options: (a) `import` holds,
  writing nothing, and goes live the day the schema registers; (b) the leg is appended to the target's own
  leg manifest until then, a row the deployer keeps as the adopter's; (c) this unit registers the schema. (c)
  is that unit's whole mechanism. (b) adds a write into a file this unit's tier never priced, and a second
  home `check` must read and a later move must empty (veto 3). RESOLVED (agent, 2026-12-26, delegated): (a),
  rung 3, AC5 seen on a scratch that registers it. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 78); no scope, design or criterion moved.
- rev-3 · 2026-12-26 · §2 and S1 to S6, §3, §4, §5, §6 AC1, AC5, AC7, AC10 and new AC12, §7, §8 F1, F4 and F5, §10 · re-grounded on HEAD `04fefcde5c`: the census, the rulings, the remote reader and the grant check are landed, the census now refuses a job for more than its patterns, so `plan` asks its reader and not the table alone, `fetch_api` is `read_api` with a saved-responses directory, a grant with scopes owes its own scope probe, the overlay row goes through unit 28's door, `kind.gate-leg` registers no schema, so `import` holds until TOOL-dWitnessedBar-28 lands (F5), and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-4 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-5 · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-26 widened it, as the spec-token checker named it at 86d666a40e, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-87-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-30 · §2 S1, S2 and S4 to S7, §4 One job's path, Why a remote conclusion, Data model, Inventory and Files touched, §5 security, perf and error states, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `a48fd3295a`: 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1241 (the host is tested before the test table), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1242 (a job whose name is an expression is skipped), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1243 (one line a job by its newest census record, and a ruling that is not `import` stands), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1244 (the row carries `run`, `kit` and `anchor`, its `run` and `probe` spelled with `{tool}`), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1245 (the row and the leg are named by the folded id, S5 saying how AC5's tag is read), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1246 (a SHA counts where the job itself ran by an event of `RUN_EVENTS`, and the reader takes its host), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1247 (the check reds whatever the plan no longer imports, and a leg of another argv), 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1248 (the held leg `ci import fixtures`) and 2026-12-30-build-DEPL-dShippedRelease-19-deviation-1249 (the further paths, and the declared points of `write_adapter_row`); the leg line gains `recall floor`, whose guard the added paths trip, as the spec-token checker named it; no status, criterion label or number moved. By the brief 2026-12-30-prompt-DEPL-dShippedRelease-19-fold.

## 10. Reuse audit

The seam extended is TOOL-dLinkedLibrary-8's landed `ci-job` census class and `ruling` kind, reused for job
discovery and rulings, with `read_ci_jobs` reached through `resolve_kit_dir("memory-tree", "adopt_program.py",
here)` and no copy. The scout's record, `2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md`, names that seam,
and finds nothing else for this: `tools/govkit/census.py` answers a different question. At `04fefcde5c` nothing has
landed that imports a job, so no existing seam fits for the import itself. Scout
C's disagreement 10 is §8 F1, and the retrofit record it cites, `2026-10-17-build-PLAY-dClosedLoop-1-retrofit.md`,
reads true: an imported leg with no grant row reds, which AC8 observes. The scout's `read_job_ruling(census_record, job)` is
spelled `read_job_ruling(root, job)` here, because the job's census records are what it finds. Candidates rejected and their
tests are under §4 "### Alternatives rejected".

Recall terms used: `python tools/memory-recall/query.py "how are an adopter's CI jobs imported as gate legs" --terms "ci-job census ruling import legs grant secret refused deploy publish push registration check"`
