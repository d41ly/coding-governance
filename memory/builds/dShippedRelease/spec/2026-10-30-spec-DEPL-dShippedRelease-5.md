# DEPL-dShippedRelease-5 — the `deploy.released` wait: `build.release-ceiling` as its deadline and the release hold's one owner item

**Status:** CLOSED · rev-7 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 15 · advances DEPL-dShippedRelease-32 · closes DEPL-dShippedRelease-36

**Carries:** cl-dClosedLoop-0508@68f388b5 whole
**Carries:** node:item.deploy.released
**Carries:** node:policy-key.build.closes
**Carries:** node:policy-key.build.release-hold
**Carries:** node:policy-key.build.release-ceiling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-4 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-5-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1067.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1067.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1068.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1068.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1069.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1069.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1070.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1070.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1071.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1071.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1072.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1072.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-deviation-1073.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-deviation-1073.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-5-widen-47.md](../build/2026-12-28-build-DEPL-dShippedRelease-5-widen-47.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-28-prompt-DEPL-dShippedRelease-5-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-5-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-5-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-5-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-5-build-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-5-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-5-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-5-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

A build closed under `build.closes: after-release-verifies` waits for the release slot's exit record with a
real deadline. This unit arms that wait on dWellOiledMachine's one sweep: past `build.release-ceiling` the
owner gets the release hold's one item, and a build whose supervisor died after `deploy.land` and before
`deploy.unlease` can still be taken over and closed by a second node.

## 2. Scope (IN)

**Build-run preconditions.** Landed at `04fefcde5c`: `declare_wait`, `WAIT_KINDS`, `WAIT_OUTCOMES` and the
sweep (TOOL-dWellOiledMachine-18); `raise_owner_item` and `OWNER_ITEM_KINDS` (TOOL-dWellOiledMachine-48);
`read_first_seen` (TOOL-dPlacedRequest-17 S1); `write_gov_ref` and `build_gov_commit`
(TOOL-dPlacedRequest-11). Unbuilt, each ordered before this unit: `read_landing` (DEPL-dShippedRelease-1);
`run_unlease` and the walk `--deploy run` (DEPL-dShippedRelease-4); the `deploy.released` adapter row
(DEPL-dShippedRelease-58); and the `release-exit` record (DEPL-dShippedRelease-15). Exit
records are planted until unit 15's run lands. Lease keeping is pin C4, owned by unit 4; this unit observes
it.

- **S1** — The item. `run_deploy_released(slug, sha, root)` in `tools/loop/deploy_items.py`, reached as
  `unattended.sh --deploy released <slug> <sha>`, reads the landing record's `closes` field, the value in
  force at landing. Under `at-landing` and `at-landing-maintain-owns` it prints
  `released — <sha8> · pass · <value>` and exits 0, the landing record its witness. Under
  `after-release-verifies`, with no `release.environments` listed or the integrations kit absent, the key
  `policy-file.on-missing-expansion` decides: `refuse` exits 2 naming the key and what is missing,
  `fallback-reported` passes with one report line. `derive_release_gap` reads that, for this item and for the
  close alike (S7). Otherwise S2 to S5 run. The landed `item.deploy.released` row of
  `tools/loop/loop.toml` stands as it is, its outcomes `verified`, `unverified` and `timed-out` read by §8
  F8, and no `[[stand-in]]` row names it. The verb's landing takes the `owed` field off the
  `deploy.released` `[[adapter]]` row of `tools/runtime/points.toml` (DEPL-dShippedRelease-58 S2, F1).
  Observed by AC1, AC2.
- **S2** — The rows. `WAIT_KINDS` in `tools/runtime/waits.py` gains two kinds with one `wake`:
  `deploy.released`, default outcome `release-hold`, on the prefix `refs/gov/release-exit/`, and
  `release-hold`, default outcome `release-hold`, on the prefix `refs/gov/mail/project/`: an owner's answer, or
  a decision by silence, is posted there by `--mail answer project`, and moves no ref of the build. `WAIT_OUTCOMES` gains `release-hold`, not `holder-only`, since by then the build may have no
  holder. `OWNER_ITEM_KINDS` gains `release-hold`, with options `close-unreleased` and `keep-waiting`,
  recommended `keep-waiting`. No second sweep, tick or clock is added: `sweep_waits` raises this wait as it raises
  any, and gains two steps that these two kinds alone use. An outcome marked `again` is run by each later sweep
  for as long as its wait reads `raised`, and a wake that answers False has its lease released with no tombstone,
  so the next sweep runs it. A `wake` and an outcome's `run` are functions of that kit taking the wait, so this unit adds two,
  `run_release_wake(wait)` and `run_release_hold_outcome(wait)`, which run `python <loop kit>/deploy_items.py
  released-wake <build> <sha>` and `release-hold <build> <sha>` through
  `tools/runtime/owner_items.py#run_kit_verb`, under a bound of their own, since a wake runs the walk and its
  landing, and which print a loop kit that does not resolve rather than raise. Observed by AC3, AC4; the sweep's
  two steps are NOT OBSERVED by a criterion, and the case `release-wait` of `waits_fixture.py` drives them.
- **S3** — The clock (§8 F1). `derive_release_clock(build, sha, root)` returns the seconds left of
  `read_policy_value("build.release-ceiling", root)` hours, counted from the owner's last `keep-waiting`
  answer where S4's chain holds one, else from the landing record. Each anchor's elapsed time is the
  earliest `tools/unattended/lib-unattended.sh#read_first_seen` over that ref's chain, the observer clock of TOOL-dPlacedRequest-17, after one
  `add_feed_sightings` over it. An anchor no feed has sighted counts nothing elapsed, so a deadline is never
  shortened by a missing sighting. The wait is declared with those seconds, at least 0. Observed by AC5.
- **S4** — The answers' chain. `refs/gov/release-hold/<build>/<sha>`, one commit per answer built by
  `build_gov_commit` and written by `write_gov_ref` on the tip read, its message the header
  `gov-release-hold <build>/<sha>` and the keys of §4. `write_hold_answer` is its one writer, re-reading and
  re-applying on a lost compare-and-swap, three attempts at most. `read_hold_answers(build, sha)` is its one
  reader. `measure_keep_waiting(build, sha)` prints the number of `answer: keep-waiting` commits, shared
  interface I14. A decision past `run.owner-deadline` counts as an answer, so a silent owner is counted too.
  A ref per (build, SHA) survives the mailbox's close, and a create-only decision ref could hold one answer
  only. Observed by AC6.
- **S5** — The wake, `run_released_wake(build, sha, root)`, state-driven and re-runnable, so a spurious wake
  costs one read. It moves the hold by `run_release_step`, which the item, the ceiling (S6) and `deploy.close`
  (S7) call too. (1) `read_release_exit_for(sha, root)` lists `refs/gov/release-exit/*` and takes the
  newest exit record whose SHA contains `<sha>`, `git merge-base --is-ancestor` deciding; an exit for an
  unrelated SHA is ignored. A `verified` one writes `answer: verified`, with `exit-id`, `environment` and
  `outcome`, and ends the hold. Any other outcome goes to (3), unless an answer was given over that exit
  already: one end of a release asks once. (2) An answered item writes its answer: `close-unreleased`
  ends the hold, the outcome on the transition; `keep-waiting` re-declares the wait by S3. (3)
  `run_release_hold` raises the item where none stands (S6), then declares the `release-hold` wait. (4) Otherwise it
  re-declares `deploy.released` with the seconds S3 gives, so the clock survives a wake that ended the wait.
  A hold that ended goes on by the walk, `run_deploy_items`, from after `item.deploy.snapshot`, so
  `deploy.unlease` and `deploy.close`, and only where `test_lease_ended` says that the build lease is over or was
  handed over: the items before it commit in the tree they run in, here whatever one the tick runs in. A close that answers 3 is asked again by the same wait an hour on, `CLOSE_AGAIN_S`.
  Observed by AC3, AC6, AC7.
- **S6** — One item. Its key is `<sha12>-<n>`, `<n>` being `measure_keep_waiting` plus one. The step looks it up by
  that key: one that stands is printed `owner item — already open`, and only where there is none does
  `run_release_hold` call
  `raise_owner_item("release-hold", build, ["close-unreleased", "keep-waiting"], "keep-waiting", key=<sha12>-<n>)`
  through its landed verb `owner_items.py raise`, since a kit imports no sibling. The mailbox's duplicate rule
  answers two nodes that raise at once, and an answer moves `<n>`, so a later ceiling opens a new item. The
  outcome at the ceiling reaches the step as `python deploy_items.py release-hold <build> <sha>`, one function
  for both routes. Observed by AC3.
- **S7** — `build.release-hold`. `test_release_held(root)` reads
  `read_policy_value("build.release-hold", root)` and sets `--deploy released`'s exit while it waits. Under
  `close-only` it exits 0 printing `released — waiting · close held`, so the walk `run_deploy_items`
  (DEPL-dShippedRelease-4 S1) goes on to `deploy.snapshot` and `deploy.unlease`. There the item declares its wait
  and raises nothing, since the unlease prunes the build's mail and an owner item with it: `deploy.close`, held on
  `check_released`, moves the hold on by S5's step once the lease is over. Under `whole-close` it
  exits 3, which the walk reads as held, so the snapshot, the leases and the mailbox stay as they are, since
  `item.deploy.released` precedes both in the needs order. The sweep runs no wake while a lease holds the
  build, so under `whole-close` the holder's next `--deploy released` makes S5's read itself. `check_released`, the term of `deploy.close` that
  unit leaves for this one, gains the `after-release-verifies` arm: it holds once `read_hold_answers`
  ends in `verified` or `close-unreleased`, or where `derive_release_gap` lets the item pass under
  `fallback-reported` (S1), with the same line; under `refuse` the close is held on that line. Observed by AC8,
  and the arm of the gap by the case AC2 names.
- **S8** — The killed supervisor. No new code beyond S1 to S7: pin C4 keeps the build lease live through the
  landing, and `run_deploy_released` is idempotent, so a second node that takes the lease over re-runs the
  items by `--deploy run` and reaches `deploy.unlease` and the close. Observed by AC9.
- **S9** — The three keys. The rows `build.closes`, `build.release-hold` and `build.release-ceiling` of
  `tools/policy/catalogue.toml` each gain `summary` and `usage`, each name drained from
  `tools/policy/unsummarised-keys.txt` by `policy.py lists --write`, no second row added, allowed values and
  defaults verbatim. `help/reference/policy.md` re-renders with each key's anchor, so the three `policy:` rows
  leave `memory/project/docs-undocumented.txt`, which `tools/govkit/docs_leg.py` reds while they stay. Their literal readers are `read_policy_value("build.closes", root)` in unit
  1's `--deploy record` and the two named in S3 and S7. Observed by AC10.
- **S10** — The docs: `help/deploy.md` gains the hold, the ceiling and the two answers; `help/runtime.md`'s
  waits section gains the two kinds; `help/release.md` says that a release holds up a close where `build.closes`
  asks for it; `tools/loop/README.md` gains the hold's table; `tools/unattended/VERBS.template.md`, rendered to
  `memory/guides/UNATTENDED-VERBS.md`, gains `--deploy released`. NOT OBSERVED by a criterion: prose, read
  by the memory hygiene leg at the close.
- **S11** — A refused park of a landed build's item (§8 F3), extending TOOL-dWellOiledMachine-48 S4's landed
  `tools/runtime/owner_items.py#decide_owner_items`, whose park runs `unattended.sh --park <build>`
  (`tools/unattended/unattended.sh#verb_park`), which refuses a terminal run through
  `#refuse_if_terminal`, its check 26. That refusal comes last in `verb_park` today, behind the tail tests a
  park with no pick fails under the default `run.on-owner-question`, so it moves ahead of them (§8 F7). Where
  the park prints check 26, as for a landed build waiting on its release, the decision runs no lease release,
  posts `--mail ack`, whose body is empty, and prints `owner item — held · <id> · park refused: run terminal
  · deadline <utc>`, so the item reads `acked`, the mailbox's word for a held one, and stays unanswered for
  the owner, under `remind-then-park` and `wait` alike. A park refused for any other cause goes on as today,
  its line printed. The build run closes ask row DEPL-dShippedRelease-36 when this unit lands. Observed by
  AC11.
  **Readers:** by name: `owner_items.py decide`, which the node tick runs · by value: the driver suite's
  `--park` arms on a finished run, which read check 26 before and after the move.
- **S12** — The release-exit namespace on the wait kit, narrowed (§8 F6). The two bounds this wait passes, a
  whole namespace admitted by `check_on_ref` and a second wake of one wait id, are DEPL-dShippedRelease-4
  S18's, built before this unit. What is left here is their use: S2's wait is declared on
  `refs/gov/release-exit/`, and S5's fourth route declares the same key again. Observed by AC4, AC7.

## 3. Non-goals (OUT)

- No exit record and no `release.*` program: DEPL-dShippedRelease-15's, and this unit only reads
  `release-exit`.
- No parking: the third keep-waiting answer's rule is DEPL-dShippedRelease-30's. This unit counts.
- No lease write: pin C4 and `run_unlease` are DEPL-dShippedRelease-4's.
- No second close and no new close term: `deploy.close` is unit 4's, and this unit extends its
  `check_released`.
- No new notification channel: `raise_owner_item` pushes through the point TOOL-dWellOiledMachine-48 S7
  owns.
- No second sweep, and no change to the deadline or the bounds of `waits.py`, which DEPL-dShippedRelease-4 S18
  moves: its sweep gains S2's two steps and nothing else. No `after-release-verifies` under
  an absent kit: the key `policy-file.on-missing-expansion` decides.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing`, the anchor the wait counts from and the `closes` field
- **consumes-from** `DEPL-dShippedRelease-4` — `run_unlease`, the walk and `check_released`, without which a passed wait closes nothing, and S18's two bounds of `waits.py`, without which the wait is refused its namespace and wakes once
- **consumes-from** `DEPL-dShippedRelease-15` — `release-exit`, the record that wakes the wait
- **hands-off** `DEPL-dShippedRelease-30` — `measure_keep_waiting`, the count its third-answer rule reads
- **consumes-from** external — TOOL-dWellOiledMachine-18's waits, -48's owner items and `decide_owner_items`, whose park S11 extends, and TOOL-dPlacedRequest-17's clock, each landed at `04fefcde5c`
- **consumes-from** `DEPL-dShippedRelease-58` — the `deploy.released` adapter row, which carries `owed` until this unit builds the verb and takes the field off; without it the supervisor cannot run the item (review id 2)
- **hands-off** `DEPL-dShippedRelease-78` — the close's outcome and its descriptor row, which the minors batch repairs (review ids 22, 66)

## 4. Design

### Evidence

- TOOL-dWellOiledMachine-18 §3 reads "dShippedRelease declares `deploy.released`'s wait kind, its deadline
  `build.release-ceiling`, and its keep-waiting count", and its S7 says each later kind joins in its own
  unit, TOOL-dWellOiledMachine-47 being the precedent for a later outcome.
- That unit's S5 raises only an `open` wait and counts from the declaration's first sighting, its S3 wakes
  on any move of a prefix, and its S6's `owner-item` offers `keep-waiting` and `default`. Scout A's
  disagreement 9 reads these as three misfits. Each is met here by the extension points the unit leaves: a
  new outcome row carries the two options, S5 re-declares after a spurious wake, and S3 here declares the
  seconds left rather than the whole ceiling.
- Two bounds of the landed module are no extension point, and DEPL-dShippedRelease-4 S18 moves them.
  `python -c` over `tools/runtime/waits.py#check_on_ref` answered `refs/gov/release-exit/` with `is no ref
  under refs/gov/<namespace>/<name>` and `refs/gov/mail/fx/` with None at `04fefcde5c`, and
  `#check_wake_due` there is false once `run/wake/<wait id>` reads `landed`, the wait id a digest of kind,
  record and build that a second declaration shares.
- At `04fefcde5c` `tools/runtime/waits.py#sweep_waits` writes `raised` before it runs the outcome and lands the
  wake's lease whatever the wake said, so a node that died in between leaves a build that never closes: S2's two steps.
- The landed `item.deploy.released` row holds `verified` routed to `item.deploy.close`, and `unverified` and
  `timed-out`, each routed to the record door. `tools/loop/loop_table.py#check_transition_tables` admits a
  `[[stand-in]]` row only for an item a transition names, so this item has none.
- `tools/loop/guard.py#check_expansion_value` passes `after-release-verifies` wherever the core declares
  `point.flow.release`, as `tools/playbook/layers.toml` does, so an install with no integrations kit or no
  environment is S1's to read.
- `verb_park` (`tools/unattended/unattended.sh#verb_park`) needs a run-state file and refuses a terminal
  one (`#refuse_if_terminal`), after its tail tests, and `decide_owner_items` parks through it with no pick,
  running its lease release and its ack whatever the park answered. A landed build's item under
  `remind-then-park` or `wait` is therefore refused at the park, which S11 reads as `held`.
- Both arms of `tools/unattended/unattended.sh#verb_landed` write `released`, which DEPL-dShippedRelease-4
  S10 and S16 end by pin C4. The sweep wakes a build whose lease is absent, `released`, `landed` or
  `withdrawn`, so under `close-only` it wakes this one past `run_unlease`.

### The hold's chain

```
refs/gov/release-hold/<build>/<sha>    message:

gov-release-hold <build>/<sha>

answer: keep-waiting | close-unreleased | verified | parked
by: <session or the deciding witness>
exit-id: - | <exit record id>
environment: - | <E>
outcome: - | <the exit's outcome>
```

The witness the flow table asks of `deploy.released`, keyed by (exit record id, build), is the `verified`
commit. `parked` is written by DEPL-dShippedRelease-30. The namespace sits outside the lists the
door judges a writer by (`DOOR_NAMESPACES`, `tools/memory-tree/gov_record.py`), as the wait refs do, because an answer here carries no authority beyond its item.

### The routes

| State | Route |
|---|---|
| `closes` is not `after-release-verifies` | pass |
| exit record `verified`, containing the SHA | `answer: verified`, the walk |
| no release can end here | what `policy-file.on-missing-expansion` decides (S1) |
| exit record of any other outcome, containing the SHA, that no answer was given over | the item |
| no exit record, past the seconds S3 gave | the item, through the `release-hold` outcome |
| item answered `close-unreleased` | the walk, the outcome on the transition |
| item answered `keep-waiting` | the wait re-declared, the clock from this answer |
| a wake with none of these | the wait re-declared with the seconds left |

The walk is S5's. Under `close-only` `--deploy released` takes no route to the item (S7).

### Inventory

| Minted | Cell or kind |
|---|---|
| `run_deploy_released`, `run_released_wake`, `derive_release_clock`, `write_hold_answer`, `read_hold_answers`, `measure_keep_waiting`, `run_release_hold`, `read_release_exit_for`, `test_release_held`, `run_release_step`, `derive_release_gap` | `py.function`, `deploy_items.py`, each OK from `lexicon.py --suggest` at `04fefcde5c`, the last two at `daaee85577` |
| `run_release_wake`, `run_release_hold_outcome` | `py.function`, `waits.py`, OK the same way |
| `deploy.released`, `release-hold` | `WAIT_KINDS` rows |
| `release-hold` | a `WAIT_OUTCOMES` row and an `OWNER_ITEM_KINDS` member |
| `refs/gov/release-hold/<build>/<sha>` | a ref namespace |
| `--deploy released`, `released-wake`, `release-hold` | verbs |

`measure_keep_waiting` is the spelling of shared interface I14's proposed `count_keep_waiting`: the lexicon
refuses `count` on a population read and suggests `measure`.

### Rollout

Live at landing and inert by default: `build.closes` defaults to `at-landing`, so S1 passes at once.

### Files touched (estimate)

- `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`
- `tools/loop/kit.toml`: `build.release-ceiling`, `build.release-hold` and `release.environments` join its `policies`; `tools/loop/README.md`: S10
- `tools/runtime/waits.py`, `tools/runtime/waits_fixture.py`: S2, S12's case
- `tools/runtime/owner_items.py`: S2, S11
- `tools/runtime/points.toml`: the adapter row's `owed` field
- `tools/unattended/unattended.sh`: `--deploy released`, and S11's order in `verb_park`
- `tools/unattended/VERBS.template.md`, and its render `memory/guides/UNATTENDED-VERBS.md`
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S9
- `help/deploy.md`, `help/runtime.md`, `help/release.md`

### Alternatives rejected

- **The count on the wait ref.** Each re-declaration appends an `open` commit, so the count looks free, but
  a spurious wake also appends one, and telling them apart needs a key TOOL-dWellOiledMachine-18 S1's fixed
  list lacks. Tested against S5's route (4), which re-declares with no answer.
- **The count in mailbox rows.** Under `close-only` the mailbox is closed and pruned before the first answer
  can arrive, so a reader over `--mail read` loses earlier answers. Tested against pin C5's order.
- **One exact `on` per SHA.** Declaring on `refs/gov/release-exit/<sha>` avoids a spurious wake and misses a
  later SHA that contains the landed one, which is the clause's other waker.
- **A `deadline-from` key on the wait.** It reads the landing record inside the sweep, a change to a
  parent's S5 for what remaining seconds give with no parent change.

## 5. Production-readiness checklist

- security: an answer on the hold's chain grants nothing but the item's outcome; the options are a closed
  pair checked by `owner_items.py`.
- perf / scale: one `git for-each-ref` over exit records per wake, one ancestor test per exit.
- error / empty / loading states: no exit, no answer and an unsighted anchor each read as still waiting, and
  a failed fetch is no answer. A wake or outcome not done is run again (S2).
- observability: `released —` lines, the wait's own `wait —` lines and the chain.
- risks: a wake may close late, since a wake runs only at a tick. A landed build's item under a non-default
  `run.on-owner-silence` reads `acked` at its deadline rather than parking (S11). A post after the mailbox closed recreates a mail
  ref that nothing prunes (§8 F4).
- testing: planted exit records, planted answers and two clones, in `deploy_fixture.py`.
- migration: N/A — a default-inert wait.
- user docs: S10.

## 6. Acceptance criteria

A planted policy file is one committed in the fixture's repository and landed there, since `policy.py get` reads
the landed revision.

- **AC1** — When `python deploy_fixture.py --case released-pass` runs under a planted
  `.governance/policy.toml` reading `build.closes = "at-landing"`, then `"at-landing-maintain-owns"`,
  `--deploy released` prints `pass` and no wait is declared; under `"after-release-verifies"` it declares
  one, printing `wait — deploy.released`.
  Red when: a pass value declares a wait, or the wait is missing under the third.
- **AC2** — When `--case released-no-expansion` runs under `after-release-verifies` with
  `release.environments` emptied, `policy-file.on-missing-expansion = "refuse"` exits 2 naming the key, and
  `"fallback-reported"` passes with one report line.
  Red when: an emptied list waits forever, or passes silently.
- **AC3** — When `--case release-ceiling-twice` drives a planted `deploy.released` wait past its ceiling,
  the sweep raises one item, and a second pass of the ceiling while it is open prints
  `owner item — already open`, `--mail read project --open` listing exactly one `release-hold` row.
  Red when: the ceiling opens a second item while one is open.
- **AC4** — When
  `python waits.py declare deploy.released <sha> fxWait --on refs/gov/release-exit/ --seconds 0 --outcome release-hold`
  runs, it exits 0; `--outcome no-such` and `--on refs/gov/remote/` each exit 2 before any write.
  Red when: a kind or outcome outside the tables is admitted, or the release-exit namespace is refused.
- **AC5** — When `--case release-clock` plants `build.release-ceiling = 1` and a landing first sighted 40
  minutes ago, the wait declares at most 1200 seconds; after a planted `keep-waiting` answer it declares
  about 3600; and an unsighted anchor declares 3600.
  Red when: the clock restarts at the declaration, or a missing sighting shortens it.
  figure: 40 minutes and 1 hour are PINNED by the fixture; each read is within 60 seconds.
- **AC6** — When `--case keep-waiting-count` plants two `keep-waiting` answers,
  `python deploy_items.py measure-keep-waiting <build> <sha>` prints 2, a spurious-wake re-declaration
  leaves it at 2, and the count reads the same after `run_unlease` pruned the mailbox.
  Red when: a re-declaration counts, or closing the mailbox loses the count.
- **AC7** — When `--case released-exit` plants a `verified` exit for a later SHA that contains the landed
  one, the wake writes `answer: verified` with its `exit-id` and runs the walk; an exit for an unrelated SHA
  re-declares the wait with the seconds left, and the containing exit written after it wakes the build a
  second time; a `held` exit raises the item.
  Red when: an unrelated exit ends the wait, a re-declared wait never wakes again, or a non-verified exit
  closes the build.
- **AC8** — When `--case release-hold-values` runs under `after-release-verifies`, a planted
  `build.release-hold = "whole-close"` exits `--deploy released` 3 and leaves the lease live and no
  snapshot, while `"close-only"` exits 0, the walk reaches a tombstone, and `--deploy close` prints
  `held · check_released`.
  Red when: `whole-close` releases the lease before the release answers, or `close-only` holds the unlease.
- **AC9** — When `--case killed-supervisor` lands a planted build, kills the holder between `deploy.land`
  and `deploy.unlease`, and a second clone takes the lease over and re-runs the items, `--claims` reads the
  lease live until then, and the build reads a terminal tombstone and a recorded close after, with one
  landing record.
  Red when: the lease reads terminal at `--landed`, so no second node can close the build.
- **AC10** — When `python policy.py get build.release-ceiling` runs with no file value it prints 72, a
  planted value 1, landed, reads 1, and
  `grep -c -E 'build.(closes|release-hold|release-ceiling)' tools/policy/unsummarised-keys.txt` prints 0,
  each key holding a literal reader the reader-coverage arm counts.
  Red when: a row lacks `summary`, or no literal call reads it.
- **AC11** — When `python deploy_fixture.py --case release-hold-landed-park` drives a planted landed
  build's `release-hold` item past `run.owner-deadline` under a planted `run.on-owner-silence = "wait"`,
  then `"remind-then-park"`, `run.on-owner-question` at its default, `python owner_items.py decide --build
  <slug>` posts one `--mail ack` and prints `park refused: run terminal`, the item reads `acked` in `--mail
  read project`, the build lease reads as before and no parked row is written; a planted live run's item
  under the same values still has its lease released and prints `owner item — parked`.
  Red when: a landed build's item is left with no route, or a refused park releases the lease.

## 7. Gates

`policy fixtures` · `policy check` · `unattended kit gate` · `recall floor` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `runtime waits fixtures` · `runtime owner fixtures` · `docs` · `integrations release` · `govkit selftest`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC5 AC6 AC7 AC8 AC9 AC11 · each `--case` above, the failing case `release-ceiling-twice` with the turn taken out of the item's key and a time put in · none
New arm: tools/runtime/waits_fixture.py · covers AC4 · a declaration on `refs/gov/release-exit/` and one naming `no-such`, its failing case the `release-hold` outcome row cut · none

## 8. Open questions

- **F1 — How does a clock "counted from the landing record or from the owner's last keep-waiting answer" fit
  a sweep that counts from a declaration's first sighting?** Options: (a) declare the seconds left, by the
  observer clock over the anchor; (b) a `deadline-from` key on the wait, a change to
  TOOL-dWellOiledMachine-18 S5; (c) count from the declaration and accept the drift. (c) fails the clause's
  word, and (b) moves a parent for what (a) gives. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3,
  scout A fork 7. widens: none · relaxes: none
- **F2 — Where do the answers live?** The count's store cannot be create-only decision refs (scout B F9).
  Options: (a) one chain per (build, SHA); (b) the wait ref; (c) the mailbox. §4 records (b) and (c)
  failing. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F3 — An ask for dWellOiledMachine.** TOOL-dWellOiledMachine-48 S4 parks by
  `unattended.sh --park <build>`, which refuses a terminal run, so an item of a landed build cannot park
  under `remind-then-park` or `wait`. Ask, target dWellOiledMachine: accept `decide_owner_items` reads a
  refused park of a landed build's item as `held`, posting `--mail ack` with no `--park`, seen on a planted
  landed build under `run.on-owner-silence = "wait"`. RESOLVED (agent, 2026-10-30, delegated): the ask,
  ask row DEPL-dShippedRelease-36, is withdrawn: this unit builds the arm itself, S11, extending
  `decide_owner_items`, its criterion that accept line, AC11. The build run closes ask row
  DEPL-dShippedRelease-36 when this unit lands. widens: none · relaxes: none
- **F4 — An ask for dKeptSession.** Under `close-only` the item is raised after `run_unlease` pruned the
  mailbox, so the post recreates a mail ref that the door lets no agent prune (TOOL-dWellOiledMachine-58
  S5). Ask, target dKeptSession: accept a post to a build whose mailbox closed either lands under a
  recipient-only ref or is pruned with its copy written, seen on a planted post after an unlease. RESOLVED
  (agent, 2026-10-30, delegated): the ask stands, filed by the main loop; the stray ref is harmless, and the
  answer's record is S4's chain. widens: none · relaxes: none
- **F5 — Must the wake be a parent change?** Scout A's disagreement 9 expected one. RESOLVED (agent,
  2026-10-30, delegated): no ask to TOOL-dWellOiledMachine-18 is owed, rung 1, its §3 and S7 leave these
  rows to this build, as §4 "Evidence" reads them. widens: none · relaxes: none
- **F6 — How does this wait pass the two bounds the landed wait kit holds it by?** `check_on_ref` refuses a
  whole namespace, and one wait id wakes once in its life, while S2 waits on `refs/gov/release-exit/` and S5
  declares one key again. Options: (a) move both bounds in `waits.py`, the first wake's lease unchanged, in
  DEPL-dShippedRelease-4, whose wait needs them first; (b)
  wait on the exact ref of the landed SHA, under a record id carrying a counter; (c) wait on a timer and poll.
  (b) misses the later SHA that contains this one, §4's rejected alternative, and gives one hold many wait
  ids, and (c) is a second sweep. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, the seam extended.
  widens: none here, the prefix being DEPL-dShippedRelease-4 F10's · relaxes: none
- **F7 — How does the decision see a finished run, when the park refuses it for its missing pick first?**
  Under the default `run.on-owner-question` a park with neither `--pick` nor `--withheld` exits on check 43
  ahead of check 26. Options: (a) `verb_park` tests the finished run ahead of its tails; (b) the decision reads
  the run's phase by a second verb; (c) it reads check 43 as finished too. (b) gives one fact two readers, and
  (c) leaves a live run's refused park held. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, no row is
  written on either path. widens: none · relaxes: none
- **F8 — Which outcomes does the item row hold?** The row landed with `verified`, `unverified` and
  `timed-out`, and S1 named four others. Options: (a) read this unit's states onto the landed three: a pass, a
  `verified` answer and a `close-unreleased` one, whose witness is the landing record's value or the hold's
  chain, are `verified`; another exit is `unverified`; the ceiling is `timed-out`; a wait is no outcome; (b)
  widen the row by four, each with a route. (b) gives one state two words, and nothing in this build reads
  them. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, reuse of the landed row. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, the spec run.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 58, 78); no scope, design or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-04 · §2 S11 · §3 Edges · §4 Evidence · §5 · §6 AC11 · §7 · §8 F3 · the ask for a refused park of a landed build's item is withdrawn and S11 builds it in `decide_owner_items`, observed by AC11; §8 F4's ask stands, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 4.
- rev-5 · 2026-12-26 · §2 preconditions, S1, S2, S3, S5, S6, S7, S9, S11 and new S12, §3, §4, §5, §6 AC4, AC7, AC10 and AC11, §7, §8 F6, F7 and F8, §10 · re-grounded on HEAD `04fefcde5c`: the parents read as landed, the item row keeps its landed outcomes and holds no stand-in, so the adapter row's `owed` field is what leaves (F8), a wake and an outcome are functions of `waits.py`, whose namespace refusal and one wake per wait id S12 moves (F6), the park's finished-run refusal moves ahead of its tail tests and the ack carries no body (F7), the documented keys leave the docs ledger, one name follows the lexicon, the leg line gains the legs `tools/runtime/waits.py` trips, and line citations become symbols, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S12, §3, §4, §6 AC4, §7, §8 F6, §10: the two bounds of `waits.py` move to DEPL-dShippedRelease-4 S18, which builds first, and S12 keeps the use of them on `refs/gov/release-exit/`.
- rev-6 · 2026-12-27 · §7 · the leg line gains `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-28 · §2 S1, S2, S5, S6, S7 and S10, §3, §4 Evidence, The routes, Inventory and Files touched, §5 error, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `27920bb01d`: 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1067 (the wait on an answer looks at the project's mail), 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1068 (the sweep runs an outcome marked `again`, and a wake that did not get done, once more), 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1069 (a hold that ended walks from after the snapshot, on a build whose lease is over), 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1070 (the close passes where no release can come and the policy lets that pass), 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1071 (under `close-only` the close asks the owner), 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1072 (the item is looked up before it is raised, and one end of a release asks once) and 2026-12-28-build-DEPL-dShippedRelease-5-deviation-1073 (the loop kit's descriptor and README, and the release page). The leg line gains `govkit selftest`, whose guard `tools/loop/kit.toml` trips now that Files touched names it. No status, and no criterion's label, number or text, moved.

## 10. Reuse audit

The seam is `WAIT_KINDS` and `WAIT_OUTCOMES` in `tools/runtime/waits.py` (TOOL-dWellOiledMachine-18 S6, S7) with
`OWNER_ITEM_KINDS` in `tools/runtime/owner_items.py` (TOOL-dWellOiledMachine-48), landed at `04fefcde5c` and
extended by rows and by S2's two steps of the one sweep, over the two bounds DEPL-dShippedRelease-4 S18 moves,
never by a second sweep. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names it and no keep-waiting count; no
existing seam fits that count, and none stands at HEAD. Scout A's row stands with two corrections read from source: `measure_keep_waiting` replaces
the proposed name, and the misfits of its disagreement 9 are met as §4 says. The recall hit
TOOL-dWitnessedBar-30's scout row concerns a different wait.

Recall terms used: release-hold deploy.released keep-waiting owner-item ceiling wait-kind sweep
landing-record lease unlease
