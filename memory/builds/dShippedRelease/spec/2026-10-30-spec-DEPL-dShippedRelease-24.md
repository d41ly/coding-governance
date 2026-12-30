# DEPL-dShippedRelease-24 — `install.guards`: the core guards in the project's settings, and also in managed settings where the operator opts in

**Status:** CLOSED · rev-8 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 26 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0434@f8425815 whole
**Carries:** node:policy-key.install.guards

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-24-deviation-241.md](../build/2026-10-30-build-DEPL-dShippedRelease-24-deviation-241.md) | deviation | — |
| [2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md](../build/2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md) | research | DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-24-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1200.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1200.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1201.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1201.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1202.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1202.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1203.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1203.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1204.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1204.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1205.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1205.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1206.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1206.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-deviation-1207.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-deviation-1207.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-widen-56.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-widen-56.md) | widen | — |
| [2026-12-29-build-DEPL-dShippedRelease-24-widen-57.md](../build/2026-12-29-build-DEPL-dShippedRelease-24-widen-57.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-24-deviation-1424.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-deviation-1424.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-deviation-1425.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-deviation-1425.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-deviation-1426.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-deviation-1426.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-deviation-1427.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-deviation-1427.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-fix-round1.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-fix-round1.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-widen-85.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-widen-85.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-24-widen-86.md](../build/2026-12-30-build-DEPL-dShippedRelease-24-widen-86.md) | widen | — |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-29-prompt-DEPL-dShippedRelease-24-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-24-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-24-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-24-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-24-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-24-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-24-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-24-fold.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-24-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-24-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-24-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-24-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-24-fix-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-24-fix-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-24-fold-2.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-24-fold-2.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md) | diff-review | DEPL-dShippedRelease-22 DEPL-dShippedRelease-26 DEPL-dShippedRelease-78 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |

<!-- /gen:spec-records -->

## 1. Goal

The core guards install only into `.claude/settings.json`, a file the project can edit, and managed
settings are not designed (`gap-deploy-14`). This unit names the core guards, gives the key
`install.guards` its reader, and adds the operator's act that installs them into a settings file the
project cannot edit, on the one machine where that operator opts in.

## 2. Scope (IN)

Landed at `04fefcde5c`, and called rather than built: the policy reader `python tools/policy/policy.py get`;
the key's catalogue row; and TOOL-dWellOiledMachine-10's dispatcher, behind which every hook now runs. One
settings entry per event runs `node "${CLAUDE_PROJECT_DIR}/<prefix>/runtime/dispatch.js" <Event>`, and the
dispatcher runs the packs of `.claude/hook-packs.json`, one row per fragment.

- **S1** — The list, served by a landed declaration. A core guard is a pack whose fragment declares `class =
  "refuse"`, the field `tools/settings-merge.py#check_pack_fields` grades, and beside it every other pack that
  runs the same program, since half a guard is not wired (§8 F5). `derive_guard_packs(fragments)` in
  `tools/settings-merge.py` returns them from the fragment files alone, "the same program" meaning one
  `hook_path` and, where a pack's `args` begin with a program's file name, that name too. No fragment gains a
  key. Observed by AC1.
- **S2** — The key's row. `install.guards` gains `summary` and `usage` on its one row of
  `tools/policy/catalogue.toml`, its name leaves `tools/policy/unsummarised-keys.txt` by `python
  tools/policy/policy.py lists --write`, `help/reference/policy.md` re-renders with its anchor, and its
  `policy:install.guards` row leaves `memory/project/docs-undocumented.txt`, which the `docs` leg reds while
  it stays.
  Its allowed values `project` and `managed` and its default `project` stay the row's. Observed by AC9.
- **S3** — The resolver. `derive_settings_target(why)` in `tools/settings-merge.py` returns the value of
  `install.guards` and the file the guards install into, since two of the three verbs act on the value. The root
  is the cwd, as every other reader in that script has it. It asks the landed
  `read_policy_value("install.guards", "project")`, which runs the
  policy kit's `policy.py get` as a bounded subprocess and reads a missing kit or a refused read as the
  default; that function gains an optional list its reason is appended to. `derive_settings_target` hands it
  `why`, so the verb that called prints one line naming the reason, and its other callers stay silent as they are.
  Under `project` the file is `GOV_SETTINGS_JSON` when declared, else `.claude/settings.json`, as
  `run_fragment_merges` resolves it today. Under `managed` it is `GOV_SETTINGS_JSON` when declared, else
  `gov-guards.json` in the `managed-settings.d` directory of the platform's managed directory (§8 F1), the
  directory of the first path `tools/runtime/preflight.py#MANAGED_SETTINGS` holds for it; the copy
  `tools/runtime/dispatch.js` needs for S9 is held equal to it by an arm.
  The verb `--resolve-target` prints that file's path. Observed by AC2, AC3 and AC10.
- **S4** — The operator's act. `python <prefix>/settings-merge.py --install-guards`, run by the operator
  from the repository's root, writes two files through `write_managed_guards(target, packs)`: the target S3
  returns, holding the dispatcher's entry for each event a guard has, rendered by the landed
  `render_dispatch_entries` from the guards' rows with no `onFailure` and no ask rule, and beside it the
  managed pack table `gov-guard-packs.json`, holding each guard's row as `build_pack_row` renders it (§8 F6).
  Where the target is a drop-in, the table sits one directory up, beside `managed-settings.json`, since the
  harness reads every `.json` of the drop-in directory as settings. Under `project` it exits 2 naming the key,
  because that value needs no act. The population, which `read_guard_fragments` returns, is the receipt's
  `.fragment.json` rows, else `git ls-files` of them where no receipt exists. A receipt whose `mode` is `source`
  reads as none: it is the kits' own source tree's, and its rows name the paths of an install. A guard whose
  hook file is absent here is named and skipped, as `run_fragment_merges` skips it. One whose hook path is not
  canonical inside the repository, or is a link out of it, refuses the whole act, exit 2 naming its fragment with
  nothing written, since the row is machine-wide and would run that file in every sibling checkout. It writes neither
  `.claude/settings.json` nor `.claude/hook-packs.json`, and refuses a target that reads as a project's own
  settings (S5). A second run changes no byte. Observed by AC4.
  **Readers:** by name: none before S7 adds its two callers · by value: `tools/runtime/dispatch.js`, which joins the table's rows (S9).
- **S5** — No rewrite across repositories, and none of a project's settings. A managed entry is machine-wide, so
  `--install-guards` refuses, exit 2, when the target already holds a dispatcher entry, or the managed table a
  row of a guard's name, under a command that differs, naming both commands and the file. It never rewrites
  one in place, because that would point another repository's guard at a path it does not hold. Observed by
  AC5.
  It also refuses, exit 2 with nothing written, a target that is `.claude/settings.json`, or one that holds a
  dispatcher entry with no managed table where S4 puts it. `GOV_SETTINGS_JSON` names a project's own settings
  where those sit outside the tree, and the act would take out every dispatcher entry that is no guard's, and
  each `onFailure`. The help page says what such a machine does.
  The ordinary merge keeps out of the managed files in turn. `run`, which `apply` and `update` reach over the file
  `GOV_SETTINGS_JSON` names, exits 2 and writes nothing where that file lies in the platform's managed directory, or
  where a guard table stands at the place S4 gives it (`check_managed_file`). A project file outside its tree still
  merges under `managed`. Where the runtime kit holds no `preflight.py` that directory is not known, and the guard
  table alone answers.
- **S6** — The reading. `python <prefix>/settings-merge.py --check-guards` prints nothing under
  `project`. Under `managed` it prints one line per guard: `ok` when the target holds its event's dispatcher
  entry and the managed table its row, both as rendered, `note` when either file, the entry or the row is
  absent on this machine, and `UNWIRED` when either differs. Where either file cannot be read, or parses and is
  damaged, a group whose hooks are no list or a table row that is no row, every guard reads `UNWIRED`, and
  `--install-guards` exits 2 on that file with nothing written. The check exits 1 on any `UNWIRED`, 2 where it is
  refused, as over a hook path S4 refuses, else 0. Observed by AC6.
- **S7** — The readers. `tools/check-wiring.sh` calls `--check-guards` once, after its hook arms, where a
  policy kit resolves, prints its lines and adds its `UNWIRED` count to `unwired`, so one reader answers both
  `update` and every session. With no policy kit the key cannot be set, and nothing is asked. Where the installed
  settings-merge is older than the verb it says so in a `note`. An exit above one counts as one `UNWIRED`, and so
  does an exit of 1 that printed no `UNWIRED` line, since python exits 1 on a crash as well.
  Observed by AC7. `print_guard_state(target, rows, verb)` in `tools/govkit/govkit.py` calls it once,
  where `apply` and `update --write` each call `run_fragment_merges` and after it, a function of its own
  because that one returns early when the run landed no fragment; on any line other than `ok` it prints one
  line naming the operator's command. Under `update --offer`, the mode DEPL-dShippedRelease-16 built, it starts
  no program and says the guards were not read; outside that mode, `GOVKIT_RERENDER=0` leaves it uncalled, as it
  does `run_fragment_merges`. It writes nothing outside the target. Observed by AC8.
- **S8** — The docs. `help/managed-guards.md`, with its row in `help/README.md`, states the list, the
  two values, what the operator runs, on which machines, and what the managed file does not protect.
  `WIRE-INTO-PROJECT.md` gains the same pointer in its wiring section. Observed by AC11.
- **S9** — The managed table read. `tools/runtime/dispatch.js`, whose packs come from the project's
  `.claude/hook-packs.json`, a file the project can edit, also reads the managed table at the platform's fixed
  path, and joins it to the event's packs by name: a managed row replaces the project's row of its name, and
  is added where the project's table lacks it. The managed rows run first, in the order of their own table, so no
  row of the project's runs, or ends the dispatcher, before a guard. A managed row whose hook file this
  project does not hold is passed over with one line on stderr, since a pack that cannot start fails closed. So is
  one whose script, or the program beside it, lies outside the project, by a `..` or a link, with the same line. An
  absent managed table changes nothing. One that cannot be read, or whose event is no list, is left out with one line on stderr and the
  project's own rows stand, since a refusal would lock out every session on the machine over a file none can
  repair; S6 reads it `UNWIRED`. The project's own table whose event is no list now fails as an unreadable one
  does, where it ended the dispatcher with an error that blocks no call. `GOV_GUARD_PACKS` names a
  second table joined the same way, for a fixture, the fixed path's rows winning over it, so it can add a row and
  neither move nor take out a managed one. Observed by AC12.

## 3. Non-goals (OUT)

- Automation writing the managed file. No gov program writes outside a repository's tree here: `update`
  and every hook only report (§8 F3).
- Taking a guard out of the project's settings under `managed` (§8 F2).
- Protecting the dispatcher's own entry against a project hook that runs beside it, or a pack of class
  `warn` or `record`: none refuses an act.
- `allowManagedHooksOnly`, `disableAllHooks` or any other managed key. This unit writes hook entries and
  nothing else, so an adopter's own project hooks keep running.
- Protecting a hook's bytes, the dispatcher's among them. The managed files protect the wiring. `receipt sync` grades the bytes.
- Managed policy for any harness but Claude Code. Codex install targets are DEPL-dShippedRelease-27's,
  and NP-20 asked about one harness.
- A preset setting the key. v2's never-touch list holds `install.guards`, and its reader is the preset
  composition's (KICK-dKeptSession). This unit reads the key's value and does not grade its source.
- The MDM and server-managed policy channels (§5 risks).

### Edges

- **consumes-from** external — the harness's managed settings path and its `managed-settings.d` merge, read from Claude Code 2.1.292 on 2026-10-30 (§8 F1); a later harness that moves them makes the target a file nothing reads, which `--check-guards` cannot see
- **consumes-from** external — TOOL-dWellOiledMachine-10's dispatcher, pack table and fragment `class`, landed at `04fefcde5c`; without them S1 has no declaration to read and S9 no reader to extend
- **hands-off** `DEPL-dShippedRelease-78` — the managed target's pricing and its descriptor, which the minors batch repairs (review ids 66, 108)

## 4. Design

### The list, and how it was named

The design rows and the night pass name no members (scout E disagreement 15). The predicate is mechanical:
a core guard is a hook that can refuse an act, and at `04fefcde5c` each fragment says so itself, in `class`.
The tracked fragments split as follows, PINNED there.

| Packs | Event | Guard |
|---|---|---|
| the 13 of class `refuse`: `scratch-guard`, `format-guard`, `spawn-guard`, `answered-calls`, `return-check`, `act-binding`, `act-binding-early`, `breaker-gate`, `gate-guard`, `inflight-admit`, `returns`, `stop-guard`, `spec-audit-optin` | `PreToolUse`, `PermissionRequest`, `Stop`, `SubagentStop` | yes |
| `scratch-guard-prompt`, `scratch-guard-subagent`, `scratch-guard`'s other events | `UserPromptSubmit`, `SubagentStart` | yes, the same program |
| `inflight-start`, `inflight-launched`, `inflight-stop`, the counts `inflight-admit` refuses on | `SubagentStart`, `PostToolUse`, `SubagentStop` | yes, the same program |
| every other fragment, each of class `record` | various | no: each observes |

The hook agent-cap was named for has retired into the roles kit's `spawn-guard`, which ships a fragment as
every hook does, so no built-in row is left to special-case.

### The managed target

Read from the harness binary (§8 F1): the managed directory is `C:\Program Files\ClaudeCode` on Windows,
`/Library/Application Support/ClaudeCode` on macOS and `/etc/claude-code` otherwise, and the harness
merges `managed-settings.json` with each `.json` file in `managed-settings.d`, sorted by name. A
drop-in file lets gov's entries sit beside a machine's own policy without touching it.
`settings-merge.py#run` does not write it, because that function also renders the ask rules and the
project's own pack table.

The rendered command is the project's, byte for byte, the dispatcher with its event, which
settings-merge's docstring says varies for nobody. The harness keys hook dedup on the root and the
command, so an event wired in both tiers dispatches once, over the joined packs of S9.

### Why a managed entry alone protects nothing

The settings entry names the dispatcher, and which guards run is the project's pack table. A managed entry
over that table would still fire after someone emptied the table, and run nothing. So the managed side holds
the guards' rows too, and the dispatcher, whichever tier started it, runs them ahead of the project's packs
(§8 F6). What is left open is
the hook's bytes, which `receipt sync` grades.

The managed entry carries no `onFailure`. The landed entries carry `"block"` where `runtime.hook-failure` is
`closed`, and a machine-wide entry with it would block every call in a project that holds no dispatcher at
that path. The project's own entry keeps it.

### Why the project's entries stay

`install.guards` is a committed value and managed settings are per-machine. A node whose operator has
not opted in has no managed file. If `managed` took the entries out of `.claude/settings.json`, that
node would run with no guard at all, which `tools/hooks/README.md` calls the one failure mode a wiring
move must avoid. So `managed` adds a tier the project cannot edit, and the project's entries stay as
the floor (§8 F2 and the deviation record).

### What the operator sees

Under `managed`, a machine with no managed file reads `note`, never `UNWIRED`: the guards fire from
the project's settings, so a fresh CI clone must not go red. An entry that differs reads `UNWIRED`,
because it runs a wrong or dead path on every call. A managed file that cannot be read, or is damaged (S6), makes
every guard read `UNWIRED`, and where the table cannot be read the dispatcher says on each call that it left it out.

### Inventory

| Minted | Kind | Home |
|---|---|---|
| `derive_guard_packs`, `derive_settings_target`, `write_managed_guards`, `check_managed_guards` | functions | `tools/settings-merge.py` |
| `print_guard_state` | function | `tools/govkit/govkit.py` |
| `--resolve-target`, `--install-guards`, `--check-guards` | CLI verbs | `tools/settings-merge.py` |
| `readManagedRows`, `GOV_GUARD_PACKS` | function and environment name | `tools/runtime/dispatch.js` |
| `gov-guards.json`, `gov-guard-packs.json` | operator-written files | the platform's managed directory |

`lexicon.py --suggest <name> --as py.function` printed OK for the five Python functions at `04fefcde5c`. No
gate leg is minted.

### Migration

Additive. Every value of the key keeps today's bytes under the default `project`. No receipt field moves.

### Rollout

`managed` is opt-in and dark. No guard moves on a machine until its operator runs `--install-guards`.
Under either value, a project pack table whose event is no list now fails as an unreadable one does (S9), the
wiring check prints a `note` over a settings-merge older than the verb (S7), the ordinary merge refuses a managed
file (S5), and a kind's `schema` path that leaves the tree is refused (Files touched).

### Files touched (estimate)

- `tools/settings-merge.py`
- `tools/check-wiring.sh`, `tools/check-wiring.test.sh`
- `tools/runtime/dispatch.js`: S9
- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `tools/hooks/README.md`
- `tools/policy/catalogue.toml`
- `tools/policy/unsummarised-keys.txt`
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: S2
- `tools/govkit/entries/settings-merge.kit.toml`: `install.guards` joins `policies`, the list of the keys the kit
  reads
- `tools/govkit/usage.toml`: a `script:` usage row per verb the page shows
- `help/managed-guards.md`
- `help/README.md`
- `WIRE-INTO-PROJECT.md`
- `tools/playbook/overlay_rows.py`: `check_schema_path` refuses, by name and before a file is opened, a `schema`
  value of the kinds register that leaves the tree, whether a file stands there or not. A schema file absent inside
  the tree still composes no row
- `tools/playbook/render_playbook.py`: the arm of that refusal
- `help/overlay-rows.md`: what the reader of a refusal is told

### Alternatives rejected

- **`update` writes the managed file.** The test: the directory is administrator-owned on every
  platform the probe read, so `update` in a session either fails or proves the file is writable by the
  session, which is the state that protects nothing (§8 F3).
- **Merging into `managed-settings.json`.** The test: the harness reads a sorted drop-in directory, so a
  separate file touches nothing a machine's administrator owns.
- **A list of hook names typed in `settings-merge.py`.** It states membership a second time, away from
  the fragment. The test: a new guard fragment would need two edits, and only one is graded.
- **A `guard` key on each fragment**, this unit's first form. The landed `class` already says which packs
  refuse, graded and required, so the key would state one fact twice.
- **Each guard's own command in the managed file, past the dispatcher.** The test: its command differs from
  the dispatcher's, so dedup fails, every guard runs twice on a call, and `inflight-admit` admits twice.
- **A wrapper hook that exits 0 where the project holds no copy.** It would quiet a non-gov repository
  on an opted-in machine, and it changes the command, so dedup fails and every guard fires twice.

## 5. Production-readiness checklist

- security: this adds a write outside the repository, made only by an operator's explicit verb and
  bounded to two file names. The dispatcher gains a read of a fixed path outside the repository, and joins its
  rows only as `parsePackCommand` admits any row's command. Hook paths still pass `resolve_hook_path` and `_SAFE_ARG`,
  and a guard's lies inside its repository (S4, S9). No automation gains a write, and the ordinary merge refuses a
  managed file (S5). A managed file a session can write protects nothing, and this unit does not detect that
  state: the help page says to install it as an administrator.
- perf / scale: `--check-guards` costs one `policy.py get` and one JSON read per session, inside
  check-wiring's existing python use, and nothing where no policy kit is installed.
- error / empty / loading states: a refused policy read is `project` with a line. An unwritable target
  exits 2 with the `write failed` line `run` already prints. A missing fragment file is named and skipped.
  A managed table that cannot be read is left out with one line, and the project's rows stand (S9).
- observability: the `ok`, `note` and `UNWIRED` lines in every session of an install with a policy kit,
  `update`'s one line, and the dispatcher's line on stderr for a table left out or a guard passed over.
- risks: the entries fire in every project on that machine, and `node` exits non-zero on each call where
  the dispatcher is absent, a non-blocking error the harness prints, since the entry carries no `onFailure`.
  Which tier's `onFailure` the harness keeps for a deduplicated command is UNVERIFIED, and the build pass
  reads it: were it the managed one, a dispatcher that cannot start would stop blocking in gov's own
  repositories under `closed`. So the opt-in suits a machine serving
  repositories with one prefix, and S5 refuses the rest. Under the harness's default `first-wins`, a
  machine with MDM or server-managed policy reads that source alone, so a file here is ignored and
  `--check-guards` cannot tell. The drop-in path is a harness fact pinned at one version.
- testing: the probes of §6 and arms in `tools/settings-merge.py`, `tools/check-wiring.test.sh` and
  `tools/playbook/render_playbook.py`. AC12's arm
  sits in the first, because no leg runs `tools/runtime/dispatch.test.sh` at `04fefcde5c`,
  and that file is not touched. A fixture's policy file is committed, since `policy.py get` reads the
  landed revision.
- migration: §4 "### Migration".
- user docs: `help/managed-guards.md`, S8, and `help/overlay-rows.md` for the `schema` path.

## 6. Acceptance criteria

- **AC1** — When `git grep -l '"class": "refuse"' -- '*.fragment.json'` runs, it prints 13 paths, and `python
  tools/settings-merge.py --check-guards` under `managed` in a fixture holding gov's fragments and their hooks
  prints one line per guard, 18: those 13 and the five halves of §4's table.
  Red when: a pack of class `refuse` is left out, a half of one is, or an observer is let in.
  figure: 13, 18 and five are PINNED, read at `04fefcde5c`, and re-read by the build pass.
- **AC2** — When `python tools/settings-merge.py --resolve-target` runs in a fixture repository whose
  landed `.governance/policy.toml` sets `guards = "project"` under `[install]`, it prints
  `.claude/settings.json`. With the key unset it prints the same.
  Red when: the default moves a repository off its project settings.
- **AC3** — When `python tools/settings-merge.py --resolve-target` runs in a fixture whose landed policy
  sets `guards = "managed"` under `[install]`, it prints a path ending
  `gov-guards.json` under the platform's directory of §8 F1.
  Red when: the `managed` value reads as `project`, or the path is not the harness's.
- **AC4** — When `python tools/settings-merge.py --install-guards` runs in AC3's fixture with
  `GOV_SETTINGS_JSON` naming a scratch file, that file gains one dispatcher entry per event a guard has, none
  with an `onFailure`, `gov-guard-packs.json` beside it gains every guard's row, `.claude/settings.json` and
  `.claude/hook-packs.json` keep their bytes, and a second run changes no byte. In AC2's fixture it exits 2 and
  writes nothing.
  Red when: the verb writes under `project`, touches a project file, or appends a second entry.
- **AC5** — When `--install-guards` of `settings-merge.py` runs with the scratch file already holding
  `node "${CLAUDE_PROJECT_DIR}/scripts/runtime/dispatch.js" PreToolUse`, it exits 2, names
  both commands, and both files keep their bytes; the same with a `scratch-guard` row of another path planted in
  the table.
  Red when: an entry or a row is rewritten in place, which turns another repository's guard off.
- **AC6** — When `python tools/settings-merge.py --check-guards` runs in AC3's fixture, it prints `note`
  for each guard with the file absent, `ok` after AC4, and `UNWIRED` with exit 1 after one entry's or one
  table row's command is changed. Under AC2's fixture it prints nothing and exits 0.
  Red when: an absent file reds a fresh clone, or a differing entry reads `ok`.
- **AC7** — When `bash tools/check-wiring.sh --check` runs in AC3's fixture with one entry's command
  changed, it prints that guard's `UNWIRED` line and exits 1. With the file absent it exits as it does
  under `project`.
  Red when: the arm counts a `note` as unwired, or check-wiring carries a second reader of the key.
- **AC8** — When `python tools/govkit/govkit.py update --target <fixture> --write` runs under AC3's
  fixture with the file absent, over a release that lands no fragment and over one that does, it prints one
  line naming `--install-guards`, and no path outside the fixture is written.
  Red when: `update` writes the managed target, or stays silent on a machine that has not opted in.
- **AC9** — When `grep -cx 'install.guards' tools/policy/unsummarised-keys.txt` runs it prints `0`, and
  `python tools/policy/policy.py lists --check` exits 0.
  Red when: the row lacks `summary` or `usage`, or a second row was added.
- **AC10** — When `git grep -n 'read_policy_value("install.guards"' -- tools/settings-merge.py` runs, it prints
  the literal call the policy kit's reader-coverage arm needs.
  Red when: the key is read through a variable, so the arm reds it once this build is terminal.
- **AC11** — When `grep -n 'managed-guards.md' help/README.md WIRE-INTO-PROJECT.md` runs, each file
  prints its pointer.
  Red when: the operator's act has no page.
- **AC12** — When `node tools/runtime/dispatch.js PreToolUse` runs in a fixture whose `.claude/hook-packs.json`
  holds no `scratch-guard` row, with `GOV_GUARD_PACKS` naming AC4's table and a payload that guard refuses on
  stdin, it exits 2 with that guard's refusal; with the variable unset it exits 0; and with the hook file gone
  it exits 0 with one stderr line naming the row passed over.
  Red when: emptying the project's table turns a managed guard off, or a guard this project does not hold
  blocks its calls.

## 7. Gates

`settings-merge selftest` · `check-wiring self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `recall floor` · `recall floor arms` · `straggler-guard arms` · `transition-audit arms` · `spawn-guard self-test` · `scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `offer selftest` · `playbook render selftest`

New arm: tools/settings-merge.py · covers AC2 AC3 AC4 AC5 AC6 AC12 · a fixture repository with each value of the key landed, a differing managed entry, a guard whose hook is absent, and a project table with a guard's row taken out, run through the dispatcher · none
New arm: tools/check-wiring.test.sh · covers AC7 · a fixture whose managed file holds one differing command · none
New arm: tools/govkit/selftest.py · covers AC8 · a fixture update under `managed` with no managed file · none
New arm: tools/playbook/render_playbook.py · covers none · a kinds register whose `schema` value leaves the tree, absolute, by `..` and through a link · none

What these do not check: that a real harness reads the file, which only a machine with an administrator
can show; that the file is out of a session's reach; or that no MDM policy shadows it.

## 8. Open questions

- **FACT-QUESTION · F1 — Where does Claude Code read managed settings, and may gov's entries sit beside a
  machine's own?** Probe: `grep -ao` over the installed harness binary, `claude.exe` 2.1.292 on node d,
  for `managed-settings.json`, `managed-settings.d` and `allowManagedHooksOnly`. Observation: one function
  returns `/Library/Application Support/ClaudeCode` on macOS, `C:\Program Files\ClaudeCode` on Windows and
  `/etc/claude-code` otherwise; the loader reads `managed-settings.json`, then each non-dot `.json` of
  `managed-settings.d` in sorted order, into one policy tier; a project's `disableAllHooks` leaves managed
  hooks running. Liveness: the same grep for `managed-settingz.json` counts 0, so the probe can return a
  negative. RESOLVED (agent, 2026-10-30, delegated): the drop-in file `managed-settings.d/gov-guards.json`
  under that directory, PINNED at 2.1.292 and re-read at the build pass. Rung 2. widens: none · relaxes: none
- **F2 — How does a committed key express a per-machine setting (scout E F12)?** Options: (a) the committed
  value names the posture, each machine's operator acts on it, and the project's entries stay as the
  floor; (b) a per-machine untracked declaration, a new install location (veto 2) the clause does not
  name; (c) `managed` moves the entries out of the project's settings, which leaves any node with no
  opt-in unguarded (veto 3). RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, with the clause's "or"
  read as where the core guards are held against the project, recorded in deviation 241.
  widens: none · relaxes: none
- **F3 — Who writes the managed file?** Options: (a) an operator's explicit verb; (b) `update` and
  `apply`, through `run_fragment_merges`. The clause says "where the operator opts in", and v2's reason is
  that the install location is the operator's. (b) adds an automation write outside the repository (veto
  3). RESOLVED (agent, 2026-10-30, delegated): (a), rung 1, from the clause's own words.
  widens: none · relaxes: none
- **F4 — Which hooks are the core guards?** Options: (a) every hook that can refuse an act, S1's six; (b)
  agent-cap and scratch-guard alone, the two in the `hooks` kit; (c) every shipped hook. (b) leaves a
  refusing hook where the project can unwire it, and (c) makes an observer machine-wide for no
  protection. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the only predicate that needs no
  judgement per hook. widens: none · relaxes: none
- **F5 — Where is "can refuse an act" declared, now that each fragment carries a `class`?** F4's six are a
  reading of a tree whose hooks have since moved and multiplied. Options: (a) F4's predicate read from the
  landed `class = "refuse"`, with the packs that run a refusing pack's own program; (b) a `guard` key beside
  it, on the six and any later one; (c) `class` alone. (b) states one fact twice, and (c) wires
  `scratch-guard` with no `SubagentStart` half, the case F4's own table names. RESOLVED (agent, 2026-12-26,
  delegated): (a), rung 3. widens: none · relaxes: none
- **F6 — What does the managed file hold, now that one dispatcher runs every hook from a table the project can
  edit?** Options: (a) the dispatcher's entries and a managed pack table the dispatcher joins to the
  project's; (b) the entries alone; (c) each guard's own command, past the dispatcher. (b) leaves the project
  able to unwire every guard by editing `.claude/hook-packs.json`, the gap this clause closes, and (c) runs
  each guard twice, by a second command dedup cannot fold. RESOLVED (agent, 2026-12-26, delegated): (a), rung
  3, the write still the operator's verb and the read a fixed path. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 78); no scope, design or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line names `spawn-guard self-test`, the leg TOOL-dBoundRoles-25 renamed `agent-cap self-test` to, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §2 S1 to S7 and new S9, §3, §4, §5, §6 AC1, AC4 to AC6, AC8, AC10 and new AC12, §7, §8 F5 and F6, §10 · re-grounded on HEAD `04fefcde5c`: every hook now runs behind one dispatcher from a pack table the project can edit, so the managed side holds the guards' rows and the dispatcher joins them (F6), each fragment already declares `class`, so S1 reads it and no `guard` key is added (F5), agent-cap has retired into the spawn guard and gate-guard and stop-guard have moved to the runtime kit, the harness's managed paths were read again at 2.1.319, documenting a key drains its undocumented row, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §7 · the leg line gains playbook render selftest, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · title, §2 S3 to S7 and S9, §4 Why a managed entry alone protects nothing, What the operator sees, Rollout and Files touched, §5 perf, error and observability · the built unit's deviation records folded, each checked against the pass commit `7d23455997`: 2026-10-30-build-DEPL-dShippedRelease-24-deviation-241 (the managed settings are held beside the project's entries and never in their place; §4 and §8 F2 said so and the title now does), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1200 (the resolver answers the key's value with the file), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1201 (a `source` receipt reads as none), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1202 (the act refuses a project's own settings file), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1203 (the managed rows run first), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1204 (a guard table that cannot be read is left out with one line and reads `UNWIRED`, and a project table whose event is no list fails as an unreadable one), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1205 (the wiring check asks only where a policy kit resolves), 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1206 (the offer mode says the guards were not read) and 2026-12-29-build-DEPL-dShippedRelease-24-deviation-1207 (the kit's descriptor names the key); no criterion moved, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-24-fold.
- rev-8 · 2026-12-30 · §2 S4 to S7 and S9, §4 What the operator sees, Rollout and Files touched, §5 security, testing and user docs, §7 · the deviation records of the closing review's fix pass folded, each checked against the pass commit `5e2888cb02`: 2026-12-30-build-DEPL-dShippedRelease-24-deviation-1424 (the ordinary merge refuses the machine's managed files), 2026-12-30-build-DEPL-dShippedRelease-24-deviation-1425 (a guard whose hook lies outside its repository refuses the act and the check, and the dispatcher passes such a row over), 2026-12-30-build-DEPL-dShippedRelease-24-deviation-1426 (an exit of 1 with no `UNWIRED` line reads as guards that were not graded, and a damaged managed file makes every guard read `UNWIRED`) and 2026-12-30-build-DEPL-dShippedRelease-24-deviation-1427 (the playbook kit's files and `help/overlay-rows.md` join the list, for a `schema` path that leaves the tree); no criterion moved, by the brief 2026-12-30-prompt-DEPL-dShippedRelease-24-fold-2.

## 10. Reuse audit

The seams extended are `render_dispatch_entries`, `build_pack_row` and `read_policy_value` in
`tools/settings-merge.py`, `readPackTable` in `tools/runtime/dispatch.js`, and the two callers of
`tools/govkit/govkit.py#run_fragment_merges`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md`, names `settings-merge.py#run` with its settings
path as the seam, and the source has moved under it: at `04fefcde5c` that function renders one dispatcher
entry per event and writes the project's pack table whatever path it is handed, so its two renderers are
reused and it is not. For a settings file outside the repository no existing seam fits. Scout E's F12 said managed paths could not be
confirmed from this repository, and the harness binary answered that (§8 F1): read again at Claude Code
2.1.319 on node d on 2026-12-26, it holds the same three directories and the same drop-in directory, and the
liveness spelling still counts 0. The recall probe found no
managed-settings design beyond NP-20 and v2's two rows: `git grep managed-settings` over `tools/` names
one file at `04fefcde5c`, `tools/runtime/preflight.py`, whose `MANAGED_SETTINGS` holds the managed file's path
per platform, so S3 takes the directory from it. It reads that file and no drop-in, so it meets no entry this
unit writes. Candidates rejected and their tests are under §4 "### Alternatives
rejected".

Recall terms used: `python tools/memory-recall/query.py "where do the core guards install, the project settings or managed settings" --terms "install.guards managed settings guard hooks agent-cap scratch-guard settings-merge check-wiring operator opts"`
